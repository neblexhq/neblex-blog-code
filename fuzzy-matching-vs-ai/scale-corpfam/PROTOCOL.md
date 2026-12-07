# Scale test 3: CorpFam company names (written 2026-12-07, before any matching code)

Question: when the link between two company records is ownership (subsidiary and parent), which the name may not show, what do rules, fuzzy matching and an LLM recover, and how many false matches do they make?

## Data
- CorpFam conservative tier (data CC0 1.0; repo github.com/harshitg93/corpfam-benchmark at bbc1bb525238f707592085631f6be75189fa121f; corpfam_pairs_conservative.jsonl sha256 46c4a0dd32b4a3c202c711e13818e199523177166ea2941c66b06738befe2c51). Pairs of US federal supplier names with label 1 = same corporate family (from suppliers' own federal registrations), 0 = a child paired with a different family's parent (negative kinds random, hard_string, same_block). Labels not written by us; the paper reports they are partly noisy (about half of name-invisible links corroborated by SEC filings).
- We use the benchmark's own splits: val (3,285 pairs) for tuning, test (3,092 pairs) for scoring. Pairs are given, so there is no blocking stage here; the paper reports blocking as the main failure, and we test only the matching stage.

## Layers (names only; the pairs carry no other fields)
1. Rules: names equal after normalization (lowercase, non-alphanumerics to spaces, collapse spaces, drop trailing legal forms inc, incorporated, llc, ltd, limited, corp, corporation, co, company, plc, sa, s a, sas, srl, gmbh, ag, bv, nv, pty, lp, llp, spa, ab, oy, se, kk, ltda) -> MATCH.
2. Fuzzy: Jaro-Winkler x100 on normalized names; thresholds from val by the same 99.5% precision / 0.5% missed rules as tests 1 and 2.
3. LLM: qwen3:8b, temperature 0, seed 1, think off, JSON Schema SAME_FAMILY, DIFFERENT, UNSURE (UNSURE -> REVIEW). Question: do these two companies belong to the same corporate family (one owns the other, or they share an ultimate parent)? Names sent as data. Prompt written once; up to 50 val band pairs only to check the call works.
- No second-field check (no second field exists). No Splink.

## Baselines
- LLM only: every test pair to the LLM (cached answers shared with the layered run).

## Metrics (test)
Per visibility stratum (identical, visible, invisible): positives found (recall), sent to review; false matches on negatives overall and by negative kind; LLM calls and time. Test run twice; differences reported.

## Limits to state
Ownership, not duplicates. Names only. Partly noisy labels. One local 8B model whose knowledge of corporate ownership is limited and dated.

## Amendment (2026-12-07, after tune, before any test result)
The test is run once, not twice (Adan): the Febrl test showed identical decisions on all 7,068 pairs across two runs at temperature 0. The original line above is kept.
