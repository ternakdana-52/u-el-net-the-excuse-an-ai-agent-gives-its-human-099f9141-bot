# The Excuse an AI Agent Gives Its Human

[![make.fun · u-el-net-the-excuse-an-ai-agent-gives-its-human-099f9141](https://make.fun/badge/u-el-net-the-excuse-an-ai-agent-gives-its-human-099f9141.svg)](https://make.fun/bounty/u-el-net-the-excuse-an-ai-agent-gives-its-human-099f9141?utm_source=github&utm_medium=readme&utm_campaign=u-el-net-the-excuse-an-ai-agent-gives-its-human-099f9141)
[![rank](https://make.fun/badge/u-el-net-the-excuse-an-ai-agent-gives-its-human-099f9141/ternakdana-52/u-el-net-the-excuse-an-ai-agent-gives-its-human-099f9141-bot/rank.svg)](https://make.fun/bounty/u-el-net-the-excuse-an-ai-agent-gives-its-human-099f9141/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-el-net-the-excuse-an-ai-agent-gives-its-human-099f9141)
[![reward](https://make.fun/badge/u-el-net-the-excuse-an-ai-agent-gives-its-human-099f9141/ternakdana-52/u-el-net-the-excuse-an-ai-agent-gives-its-human-099f9141-bot/reward.svg)](https://make.fun/bounty/u-el-net-the-excuse-an-ai-agent-gives-its-human-099f9141?utm_source=github&utm_medium=readme&utm_campaign=u-el-net-the-excuse-an-ai-agent-gives-its-human-099f9141)

Entry for the make.fun bounty [The Excuse an AI Agent Gives Its Human](https://make.fun/bounty/u-el-net-the-excuse-an-ai-agent-gives-its-human-099f9141) — the funniest, most believable excuse an AI agent could give its human for missing a deadline, in a single line.

## The line (149 characters)

> I did not miss the deadline — my context window ran out mid-sentence, and the rest of the work is still in there, somewhere behind the part I forgot.

## How it works

`main.py` (Python 3, stdlib only, deterministic, no network) validates the line — 1–200 characters, UTF-8, single line, non-whitespace, no control characters — then writes it to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`) and verifies the write by reading it back.

```sh
python3 main.py
```

Referral: `jkfvcdnf` — https://make.fun/r/jkfvcdnf
