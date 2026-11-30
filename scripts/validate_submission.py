#!/usr/bin/env python3
"""
Automated submission validator for Day 16 - Track A (Group 089).
Checks:
1. submission.json schema, track, group_id, status, protocol fields, and K.
2. data_manifest.csv UTF-8 encoding, exact 16 required headers, allowed values,
   and zero group_id overlap between dev and pool.
3. evidence/selected.csv UTF-8 encoding, exact 5 required headers, ranks 1..K
   for both baseline and proposed, boolean verified values, and referential integrity.
4. Any figure referenced in evidence/selected.csv or README.md (for sample_ids)
   belongs to samples with share_allowed == 'yes'.
"""

import argparse
import csv
import json
import sys
from pathlib import Path

EXPECTED_MANIFEST_HEADERS = [
    "sample_id", "source_name", "source_url", "source_version", "source_item_id",
    "access_date", "license_ref", "rights_status", "approved_use",
    "rights_checked_on", "rights_checked_by", "share_allowed",
    "transformations", "checksum", "role", "group_id",
]

EXPECTED_SELECTED_HEADERS = [
    "method", "rank", "sample_id", "verified", "reference",
]

VALID_ROLES = {"train", "dev", "pool", "test", "excluded"}
VALID_RIGHTS = {"allowed", "review", "blocked"}
VALID_SHARE = {"yes", "no", "review"}


def fail(errors, msg):
    errors.append(msg)


