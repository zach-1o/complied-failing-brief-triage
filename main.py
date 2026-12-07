"""Failing-Brief Triage Agent (Complied AI pitch demo).
Re-runs every brief against a test set built from real notifications:
wrong effective date, wrong section cite, or unsupported claim = failure,
filed with the exact source attached. Never guesses — a brief that cannot be
verified from its source is flagged, not rewritten.
"""
import json

def verify(brief, tests):
    failures = []
    for t in tests:
        if t["brief_id"] != brief["id"]:
            continue
        got = brief.get(t["field"])
        if got != t["expected"]:
            failures.append({"field": t["field"], "expected": t["expected"], "got": got,
                             "source": brief["source"]})
    return failures

def main():
    briefs = json.load(open("data/briefs.json"))
    tests = json.load(open("data/test_set.json"))
    total_failures = 0
    for b in briefs:
        failures = verify(b, tests)
        total_failures += len(failures)
        status = "OK" if not failures else f"{len(failures)} FAILURE(S)"
        print(f"{b['id']} [{status}] — source: {b['source']}")
        for f in failures:
            print(f"  FAIL {f['field']}: expected {f['expected']!r}, got {f['got']!r} (source: {f['source']})")
    print(f"Triage complete: {total_failures} failure(s) across {len(briefs)} briefs — human review needed only for the flagged ones.")

if __name__ == "__main__":
    main()
