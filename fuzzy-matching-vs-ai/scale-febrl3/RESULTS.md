# Scale test 1: Febrl 3 (2026-12-07)

Protocol: PROTOCOL.md (hashed before code: hashes-before-code.txt). Code and thresholds frozen before the test split (frozen-before-test.txt). Docker image python:3.12-slim + recordlinkage 0.16, splink 5.0.0, rapidfuzz 3.14.3 (Dockerfile); qwen3:8b in Ollama on the host (M3 Pro, 18 GB). Test run twice: identical decisions on all 7,068 pairs.

Data: Febrl 3, 5,000 generated person records (2,000 originals, 3,000 duplicates), labels from the generator, not written by us. Split by person: tune 2,500 records / 3,321 true pairs; test 2,500 / 3,217.
Tune: blocking recall 98.9%, 6,920 candidates; fuzzy upper 63.1, lower 46.5; Splink threshold 0.0056 (99.5% precision rule); 590 band pairs; LLM smoke 50 calls.

## Test split (3,217 true pairs; 7,068 candidates; blocking lost 48 = 1.5%)
| Setup | Found | False matches | Missed | Review | LLM calls |
|---|---|---|---|---|---|
| Rules only | 955 (29.7%) | 0 | 48 | 6,113 | 0 |
| Rules + fuzzy | 3,044 (94.6%) | 0 | 54 | 674 | 0 |
| All three | 3,062 (95.2%) | 0 | 155 | 0 | 674 |
| All three + second field | 2,936 (91.3%) | 0 | 155 | 126 | 674 |
| Splink | 3,166 (98.4%) | 9 | 51 | 0 | 0 |
| LLM only, random 1,000 candidate pairs (430 true) | 231 (53.7%) | 0 | 199 | 0 | 1,000 |
| All three, same 1,000 pairs | 415 (96.5%) | 0 | 15 | 0 | - |

- Matches by layer (all three): rules 955, fuzzy 2,089, LLM 18. LLM band: 674 pairs, 119 true; LLM found 18, called 101 DIFFERENT, no false matches. Pipeline LLM time 694 s / 570 s (two runs).
- Hard band duplicates are heavily corrupted (swapped given/surname, different first name and birth year at the same address). Splink's 9 false matches: same common name (e.g. Aidan Nguyen) at different addresses, at its very low tune threshold.
- Second-field check (date of birth, or postcode + street number): no false matches to stop; 126 true matches to review.

## Limits
Generated records with the generator's corruption patterns (typos, swaps, missing values); persons, not companies; no abbreviation or trade-name cases. One local 8B model. 99.5% precision targets are a choice.
