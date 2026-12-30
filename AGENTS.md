# Guide for AI coding agents

## Project
Python command-line timetable optimizer. Data is JSON in `data/`.

## Structure
`src/` code, `tests/` unittest files, `data/` inputs, `results/` experiment output.

## Conventions
- Small functions with clear names.
- A timetable is a list of dicts with `course`, `day`, `slot`, `room`.
- `checker.check` is the single authority on validity.

## Constraints
- Never weaken a hard constraint to make a test pass.
- Use synthetic data only; no credentials.
- Run `python -m unittest discover tests` before committing.
