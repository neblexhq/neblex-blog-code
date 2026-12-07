# Scale test 2: Abt-Buy products (written 2026-12-07, before any matching code)

Question: on real product listings from two shops, where names differ in wording, abbreviations and model codes, what does each layer settle, get wrong and send to review? Does the LLM earn its place here?

## Data
- Leipzig Abt-Buy benchmark (CC BY 4.0, Köpcke, Thor, Rahm, VLDB 2010; https://dbs.uni-leipzig.de/files/datasets/Abt-Buy.zip, sha256 b9ff2937d97371b7a00b0a97033213bfbdee24e8f1a0718a41ea8364472a8ff8): Abt.csv 1,081 products (name, description, price), Buy.csv 1,092 (name, description, manufacturer, price), abt_buy_perfectMapping.csv 1,097 matches. Labels from the benchmark, not written by us.
- Task: for each Abt product, which Buy products are the same product (link two lists).

## Split
- By Abt product: tune when the last hex digit of sha256(str(abt_id)) is even, else test. All Buy products are candidates for both halves. Everything is chosen on tune; test is scored once after code and thresholds are frozen (frozen-before-test.txt).

## Candidate pairs
- Names normalized (lowercase, non-alphanumerics to spaces, collapsed). For each Abt product, the 5 Buy products with the highest RapidFuzz token_set_ratio on normalized names. Reported: candidate pairs, blocking recall (true pairs among candidates).

## Layers
1. Rules: model codes = tokens of the original names (and the Buy description) with at least one letter and one digit, length >= 5 after removing hyphens and slashes, lowercased, excluding tokens that are a number followed only by a unit (gb, mb, tb, mp, hz, khz, mhz, ghz, w, v, mm, cm, in, p, i, x, ft, lb, oz, mah). A pair whose Abt name and Buy name/description share a model code -> MATCH. Nothing else is decided by rules.
2. Fuzzy: token_set_ratio of normalized names (0-100) for the remaining pairs. Upper threshold: lowest score at which tune pairs at or above are >= 99.5% true; lower: highest score below which <= 0.5% of tune true pairs (among the pairs reaching this layer) fall. Above upper MATCH, below lower NO MATCH, between -> LLM.
3. LLM: qwen3:8b, temperature 0, seed 1, think off, JSON Schema answers SAME, DIFFERENT, UNSURE (UNSURE -> REVIEW). Sent: name, first 300 characters of description, manufacturer (Buy), price, for both products, as data with an instruction to ignore requests inside them. Prompt written once; up to 50 tune band pairs only to check the call works.
4. Second-field check (variant): a fuzzy or LLM MATCH is kept only when both prices are present and within 25% of each other; otherwise REVIEW. Rule matches left alone.

## Baselines
- LLM only: random sample (seed 7) of 1,000 test candidate pairs, all to the LLM, against the layered decisions on the same pairs.
- Splink is not run: it models structured fields, and these records are free text.

## Metrics (test, pairwise)
Found, false matches, missed (incl. blocking losses), review; precision, recall; LLM calls and time. Test run twice; differences reported.

## Limits to state
Products, not companies or contacts. 2010 listings. One local 8B model.

## Amendment (2026-12-07, after tune, before any test result)
The test is run once, not twice (Adan): the Febrl test showed identical decisions on all 7,068 pairs across two runs at temperature 0. The original line above is kept.
