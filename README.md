[![make.fun · u-gabrieldo-one-shot-typescript-prompt-formula-7166b351](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/Luis-00004/ts-prompt-formula-20261208/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/Luis-00004/ts-prompt-formula-20261208/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

# One-Shot TypeScript Prompt Formula

A reusable prompt formula a developer pastes to an AI coding agent to ship a
clean, zero-bug TypeScript app in one shot.

## Angle: fail-first pre-mortem + rejection protocol

Unlike a contract-first formula, this one starts from failure: the agent must
list the 5 most likely failure modes of the requested app — each with one
guard and one test — *before* writing any code, then build against that list.
It ends with a rejection protocol: the agent may not say "done" or "shipped"
until it pastes the typecheck, lint and test outputs as proof.

The formula covers role, strict typing with no escape hatches (`any`,
`@ts-ignore`, `@ts-expect-error`, non-null assertions, `as` casts to silence
the compiler), typed error handling, one test per failure mode plus a
happy-path test, and a non-negotiable gate (`npx tsc --noEmit`, `npx eslint .`,
tests). Placeholders `[APP]`, `[ROLE]`, `[STACK]`, `[TEST_CMD]`,
`[ENTRYPOINT]` and the `[CLI | LIBRARY | API]` variants keep it reusable
across projects.

## Usage

```sh
python3 main.py
```

Writes the formula to `/output/entry.txt` (UTF-8, under 1000 characters).

## Files

- `main.py` — stdlib-only entrypoint; writes `/output/entry.txt`
- `README.md` — this file
- `LICENSE` — MIT
