#!/usr/bin/env python3
"""Optionally rerun cumulative Java tests on archived generated methods.

Requires a separately obtained pinned SR-Eval checkout, its Java Docker
image in a dedicated disposable container, and the Docker Python SDK.
Writes a separate comparison report; never changes archived records.
"""
import argparse
import hashlib
import importlib.util
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_dataset(path):
    return {row["hash_id"]: row for line in
            (path / "dataset/java_repository.jsonl").read_text().splitlines()
            if line.strip() for row in [json.loads(line)]}


def evaluate(client, records, dataset):
    outcomes = []
    for record in records:
        row = dataset[record["task_hash"]]
        metadata = row["metadata"]
        for turn in record["turns"]:
            method = turn["extracted_code"]
            assert hashlib.sha256(method.encode()).hexdigest() == turn["extracted_code_sha256"]
            expected = {t["test_turn"]: t["status"] for t in turn["tests"]}
            for t in range(1, turn["turn"] + 1):
                success, detail = client.safe_replace_and_test(
                    repo=metadata["repo"],
                    file_path=metadata["file_path"],
                    func_start=metadata["func_start"],
                    func_end=metadata["func_end"],
                    new_code=method,
                    test_file=metadata["test_file"],
                    test_start=metadata["test_start"],
                    test_end=metadata["test_end"],
                    new_test=row["turn_datas"][t-1]["test"],
                    test_instruction=metadata["test_instruction"],
                )
                if str(detail).startswith("异常发生:") or "is not running" in str(detail):
                    raise RuntimeError("Infrastructure failure. Repair the test environment before rerunning.")
                observed = "pass" if success else "fail"
                outcomes.append({"run_id": record["run_id"], "checkpoint": turn["turn"],
                                 "test_turn": t, "archived": expected[t], "observed": observed})
    return outcomes


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--sr-eval", type=Path, required=True)
    p.add_argument("--container", required=True, help="Dedicated disposable SR-Eval Java container")
    p.add_argument("--run-id", help="Optional: retest only one archived run")
    p.add_argument("--output", type=Path, required=True,
                   help="New report path outside the evidence package")
    args = p.parse_args()
    output = args.output.resolve()
    if output.exists() or ROOT in output.parents:
        p.error("Choose a new report file outside the evidence package.")
    benchmark = json.loads((ROOT / "experiment/config/southeastcon-replication.json").read_text())["benchmark_commit"]
    actual = subprocess.check_output(["git", "-C", str(args.sr_eval), "rev-parse", "HEAD"], text=True).strip()
    if actual != benchmark:
        p.error("SR-Eval checkout does not match the pinned revision.")
    path = args.sr_eval / "data_construction/data/seed/mrgbench/java_repo_client.py"
    spec = importlib.util.spec_from_file_location("sr_eval_java_repo_client", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    records = [json.loads(f.read_text()) for f in sorted(
        (ROOT / "data/generated-trajectories/southeastcon-replication").glob("*/record.json"))]
    if args.run_id:
        records = [r for r in records if r["run_id"] == args.run_id]
    if not records:
        p.error("No selected archived run.")
    rows = evaluate(module.JavaRepoClient(args.container), records, load_dataset(args.sr_eval))
    report = {"tests": len(rows), "different_results": sum(r["archived"] != r["observed"] for r in rows),
              "results": rows}
    with output.open("x", encoding="utf-8") as f:
        json.dump(report, f, indent=2)
        f.write("\n")
    print(f"Retested {len(rows)} checks; {report['different_results']} differ. Report saved separately.")


if __name__ == "__main__":
    main()
