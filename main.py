#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula — writes the formula text to /output/entry.txt.

Deterministic: stdlib only, no clock, no randomness, no network.
Output dir: $MAKEFUN_OUTPUT_DIR if set, else /output.
"""

import os

FORMULA = 'ROLE: Senior TypeScript engineer. Build [APP] — [FEATURES] in one pass.\nTYPES: tsconfig strict:true, noUncheckedIndexedAccess:true, exactOptionalPropertyTypes:true, noImplicitReturns:true, noFallthroughCasesInSwitch:true, noImplicitOverride:true, useUnknownInCatchVariables:true. No `any`, `as`, @ts-ignore, non-null assertions, or `!`. Name every shape; type-guard unknown input.\nERRORS: fallible calls return Result<T, AppError> or throw a named error. Handle every branch; never swallow.\nTESTS: Vitest covers each public function, error branch, boundary value; one property test per pure function. `npm test` till green.\nGATE: `npm run build` runs `tsc --noEmit` plus ESLint. Zero errors, zero warnings.\nVERIFY: run build, lint, tests in order. Fix, re-run all three. Paste outputs as proof. Only then write SHIPPED.\nSTUCK: after 3 failed fixes, cut the smallest feature; say why. Never fake a green run or edit a test to pass.\nADAPT: only [APP], [FEATURES], [STACK] change. Gate never changes.\n'


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