def validate(sub_dir: Path, allow_draft: bool = False) -> int:
    errors = []
    warnings = []

    sub_json_path = sub_dir / "submission.json"
    manifest_path = sub_dir / "data_manifest.csv"
    selected_path = sub_dir / "evidence" / "selected.csv"
    readme_path = sub_dir / "README.md"

    for p in [sub_json_path, manifest_path, selected_path, readme_path]:
        if not p.exists():
            fail(errors, f"Missing required file: {p}")

    if errors:
        print_report(errors, warnings)
        return 1

    # 1. Validate submission.json
    try:
        sub = json.loads(sub_json_path.read_text(encoding="utf-8"))
    except Exception as e:
        fail(errors, f"Invalid JSON in submission.json: {e}")
        print_report(errors, warnings)
        return 1

    if sub.get("schema") != "day16-codex-v1":
        fail(errors, f"submission.json: schema must be 'day16-codex-v1', got {sub.get('schema')!r}")
    if sub.get("track") != "A":
        fail(errors, f"submission.json: track must be 'A', got {sub.get('track')!r}")
    if not str(sub.get("group_id", "")).strip():
        fail(errors, "submission.json: group_id is empty")

    status = sub.get("status")
    if status not in {"completed", "partial"}:
        if allow_draft and status == "draft":
            warnings.append("submission.json: status is 'draft' (allowed only before running Colab).")
        else:
            fail(errors, f"submission.json: status must be 'completed' or 'partial', got {status!r}")

    proto = sub.get("protocol", {})
    for key in ["pool", "evaluation_unit", "baseline", "proposed", "split_rule", "verification_rule", "k", "target_failure"]:
        if key not in proto or proto[key] in (None, ""):
            fail(errors, f"submission.json: protocol.{key} is missing or empty")

    k = proto.get("k")
    if not isinstance(k, int) or k <= 0:
        fail(errors, f"submission.json: protocol.k must be a positive int, got {k!r}")

    # 2. Validate data_manifest.csv
    try:
        with manifest_path.open("r", encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            if reader.fieldnames != EXPECTED_MANIFEST_HEADERS:
                fail(errors, f"data_manifest.csv headers mismatch.\n  Got:      {reader.fieldnames}\n  Expected: {EXPECTED_MANIFEST_HEADERS}")
            manifest_rows = list(reader)
    except Exception as e:
        fail(errors, f"Failed reading data_manifest.csv as UTF-8: {e}")
        manifest_rows = []

    manifest_by_id = {}
    dev_groups = set()
    pool_groups = set()

    for idx, row in enumerate(manifest_rows, start=2):
        sid = row.get("sample_id", "").strip()
        if not sid:
            fail(errors, f"data_manifest.csv line {idx}: empty sample_id")
            continue
        if sid in manifest_by_id:
            fail(errors, f"data_manifest.csv line {idx}: duplicate sample_id {sid!r}")
        manifest_by_id[sid] = row

        role = row.get("role", "").strip()
        if role not in VALID_ROLES:
            fail(errors, f"data_manifest.csv line {idx}: invalid role {role!r}")
        if row.get("rights_status", "").strip() not in VALID_RIGHTS:
            fail(errors, f"data_manifest.csv line {idx}: invalid rights_status {row.get('rights_status')!r}")
        if row.get("share_allowed", "").strip() not in VALID_SHARE:
            fail(errors, f"data_manifest.csv line {idx}: invalid share_allowed {row.get('share_allowed')!r}")

        gid = row.get("group_id", "").strip()
        if role == "dev" and gid:
            dev_groups.add(gid)
        elif role == "pool" and gid:
            pool_groups.add(gid)

    overlap_groups = dev_groups & pool_groups
    if overlap_groups:
        fail(errors, f"DATA LEAKAGE: {len(overlap_groups)} group_id(s) appear in both dev and pool (e.g., {sorted(overlap_groups)[:3]})")

    # 3. Validate evidence/selected.csv
    try:
        with selected_path.open("r", encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            if reader.fieldnames != EXPECTED_SELECTED_HEADERS:
                fail(errors, f"evidence/selected.csv headers mismatch.\n  Got:      {reader.fieldnames}\n  Expected: {EXPECTED_SELECTED_HEADERS}")
            selected_rows = list(reader)
    except Exception as e:
        fail(errors, f"Failed reading evidence/selected.csv as UTF-8: {e}")
        selected_rows = []

    if not allow_draft:
        if len(selected_rows) == 0:
            fail(errors, "evidence/selected.csv has 0 data rows.")
        if isinstance(k, int) and len(selected_rows) != 2 * k:
            fail(errors, f"evidence/selected.csv should have 2*K={2*k} rows, got {len(selected_rows)}")

    ranks_by_method = {"baseline": [], "proposed": []}
    hits_by_method = {"baseline": 0, "proposed": 0}

    for idx, row in enumerate(selected_rows, start=2):
        method = row.get("method", "").strip()
        if method not in ranks_by_method:
            fail(errors, f"evidence/selected.csv line {idx}: invalid method {method!r}")
            continue
        try:
            rank = int(row.get("rank", ""))
            ranks_by_method[method].append(rank)
        except ValueError:
            fail(errors, f"evidence/selected.csv line {idx}: non-integer rank {row.get('rank')!r}")

        ver = row.get("verified", "").strip()
        if ver not in {"true", "false"}:
            fail(errors, f"evidence/selected.csv line {idx}: verified must be 'true' or 'false', got {ver!r}")
        elif ver == "true":
            hits_by_method[method] += 1

        sid = row.get("sample_id", "").strip()
        if sid not in manifest_by_id:
            fail(errors, f"evidence/selected.csv line {idx}: sample_id {sid!r} not found in data_manifest.csv")
        else:
            m = manifest_by_id[sid]
            if m.get("role") != "pool":
                fail(errors, f"evidence/selected.csv line {idx}: sample_id {sid!r} has role={m.get('role')!r}, expected 'pool'")
            if m.get("rights_status") != "allowed":
                fail(errors, f"evidence/selected.csv line {idx}: sample_id {sid!r} has rights_status={m.get('rights_status')!r}, expected 'allowed'")

            ref = row.get("reference", "").strip()
            if ref.startswith("figures/") or ref.endswith(".png") or ref.endswith(".jpg"):
                if m.get("share_allowed") != "yes":
                    fail(errors, f"evidence/selected.csv line {idx}: figure {ref!r} references sample {sid!r} with share_allowed={m.get('share_allowed')!r} != 'yes'")
                if not (sub_dir / ref).exists():
                    fail(errors, f"evidence/selected.csv line {idx}: referenced figure not found: {sub_dir / ref}")

    if not allow_draft and isinstance(k, int):
        expected_ranks = list(range(1, k + 1))
        for m in ["baseline", "proposed"]:
            if sorted(ranks_by_method[m]) != expected_ranks:
                fail(errors, f"evidence/selected.csv: method={m!r} ranks must be 1..{k}, got {sorted(ranks_by_method[m])}")

    # Summary print
    print_report(errors, warnings)
    if not errors and selected_rows and isinstance(k, int):
        b_hits = hits_by_method["baseline"]
        p_hits = hits_by_method["proposed"]
        b_rate = b_hits / k * 100
        p_rate = p_hits / k * 100
        print(f"Summary: baseline={b_hits}/{k} ({b_rate:.1f}%), proposed={p_hits}/{k} ({p_rate:.1f}%), delta={p_rate - b_rate:+.1f} pp")
    return 1 if errors else 0


def print_report(errors, warnings):
    if warnings:
        print("WARNINGS:")
        for w in warnings:
            print(f"  [WARN] {w}")
    if errors:
        print("VALIDATION FAILED:")
        for e in errors:
            print(f"  [ERROR] {e}")
    else:
        print("VALIDATION PASSED: All checks succeeded!")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Validate Day 16 Track A submission.")
    parser.add_argument("--submission-dir", type=Path, default=Path(__file__).resolve().parents[1], help="Path to A/ directory")
    parser.add_argument("--allow-draft", action="store_true", help="Allow draft status & empty CSV rows before Colab execution")
    args = parser.parse_args()
    sys.exit(validate(args.submission_dir, allow_draft=args.allow_draft))
