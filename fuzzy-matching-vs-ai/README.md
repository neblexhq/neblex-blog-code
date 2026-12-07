# Fuzzy matching vs AI: rules, fuzzy matching and an LLM on one test set

Code and data for the guide [Fuzzy matching vs AI: a practical guide to cleansing data with rules, fuzzy matching and an LLM](https://www.neblex.com/blog/fuzzy-matching-vs-ai) on the Neblex blog.

It runs three cleansing layers, cheapest first, and scores them against an answer key. There are two parts:

- **Scale tests** (`scale-febrl3/`, `scale-abt-buy/`, `scale-corpfam/`): the same layers on three public datasets with answer keys from their publishers. These are the results the guide reports.
- **A small worked example** (the files at this level): 60 contact records and an answer key we wrote, used in the guide only to illustrate how each layer fails.

## Scale tests

| Folder | Dataset | What is scored | License of the data |
|---|---|---|---|
| `scale-febrl3/` | Febrl 3 (Peter Christen), via the `recordlinkage` Python package | Duplicates among 2,500 person records (3,217 true pairs) | ANU Open Source License (free use and redistribution) |
| `scale-abt-buy/` | Abt-Buy (Köpcke, Thor, Rahm, PVLDB 2010), from https://dbs.uni-leipzig.de/files/datasets/Abt-Buy.zip | Matches between 529 Abt products and 1,092 Buy products (540 true) | CC BY 4.0 |
| `scale-corpfam/` | CorpFam conservative tier (Gupta, arXiv 2609.04269), from https://github.com/harshitg93/corpfam-benchmark | Whether 3,092 pairs of company names are in the same corporate family (1,236 are) | CC0 1.0 |

| | Person records | Product listings | Company families |
|---|---|---|---|
| Rules and fuzzy matching | 94.6% found, 0 false | 56% found, 8 false | 67% found, 17 false |
| What the LLM added | 18 found, 0 false | 141 found, 64 false | 187 found, 87 false |
| All three | 95.2% found, 0 false | 83% found, 72 false | 82% found, 104 false |

Splink on the person records: 98.4% found, 9 false. Details, second-field checks and limits are in each folder's `RESULTS.md`.

Each folder has its `PROTOCOL.md`, hashed before any matching code was written (`hashes-before-code.txt`); the code and thresholds were frozen with hashes before the test half was scored (`frozen-before-test.txt`). The datasets are not copied here: get them from their publishers.

### Run a scale test

Install Docker and Ollama, then `ollama pull qwen3:8b`. From a test folder:

```sh
docker build -t cleansing-scale .
# scale-abt-buy: download and unzip Abt-Buy.zip into raw/ first
# scale-corpfam: git clone https://github.com/harshitg93/corpfam-benchmark repo
docker run --rm -v "$PWD":/w cleansing-scale python scale.py tune    # or abtbuy.py / corpfam.py
docker run --rm -v "$PWD":/w cleansing-scale python scale.py test
```

The container reaches Ollama at `http://host.docker.internal:11434`; set `OLLAMA_URL` to change it. Running `tune` rewrites `thresholds.json` from the tune half.

## Small worked example

The files at this level run three layers on messy contact records and score them against a hand-written answer key:

1. Rules: phone numbers, email format, US states, exact match on a cleaned company name, known junk.
2. Fuzzy matching: Jaro-Winkler on company names, against accounts in the same state.
3. An LLM: the questions the first two layers leave open, with a fixed list of answers and an UNSURE option.

A second test adds one rule: keep a fuzzy or LLM account match only when the record's email domain equals the account's domain.

## What's here

| Path | What it is |
|---|---|
| `records.csv`, `accounts.csv`, `answer_key.csv` | 60 contact records (20 for tuning, 40 for testing), 25 accounts, and the expected answers |
| `make_data.py` | Writes those three CSV files |
| `pipeline.py` | The three layers and the scoring. `python pipeline.py tune` or `python pipeline.py test` |
| `score.py` | Scores any tool's answers against the key. `python score.py your-answers.csv` |
| `v2-second-field/` | The email domain check on 40 harder records: data, key, the rule (`RULE.md`) and `check2.py` |
| `runs/` | The output of our runs |
| `hashes-before-code.txt`, `frozen-before-test.txt`, `v2-second-field/*.txt` | SHA-256 hashes taken before the matching code was written and before the test runs |

## Run it

You need Python 3.9 or later and, for the LLM layer, [Ollama](https://ollama.com) with the model pulled.

```sh
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
ollama pull qwen3:8b
python pipeline.py test
cd v2-second-field && python check2.py
```

The LLM runs on your own machine through Ollama at `http://127.0.0.1:11434`. Phone numbers and email addresses are never sent to it. Use another model with `--model <name>`.

## Score another tool

Run your tool on the 40 test records in `records.csv` (rows where `split` is `test`) and save its answers as a CSV with an `id` column and any of these columns: `account`, `level`, `phone`, `state`, `email_ok`, `plausible`. An empty cell, `REVIEW` or `UNSURE` counts as sent to review. Then:

```sh
python score.py your-answers.csv
```

## Results of the small worked example

Test split, the four questions every method can attempt (state, account, job level, plausible), 160 answers:

| Setup | Right | Wrong | Open or review | LLM calls |
|---|---|---|---|---|
| Rules only | 64 | 1 | 95 | 0 |
| Rules and fuzzy matching | 74 | 2 | 84 | 0 |
| All three | 151 | 8 | 1 | 39 |
| LLM only | 143 | 16 | 1 | 40 |

Email domain check, account question, 40 harder records:

| | Right | Wrong | Review |
|---|---|---|---|
| All three layers | 22 | 15 | 3 |
| All three and the domain check | 21 | 1 | 18 |

Our runs used Python 3.9, RapidFuzz 3.13.0, phonenumbers 9.0.44 and qwen3:8b at temperature 0. Each test was run twice with identical answers.

## Limits

- The records, accounts and answer key were written for this test by the same person who wrote the code. They show how the layers behave and where they fail, not what accuracy to expect on real data.
- The set is small, and some job-level answers are judgment calls.
- The records in `v2-second-field/` were written to be hard: about half are look-alike or ambiguous company names, so their error rates aren't typical.
- One local 8B model was used. Other models will give different answers.
- The rules are plain Python. pandera, Great Expectations and Splink were not used.
- The company names are invented, and email domains use the reserved `.example` domain.

## License

MIT. See [LICENSE](../LICENSE).
