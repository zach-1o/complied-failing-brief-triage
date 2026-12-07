# Failing-Brief Triage Agent — Complied AI

Built for Amit Sahu's application — IIT Madras, Computer Science, Bengaluru, India. Available full-time now, remote from India.

## The problem
Complied AI's bar: 'A fluent wrong answer is worse than no answer' and every brief must 'stay tied to the source document'. Much of the early Junior AI Engineer work is evaluation — building test sets from real notifications and Act sections, fixing failing briefs, reporting what got better and what got worse. This agent re-runs every new brief against a test set nightly and files each failure with its source attached, so a human only reviews the real misses.

## What this does
See `main.py` — runnable with the Python standard library only, no API keys needed.
A deterministic mock stands in where a real LLM API would plug in (marked `LLM_SEAM` in the code); swap that function for an OpenAI/Gemini/Claude call and nothing else changes.

## Run it
```bash
python3 main.py        # demo on the sample data in data/
python3 eval.py        # runs the checks and prints a pass/fail report
```

## Push it to GitHub
```bash
cd complied-failing-brief-triage
git init
git add .
git commit -m "Initial commit: Failing-Brief Triage Agent — Complied AI"
git branch -M main
git remote add origin https://github.com/zach-1o/complied-failing-brief-triage.git
git push -u origin main
```
Repo name: `complied-failing-brief-triage` — create it on github.com/zach-1o first (empty repo, no README).
