"""Synthetic fixtures for the evidence checker, never real project findings."""
import copy
import json
import tempfile
from pathlib import Path
from audit_r02 import audit, sha, FILES, TOPICS, CONFIGS, VERIFIER, SANDBOX

def dump(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False) + "\n", encoding="utf-8")

def dump_rows(path, rows):
    path.write_text("".join(json.dumps(r, ensure_ascii=False)+"\n" for r in rows), encoding="utf-8")

def fixture(folder):
    topics = sorted(TOPICS)
    ds = [dict(id=f"d{i}", problem=f"fixture problem {i}", answer=r"\boxed{fixture}",
               topic=topics[i%4], source="synthetic", group_id=f"d{i}",
               split="test" if i<8 else ("val" if i<16 else "train")) for i in range(2000)]
    gen = [dict(id=f"g{i}", problem=f"generated fixture {i}", answer=r"\boxed{fixture}",
                topic=topics[i%4], source="synthetic", group_id=f"g{i}", split="train") for i in range(3000)]
    test = [r for r in ds if r["split"]=="test"]
    data = {"dataset.jsonl":ds,"generated.jsonl":gen,"test.jsonl":test,
            "parse.jsonl":[dict(corpus=kind,id=r["id"],parse_ok=True,answer_ok=True)
                           for kind,rows in (("dataset",ds),("generated",gen)) for r in rows],
            "verifier.jsonl":[dict(case_id=c,category=c,expected=e,actual=e) for c,e in VERIFIER.items()],
            "sandbox.jsonl":[dict(case_id=c,category=c,expected=e,actual=e,
                                  elapsed_seconds=3.1 if c=="timeout" else 0.1) for c,e in SANDBOX.items()]}
    for name, rows in data.items():
        dump_rows(folder/name, rows)
    h=sha(folder/"test.jsonl")
    data["benchmark.jsonl"]=[dict(config=c,id=r["id"],test_hash=h,correct=(i%2==0),
                                  tool_error=(i==0),timeout=(i==1)) for c in CONFIGS for i,r in enumerate(test)]
    dump_rows(folder/"benchmark.jsonl", data["benchmark.jsonl"])
    prov={k:"synthetic-only" for k in ("dataset_source","generator_version","parser_version","verifier_version",
          "sandbox_version","eval_version","source_commit","reviewer","run_date","generator_seed","split_seed",
          "reproduction_command","log_uri")}
    manifest=dict(sha256={f:sha(folder/f) for f in FILES},provenance=prov,
        sandbox_timeout_seconds=3,configs={c:dict(model="fixture",seed="0",generation="fixture-config",
                                                   verifier_version="synthetic-only") for c in CONFIGS})
    dump(folder/"manifest.json",manifest)
    return data,manifest

def run_variant(name, mutate, want, change=None):
    with tempfile.TemporaryDirectory() as d:
        folder=Path(d)
        data,manifest=fixture(folder)
        mutate(folder,data,manifest)
        if change:
            for filename in change:
                if filename in data:
                    dump_rows(folder/filename,data[filename])
                    manifest["sha256"][filename]=sha(folder/filename)
            dump(folder/"manifest.json",manifest)
        out=audit(folder)
        assert out["status"]==want, (name,out["status"],out["checks"])
        if want!="READY_FOR_HUMAN_REVIEW": assert not out["metrics"], name
        print(f"PASS {name}: {want}")

def bad_parse(f,d,m):
    for r in d["parse.jsonl"]:
        if r["corpus"]=="dataset" and int(r["id"][1:])<100:
            r.update(parse_ok=False,answer_ok=False,reason="synthetic negative")
def leaky(f,d,m):
    d["dataset.jsonl"][100]["problem"]=d["dataset.jsonl"][0]["problem"]
def malformed(f,d,m):
    d["dataset.jsonl"][100]["topic"]="invalid"
def missing_pair(f,d,m):
    d["benchmark.jsonl"].pop()
def duplicate_pair(f,d,m):
    d["benchmark.jsonl"].append(copy.deepcopy(d["benchmark.jsonl"][0]))
def wrong_hash(f,d,m):
    d["benchmark.jsonl"][0]["test_hash"]="wrong"
def bad_verifier(f,d,m):
    d["verifier.jsonl"][0]["actual"]="incorrect"
def wrong_sandbox(f,d,m):
    d["sandbox.jsonl"][0]["elapsed_seconds"]=0.01
def generated_overlap(f,d,m):
    d["generated.jsonl"][0]["problem"]=d["dataset.jsonl"][0]["problem"]
def changed_frozen(f,d,m):
    d["test.jsonl"][0]["answer"]=r"\boxed{changed}"
def wrong_generation(f,d,m):
    m["configs"]["sft"]["generation"]="different"
    dump(f/"manifest.json",m)
def missing_file(f,d,m):
    (f/"verifier.jsonl").unlink()
def tampered(f,d,m):
    with (f/"dataset.jsonl").open("a") as out: out.write("\n")
def missing_generated_evidence(f,d,m):
    d["parse.jsonl"].pop()
def invalid_json(f,d,m):
    with (f/"dataset.jsonl").open("a") as out: out.write('{"id":"a","id":"b"}\n')

if __name__=="__main__":
    run_variant("complete synthetic bundle",lambda *_:None,"READY_FOR_HUMAN_REVIEW")
    run_variant("blind missing verifier file",missing_file,"BLOCKED")
    for name,fn,files in [
        ("malformed schema",malformed,["dataset.jsonl"]),
        ("cross-split leak",leaky,["dataset.jsonl"]),
        ("95% parse not >95%",bad_parse,["parse.jsonl"]),
        ("generator overlaps test",generated_overlap,["generated.jsonl"]),
        ("incomplete generated verification",missing_generated_evidence,["parse.jsonl"]),
        ("modified frozen question/answer",changed_frozen,["test.jsonl"]),
        ("failed verifier",bad_verifier,["verifier.jsonl"]),
        ("invalid timeout evidence",wrong_sandbox,["sandbox.jsonl"]),
        ("missing benchmark pair",missing_pair,["benchmark.jsonl"]),
        ("duplicate benchmark pair",duplicate_pair,["benchmark.jsonl"]),
        ("wrong benchmark test hash",wrong_hash,["benchmark.jsonl"]),
        ("different evaluation settings",wrong_generation,[]),
        ("manifest hash mismatch",tampered,[]),
        ("duplicate JSON keys",invalid_json,[])]:
        run_variant(name,fn,"FAIL",files)
    print("16/16 scenarios behaved as expected (synthetic fixtures only)")
