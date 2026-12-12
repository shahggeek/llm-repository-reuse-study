#!/usr/bin/env python3
"""Reconstruct and verify omitted prompts from separately obtained benchmark data."""
import argparse
import hashlib
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def sha(text):
    return hashlib.sha256(text.encode()).hexdigest()

def main():
    p = argparse.ArgumentParser(description=__doc__)
    mode = p.add_mutually_exclusive_group(required=True)
    mode.add_argument("--sr-eval", type=Path, help="Pinned benchmark checkout")
    mode.add_argument("--local-task-packets", type=Path, help="Private exported task packets (local validation only)")
    args = p.parse_args()
    config = json.loads((ROOT/"experiment/config/pilot-b.json").read_text())
    tasks = {t["hash_id"]: t for t in config["tasks"]}
    if args.sr_eval:
        rev = subprocess.check_output(["git", "-C", str(args.sr_eval), "rev-parse", "HEAD"], text=True).strip()
        assert rev == config["benchmark_commit"], "Wrong benchmark revision"
        rows = {d["hash_id"]: d for line in (args.sr_eval/"dataset/java_repository.jsonl").read_text().splitlines()
                if line.strip() for d in [json.loads(line)]}
    else:
        rows = {}
        for t in tasks.values():
            folder = "amendment-task-packets" if t["packet_source"] == "pilot-a-amendment" else "task-packets"
            rows[t["hash_id"]] = json.loads((args.local_task_packets/folder/(t["slug"]+".json")).read_text())
    def text(spec):
        result = (ROOT/spec["path"]).read_text()
        assert sha(result) == spec["sha256"]
        return result
    count = 0
    for path in sorted((ROOT/"data/generated-trajectories/southeastcon-replication").glob("*/record.json")):
        record = json.loads(path.read_text())
        task = tasks[record["task_hash"]]
        row = rows[record["task_hash"]]
        context = row["metadata"]["context"]
        previous = ""
        guardrails = text(config["prompting"]["guardrails"]).rstrip()
        suffix = "\n\n"+guardrails+"\n"
        if record["condition"].endswith("retrieval"):
            header = text(config["prompting"]["retrieval_header"]).rstrip()
            packet = (ROOT/task["retrieval_packet"]).read_text()
            assert sha(packet) == task["retrieval_sha256"]
            suffix += "\n"+header+"\n\n"+packet.rstrip()+"\n"
        for turn, source in zip(record["turns"], row["turn_datas"]):
            instruction = source["instruction"]
            assert sha(instruction) == turn["instruction_source_sha256"]
            k = "turn_1_template" if turn["turn"] == 1 else "later_turn_template"
            rendered = text(config["prompting"][k]).replace("{{CONTEXT}}", context).replace("{{PREVIOUS_CODE}}", previous).replace("{{INSTRUCTION}}", instruction).rstrip()+suffix
            assert sha(rendered) == turn["rendered_prompt_sha256"], (record["run_id"], turn["turn"])
            previous = turn["extracted_code"]
            count += 1
    assert count == 276
    print(f"Reconstructed and verified {count} prompt hashes without writing benchmark text.")

if __name__ == "__main__":
    main()
