# Mutation survivors

Tool: cosmic-ray 8.9.0 on `src/pyproject2sphinx`, round 1 (e3221f0): 49 of 53 killed, 4 survived, all equivalent (reasoned, not proven).

| Class | Count | Mutants | Reason |
|---|---|---|---|
| equivalent | 1 | `_is_optional` `is` to `==` (line 40 of `pyproject2sphinx.py`) | It returns a bool, so both agree |
| equivalent | 3 | `__name__ == "__main__"` comparisons | Agree for the names Python gives this module |
| logging-only | 0 | | |
| unreachable | 0 | | |
| needs-a-slow-test | 0 | | |
| needs-network | 0 | | |

