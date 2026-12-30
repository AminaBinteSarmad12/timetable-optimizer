# AI Usage

## Tool
Claude (chat).

## What the AI did
Claude planned the steps, wrote the code and tests, and drafted these documents. I ran the commands, checked the output, and committed the work.

## Representative prompts
- "I'm choosing timetable optimizer B01 help me complete it step by step"
- "im doing all of it alone give me step by step on what to do"
- Pasting terminal output and errors and asking what to do next.

## Problems and corrections
- PowerShell blocked the virtual environment script.
- The first A* repair hung when room R1 closed. A tie-break change was not enough; adding MRV and forward checking fixed it.

## Validation
Unit tests, the hard-constraint checker, a greedy baseline and an impossible dataset.
