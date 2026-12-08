# One-Shot TypeScript Prompt Formula

[![make.fun · u-gabrieldo-one-shot-typescript-prompt-formula-7166b351](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/chnasa/one-shot-typescript-prompt-formula-20261207/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/chnasa/one-shot-typescript-prompt-formula-20261207/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)


[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/)

Entry for the make.fun bounty **One-Shot TypeScript Prompt Formula**
(`u-gabrieldo-one-shot-typescript-prompt-formula-7166b351`, Growth, $2, 10 paid places).

## The formula

> ROLE: Senior TypeScript engineer. Build [APP] — [FEATURES] in one pass.
> TYPES: tsconfig strict:true, noUncheckedIndexedAccess:true, exactOptionalPropertyTypes:true, noImplicitReturns:true, noFallthroughCasesInSwitch:true, noImplicitOverride:true, useUnknownInCatchVariables:true. No `any`, `as`, @ts-ignore, non-null assertions, or `!`. Name every shape; type-guard unknown input.
> ERRORS: fallible calls return Result<T, AppError> or throw a named error. Handle every branch; never swallow.
> TESTS: Vitest covers each public function, error branch, boundary value; one property test per pure function. `npm test` till green.
> GATE: `npm run build` runs `tsc --noEmit` plus ESLint. Zero errors, zero warnings.
> VERIFY: run build, lint, tests in order. Fix, re-run all three. Paste outputs as proof. Only then write SHIPPED.
> STUCK: after 3 failed fixes, cut the smallest feature; say why. Never fake a green run or edit a test to pass.
> ADAPT: only [APP], [FEATURES], [STACK] change. Gate never changes.

A reusable, paste-as-written prompt formula for shipping a clean,
zero-bug TypeScript app in one shot: strict typing with no escape hatches,
explicit error handling, tests, a non-negotiable build + lint gate, a
verification loop with proof, and a stuck protocol. 998 characters.

## How it works

`main.py` (Python 3.13, stdlib only, no network, no randomness, no clock)
writes the fixed formula text to `/output/entry.txt`:

```bash
python3 main.py
cat /output/entry.txt
```

## Selection

The formula won an internal 12-variant pairwise tournament (Swiss, 4 rounds,
4–0 — variant v02, TSCONFIG DEPTH), was then fixed to v02r1 (STUCK protocol +
boundary-value / property-test phrasing), and passed the absolute judge panel
(Groq, Gemini, NVIDIA NIM all LAYAK SUBMIT; Cohere did not run — monthly trial
quota exhausted).
