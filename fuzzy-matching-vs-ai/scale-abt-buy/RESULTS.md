# Scale test 2: Abt-Buy products (2026-12-07)
Protocol hashed before code; code and thresholds frozen before test. One test run (amendment in PROTOCOL.md). Same image; qwen3:8b on the host.
Tune (552 Abt products, 557 true pairs): blocking recall 90.1%; model-code rule precision 96.8%; fuzzy never reached 99.5% precision, so upper = 101 (fuzzy decides no matches), lower 46.4; band 2,383.

## Test (529 Abt products, 540 true pairs, 2,645 candidates, blocking lost 53 = 9.8%)
| Setup | Found | False matches | Missed | Review | LLM calls |
|---|---|---|---|---|---|
| Rules (shared model code) | 305 (56.5%) | 8 | 53 | 2,332 | 0 |
| Rules + fuzzy | 305 (56.5%) | 8 | 53 | 2,292 | 0 |
| All three | 446 (82.6%) | 72 | 94 | 0 | 2,292 |
| All three + second field (price within 25%) | 318 (58.9%) | 13 | 94 | 187 | 2,292 |
| LLM only, random 1,000 candidates (208 true) | 180 (86.5%) | 23 | 28 | 0 | 1,000 |
| All three, same 1,000 pairs | 189 (90.9%) | 26 | 19 | 0 | - |
- LLM decided 205 matches: 141 right, 64 false. Pipeline LLM 2,292 calls, 2,010 s.
- Price as second field: false matches 72 -> 13, but 128 true matches to review (shops price differently; Buy often has no price).
## Limits
Products, 2010 listings; top-5 name blocking loses 9.8%; one local 8B model.
