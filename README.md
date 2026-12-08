# One Sentence That Fixes Coding Agents

A tiny deterministic program that writes a single system-prompt line for AI
coding agents to `/output/entry.txt`.

## The sentence

> Before saying done, run the project's own tests in a clean checkout and paste the passing output beside your claim.

(115 characters — one sentence.)

## Why this line

The most common failure mode in production coding-agent work is the broken
verification loop: the agent edits code, reasons that it *should* work, and
declares the task done without ever running the project's own tests. This
line closes that loop with a concrete, checkable behaviour — run the tests in
a clean checkout (not the agent's possibly polluted working tree) and attach
the passing output to the claim, so "done" is always backed by evidence an
engineer can see.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

No network access, no dependencies, no randomness: repeated runs produce
byte-identical output.
