"""Checks: the planted wrong date (BR-203) is caught; correct briefs pass; failures carry their source."""
import json, sys
sys.path.insert(0, ".")
from main import verify

def check(name, cond):
    print(("PASS" if cond else "FAIL"), "-", name); return cond

briefs = json.load(open("data/briefs.json"))
tests = json.load(open("data/test_set.json"))
by_id = {b["id"]: b for b in briefs}
ok = True
ok &= check("BR-201 passes all checks", verify(by_id["BR-201"], tests) == [])
ok &= check("BR-202 passes all checks", verify(by_id["BR-202"], tests) == [])
f203 = verify(by_id["BR-203"], tests)
ok &= check("BR-203 wrong effective date is caught", len(f203) == 1 and f203[0]["expected"] == "2026-11-30")
ok &= check("failure carries its source document", "SEBI" in f203[0]["source"])
print("ALL PASS" if ok else "SOME FAILED")
sys.exit(0 if ok else 1)
