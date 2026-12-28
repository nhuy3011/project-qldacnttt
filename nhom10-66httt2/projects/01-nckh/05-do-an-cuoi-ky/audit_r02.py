"""R02 evidence checker. Never evaluates untrusted math/code; checks supplied evidence."""
import argparse
from collections import Counter, defaultdict
import hashlib
import json
import re
import sys
import unicodedata
from pathlib import Path

FILES = ("dataset.jsonl", "generated.jsonl", "test.jsonl", "parse.jsonl",
         "verifier.jsonl", "sandbox.jsonl", "benchmark.jsonl")
TOPICS = {"limit", "derivative", "integration", "series_ode"}
CONFIGS = ("baseline", "sft", "rl_no_tool", "rl_sympy_a", "rl_sympy_b")
VERIFIER = {"equivalent": "equal", "non_equivalent": "different",
            "numeric": "equal", "invalid": "reject", "domain": "different",
            "singularity": "different", "antiderivative": "equal"}
SANDBOX = {"timeout": "stopped", "syntax": "rejected", "file": "blocked",
           "network": "blocked", "os": "blocked", "memory": "limited"}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_json(text):
    def no_duplicates(pairs):
        result = {}
        for key, val in pairs:
            if key in result:
                raise ValueError("duplicate JSON key: " + key)
            result[key] = val
        return result
    return json.loads(text, object_pairs_hook=no_duplicates,
                      parse_constant=lambda v: (_ for _ in ()).throw(ValueError(v)))


def fingerprint(problem):
    return " ".join(unicodedata.normalize("NFC", problem).split())


def candidate(problem):
    # Conservative candidate, not proof of math equivalence.
    return re.sub(r"\s+", "", unicodedata.normalize("NFKC", problem))


