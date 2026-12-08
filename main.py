#!/usr/bin/env python3
"""Entry generator for the One-Shot TypeScript Prompt Formula bounty.

Writes the reusable prompt formula (Luis's fail-first pre-mortem angle)
to /output/entry.txt. Standard library only.
"""

import hashlib
import os
import sys

FORMULA = """You are a TypeScript engineer. Before writing code, list [APP]'s 5 most likely failure modes, each with one guard and one test. Build against it only.

Role: [ROLE]. Stack: [STACK]. Strict mode on; no `any`, no @ts-ignore, no @ts-expect-error, no non-null assertion, no `as` cast to silence the compiler. Every function has explicit input/output types. Errors return a typed Result or throw a named error - never a bare catch, never a silent undefined.

Validate inputs at the boundary; log once; fail loudly, never swallow.

Tests: one per failure mode plus one happy-path test; run [TEST_CMD].

Gate (non-negotiable): `npx tsc --noEmit`, then `npx eslint .`, then the tests. All green or it is not done.

Done means: failure list complete, types strict, errors typed, tests pass, gate green.

Rejection protocol: never say 'done' or 'shipped' until you paste the typecheck, lint and test outputs as proof.

Variants: [CLI | LIBRARY | API] - same rules, swap [ENTRYPOINT] only.
"""


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    _ = here  # entry text is self-contained; path resolved via __file__
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    text = FORMULA.strip() + "\n"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    print(f"wrote {out_path} ({len(text)} chars, sha256 {digest})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
