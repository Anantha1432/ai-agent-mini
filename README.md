# ai-agent-mini

A mini, dependency-free AI agent written in Python (standard library only).

## What it does

`MiniAgent` implements a tiny agent loop: it reads commands from stdin and maps them to a small set of built-in tools:

- `add a b`, `subtract a b`, `multiply a b`, `divide a b` — arithmetic
- `echo text` — echo a message back
- `time` — print the current time
- `joke` — print a programmer joke
- `help` — list available tools

Any unrecognized command is echoed back.

## Run

    python mini_agent.py

Example session:

    >>> add 2 3
    5
    >>> joke
    Why do programmers prefer dark mode? Because light attracts bugs.
    >>> hello there
    hello there

## Files

- `mini_agent.py` — the agent and its tools
- `.gitignore`
- `index.html` — web version with Cheaper Inference wired in
- `README.md`