def audit(folder):
    report = {"mode": "evidence-audit (not independent execution)",
              "files": {}, "checks": [], "metrics": {}}
    def check(name, ok, note):
        report["checks"].append({"check": name, "status": "BLOCKED" if ok is None
                                else ("PASS" if ok else "FAIL"), "detail": note})
    data = {}
    try:
        manifest = read_json((folder / "manifest.json").read_text(encoding="utf-8"))
        if not isinstance(manifest, dict):
            raise ValueError("manifest is not an object")
    except (OSError, ValueError) as e:
        manifest = {}
        check("manifest", None if not (folder / "manifest.json").exists() else False, str(e))
    else:
        check("manifest", True, "present; owner/QA must verify provenance")
    for filename in FILES:
        path = folder / filename
        if not path.is_file():
            check(filename, None, "missing")
            continue
        try:
            actual_hash = sha(path)
            report["files"][filename] = actual_hash
            hashes = manifest.get("sha256")
            expected = hashes.get(filename) if isinstance(hashes, dict) else None
            check(filename + " SHA256", expected == actual_hash if expected else None,
                  "compare original bytes with manifest")
            rows = [read_json(line) for line in path.read_text(encoding="utf-8").splitlines()
                    if line.strip()]
            if not rows or any(not isinstance(row, dict) for row in rows):
                raise ValueError("empty file or non-object row")
            data[filename] = rows
            check(filename + " JSONL", True, f"{len(rows)} rows")
        except (ValueError, OSError) as e:
            check(filename + " JSONL", False, str(e))

    fields = ("id", "problem", "answer", "topic", "source", "group_id", "split")
    valid = {}
    for name in ("dataset.jsonl", "generated.jsonl", "test.jsonl"):
        if name not in data:
            continue
        rows = data[name]
        splits = {"train", "val", "test"} if name == "dataset.jsonl" else (
            {"train", "val"} if name == "generated.jsonl" else {"test"})
        good = all(all(isinstance(r.get(k), str) and r[k].strip() for k in fields)
                   and r["split"] in splits and r["topic"] in TOPICS
                   and r["answer"].strip().startswith(r"\boxed{")
                   and r["answer"].strip().endswith("}") for r in rows)
        if good:
            good = len({r["id"] for r in rows}) == len(rows)
        check(name + " schema / unique IDs / boxed", good, "structural checks only")
        if good:
            valid[name] = rows
    ds, gen, test = [valid.get(k) for k in ("dataset.jsonl", "generated.jsonl", "test.jsonl")]
    if ds is not None:
        check("D1 normalized count", len(ds) >= 2000, len(ds))
        check("D1 coverage and nonempty splits", {r["topic"] for r in ds} == TOPICS
              and {r["split"] for r in ds} == {"train", "val", "test"},
              dict(Counter(r["split"] for r in ds)))
        exact, groups, candidates = defaultdict(set), defaultdict(set), defaultdict(set)
        for row in ds + (gen or []):
            exact[fingerprint(row["problem"])].add(row["split"])
            groups[row["group_id"]].add(row["split"])
            candidates[candidate(row["problem"])].add(row["split"])
        n_exact = sum(len(v) > 1 for v in exact.values())
        n_group = sum(len(v) > 1 for v in groups.values())
        n_candidate = sum(len(v) > 1 for v in candidates.values())
        check("D1 split leakage", n_exact == n_group == 0,
              {"exact_cross_split": n_exact, "group_cross_split": n_group})
        check("D1 candidate variants review", n_candidate == 0,
              {"cross_split_candidates": n_candidate, "not exhaustive semantic proof": True})
        n_dupes = len(ds) - len({fingerprint(r["problem"]) for r in ds})
        check("D1 duplicate normalized problems", n_dupes == 0, n_dupes)
        if test is not None:
            check("D4 test topic coverage", {r["topic"] for r in test} == TOPICS,
                  dict(Counter(r["topic"] for r in test)))
            check("D1 frozen test exact content", {r["id"]: r for r in test}
                  == {r["id"]: r for r in ds if r["split"] == "test"},
                  "compare complete records, not just IDs")
    if gen is not None:
        check("D1 generator size and topics", len(gen) >= 3000 and {r["topic"] for r in gen} == TOPICS,
              {"rows": len(gen), "topics": dict(Counter(r["topic"] for r in gen))})
        check("D1 generator unique problems", len({fingerprint(r["problem"]) for r in gen}) == len(gen),
              "normalized textual fingerprints")
    if ds is not None and gen is not None and test is not None:
        overlap = {candidate(r["problem"]) for r in gen} & {candidate(r["problem"]) for r in test}
        check("D1 generator vs test", not overlap, {"candidate_overlap": len(overlap)})
        logs = data.get("parse.jsonl")
        if logs is not None:
            expected = {(kind, r["id"]): r for kind, rows in (("dataset", ds), ("generated", gen)) for r in rows}
            good = all(isinstance(r.get("corpus"), str) and isinstance(r.get("id"), str)
                       and type(r.get("parse_ok")) is bool and type(r.get("answer_ok")) is bool
                       and (r["parse_ok"] and r["answer_ok"] or
                            isinstance(r.get("reason"), str) and bool(r["reason"].strip())) for r in logs)
            keyed = {(r["corpus"], r["id"]): r for r in logs} if good else {}
            good = good and len(keyed) == len(logs) and set(keyed) == set(expected)
            check("D1 parse/answer evidence coverage", good, "one row per source corpus and ID")
            if good:
                n_parse = sum(keyed["dataset", r["id"]]["parse_ok"] for r in ds)
                n_test = sum(keyed["dataset", r["id"]]["parse_ok"] and keyed["dataset", r["id"]]["answer_ok"] for r in test)
                n_generated = sum(keyed["generated", r["id"]]["parse_ok"] and keyed["generated", r["id"]]["answer_ok"] for r in gen)
                check("D1 parse >95%", n_parse * 100 > len(ds) * 95, f"{n_parse}/{len(ds)}")
                check("D1 test 100% parse and answer", n_test == len(test), f"{n_test}/{len(test)}")
                check("D1 generator >=3000 parse and answer", n_generated >= 3000, f"{n_generated}/{len(gen)}")

    for filename, required in (("verifier.jsonl", VERIFIER), ("sandbox.jsonl", SANDBOX)):
        if filename not in data:
            continue
        rows = data[filename]
        valid_rows = all(isinstance(r.get("case_id"), str) and r["case_id"].strip()
                         and isinstance(r.get("category"), str)
                         and r["category"] in required and r.get("expected") == required[r["category"]]
                         and r.get("actual") == r.get("expected") for r in rows)
        good = valid_rows and len({r["case_id"] for r in rows}) == len(rows) and {r["category"] for r in rows} == set(required)
        if filename == "sandbox.jsonl":
            timeout = manifest.get("sandbox_timeout_seconds")
            good = good and type(timeout) in (int, float) and 2 <= timeout <= 5
            if good:
                good = all(type(r.get("elapsed_seconds")) in (int, float) and r["elapsed_seconds"] >= 0
                           and (r["category"] != "timeout" or timeout <= r["elapsed_seconds"] <= timeout + 1)
                           for r in rows)
        check("D2 " + filename + " log coverage/outcomes", good,
              "reported outcomes, not independent verifier/sandbox execution")
    provenance = manifest.get("provenance")
    meta_keys = ("dataset_source", "generator_version", "parser_version", "verifier_version",
                 "sandbox_version", "eval_version", "source_commit", "reviewer", "run_date",
                 "generator_seed", "split_seed", "reproduction_command", "log_uri")
    check("D5 provenance", isinstance(provenance, dict) and
          all(isinstance(provenance.get(k), str) and provenance[k].strip() for k in meta_keys)
          if manifest else None, "owner must verify original logs and versions")
    configs = manifest.get("configs")
    config_ok = isinstance(configs, dict) and set(configs) == set(CONFIGS) and all(
        isinstance(c, dict) and all(isinstance(c.get(k), str) and c[k].strip()
        for k in ("model", "seed", "generation", "verifier_version")) for c in configs.values())
    if config_ok:
        config_ok = (isinstance(provenance, dict)
                     and all(c["verifier_version"] == provenance.get("verifier_version") for c in configs.values())
                     and len({c["generation"] for c in configs.values()}) == 1)
    check("D4 five configs and shared evaluation settings", config_ok if manifest else None,
          "canonical config IDs; identical generation settings and verifier")
    if test is not None and "benchmark.jsonl" in data:
        rows = data["benchmark.jsonl"]
        expected = {(c, r["id"]) for c in CONFIGS for r in test}
        frozen_hash = report["files"].get("test.jsonl")
        shape = all(isinstance(r.get("config"), str) and isinstance(r.get("id"), str)
                    and r.get("test_hash") == frozen_hash and all(type(r.get(k)) is bool
                        for k in ("correct", "tool_error", "timeout")) for r in rows)
        counts = Counter((r["config"], r["id"]) for r in rows) if shape else Counter()
        complete = shape and set(counts) == expected and all(n == 1 for n in counts.values())
        check("D4 complete same-test benchmark", complete,
              {"expected": len(expected), "missing": len(expected - counts.keys()),
               "extra": len(counts.keys() - expected), "duplicate_pairs": sum(n > 1 for n in counts.values())})
        # Never publish metrics if ANY earlier check is failed/blocked.
        if complete and all(c["status"] == "PASS" for c in report["checks"]):
            topics = {r["id"]: r["topic"] for r in test}
            for config in CONFIGS:
                by_topic = {}
                for topic in ["all", *sorted(TOPICS)]:
                    subset = [r for r in rows if r["config"] == config and
                              (topic == "all" or topics[r["id"]] == topic)]
                    n = len(subset)
                    by_topic[topic] = {"N": n, **{k + "_pct": round(100 * sum(r[k] for r in subset) / n, 4)
                                      if n else None for k in ("correct", "tool_error", "timeout")}}
                report["metrics"][config] = by_topic
            base = report["metrics"]["baseline"]["all"]["correct_pct"]
            report["improvement"] = {c: {"percentage_points": round(
                report["metrics"][c]["all"]["correct_pct"] - base, 4),
                "relative_pct": round((report["metrics"][c]["all"]["correct_pct"] - base) / base * 100, 4)
                if base else None} for c in CONFIGS[1:]}
            report["kpi_acceptance"] = "PM/QA must confirm percentage interpretation and review error cases"
    statuses = {c["status"] for c in report["checks"]}
    report["status"] = "FAIL" if "FAIL" in statuses else ("BLOCKED" if "BLOCKED" in statuses else "READY_FOR_HUMAN_REVIEW")
    report["limitations"] = ["No untrusted expression execution or independent validation of upstream logs.",
        "Textual fingerprints cannot prove absence of semantic leakage; review candidates and source groups.",
        "READY_FOR_HUMAN_REVIEW is not project acceptance; PM/QA owns final decision."]
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bundle", type=Path, help="folder with manifest and JSONL reports")
    args = parser.parse_args()
    result = audit(args.bundle)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return {"READY_FOR_HUMAN_REVIEW": 0, "FAIL": 1, "BLOCKED": 2}[result["status"]]


if __name__ == "__main__":
    sys.exit(main())
