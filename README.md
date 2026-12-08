# One-Shot TypeScript Prompt Formula

[![make.fun · u-gabrieldo-one-shot-typescript-prompt-formula-7166b351](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/chnasa/one-shot-typescript-prompt-formula-20261207/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/chnasa/one-shot-typescript-prompt-formula-20261207/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

Entry for the [make.fun bounty "One-Shot TypeScript Prompt Formula"](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351): a compact, 994-character prompt formula that turns a single request into a strict, tested, shippable TypeScript app in one pass.

## The formula

Eight named slots, each doing one job:

- **ROLE** — senior TypeScript engineer; build `[APP]` with `[FEATURES]` in one pass.
- **TYPES** — seven strict `tsconfig` flags on, `any` / `as` / escape hatches off; every shape named, unknown input type-guarded.
- **ERRORS** — fallible calls return `Result<T, AppError>` or throw a named error; every branch handled, nothing swallowed.
- **TESTS** — Vitest over every public function, error branch, and boundary value, plus one property test per pure function.
- **GATE** — `npm run build` runs `tsc --noEmit` plus ESLint; zero errors, zero warnings.
- **VERIFY** — build, lint, tests in order; fix and rerun all three; paste the output as proof before writing `SHIPPED`.
- **STUCK** — after three failed fixes, cut the smallest feature and say why; never fake a green run.
- **ADAPT** — only `[APP]`, `[FEATURES]`, `[STACK]` change; the gate never changes.

## How it works

`main.py` (Python 3, standard library only) writes the formula verbatim to `entry.txt` inside the directory set by `MAKEFUN_OUTPUT_DIR` (default `/output`). No clock, no randomness, no network, so every run produces byte-identical output.

```sh
python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

Verified deterministic: two runs to separate empty directories produced byte-identical `entry.txt` (994 bytes, SHA-256 `8c51f7007f35f7f3a3e3bedeef0f59f87e8264d0e0a96ba3f94ec9161f7d3de1`).

## License

MIT — see [LICENSE](LICENSE).
