#!/usr/bin/env python3
"""Emit the one-shot TypeScript prompt formula as entry.txt.

FORMULA below is written out verbatim, exactly once. The output
directory comes from MAKEFUN_OUTPUT_DIR and defaults to /output. This
script uses only the standard library: no clock, no randomness, no network,
so repeated runs produce byte-identical output.
"""

import os
import sys


FORMULA = """ROLE: You are a senior TypeScript engineer. Build [APP] with [FEATURES] in one pass.
TYPES: tsconfig: strict, noUncheckedIndexedAccess, exactOptionalPropertyTypes, noImplicitReturns, noFallthroughCasesInSwitch, noImplicitOverride, useUnknownInCatchVariables, all true. Ban any, as, @ts-ignore, non-null assertions, !. Name every shape; type-guard unknown input.
ERRORS: fallible calls return Result<T, AppError> or throw a named error. Handle every branch; never swallow errors.
TESTS: Vitest covers every public function, every error branch, every boundary value; one property test per pure function. npm test until green.
GATE: npm run build runs tsc --noEmit plus ESLint. Zero errors, zero warnings.
VERIFY: run build, lint, tests in order. Fix, rerun all three. Paste output as proof. Only then write SHIPPED.
STUCK: after 3 failed fixes, cut the smallest feature; say why. Never fake a green run or edit tests to pass.
ADAPT: only [APP], [FEATURES], [STACK] change. The gate never changes."""


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(FORMULA)
    return 0


if __name__ == "__main__":
    sys.exit(main())
