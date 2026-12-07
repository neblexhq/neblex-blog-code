# Scale test 3: CorpFam company names (2026-12-07)
Protocol hashed before code; code and thresholds frozen before test (frozen-before-test.txt). One test run (amendment in PROTOCOL.md). Same Docker image as the Febrl test; qwen3:8b in Ollama on the host.
Tune (val, 3,285 pairs): rule precision 99.65%; fuzzy upper 97.7, lower 0 (band = nearly every non-identical pair).

## Test (3,092 pairs, 1,236 same family: identical 792, visible 214, invisible 230)
| Setup | Found | False matches | Review | identical / visible / invisible found |
|---|---|---|---|---|
| Rules | 822 (66.5%) | 17 | 2,253 | 792 / 30 / 0 |
| Rules + fuzzy | 824 (66.7%) | 17 | 2,251 | 792 / 31 / 1 |
| All three | 1,011 (81.8%) | 104 (hard_string 68, same_block 36, random 0) | 517 | 792 / 198 / 21 |
| LLM only (all pairs) | 1,011 (81.8%) | 104 | 517 | 792 / 198 / 21 |
- LLM decided 274 matches: 187 right, 87 false. Layering saved 841 of 3,092 LLM calls (27%) with identical final answers. Pipeline LLM: 2,251 calls, 1,640 s.
- Invisible recall 9.1% vs the paper's best matching-stage 4.2% (different method and conditions; not a like-for-like comparison).
- No second field exists in this data, so the check could not run.
## Limits
Ownership (corporate family), not duplicates; names only; labels partly noisy per the paper; one local 8B model with limited, dated knowledge.
