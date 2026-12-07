# The Febrl 3 pipeline as platform steps

Two code steps that run the same pipeline as `../scale.py` inside any workflow or integration tool with a Python code step. They use the Python standard library only (no RapidFuzz, no pandas), so they fit sandboxed code steps that can't install packages.

| Step | File | Input | Output |
|---|---|---|---|
| 1. Load records | (your tool's connector or HTTP step) | | one item per record with `rec_id` and the nine Febrl fields as text |
| 2. Block, rules, score | `match_step.py` (all records at once) | the list of records | one item per candidate pair: `decision` (MATCH, NO MATCH or LLM), `ask`, `second_field`, and for `ask` pairs the LLM `messages` and JSON Schema `format` |
| 3. Ask the model | your tool's loop + LLM call (Ollama `/api/chat` or any API that takes a JSON Schema) | pairs with `ask` = true | the same pair plus the model's `answer` (JSON text) |
| 4. Final decision | `finish_step.py` (one pair at a time) | every pair, from step 2 or 3 | `all_three` and `all_three_second_field` decisions |
| 5. Write back / review | your tool's connector or review step | | |

Branch after step 2 on `ask`: true goes to step 3, false goes straight to step 4. Call the model with temperature 0, seed 1 and thinking off to repeat our answers.

`match_step.py` defines `transform(items)` and `finish_step.py` defines `transform(item)`. Adapt the entry point to your tool's convention if it differs.

If your tool's Python step works one item at a time, use `match_step_each.py`: pass all records in as one item (`{"records": [...]}`), and it returns one item with a `pairs` list. Then split that list into one item per pair (an unwind, split or iterate step) before the branch.

## Our run in a workflow platform

We ran these steps as a flow in Neblex Integration Fabric, on its on-premises Worker, with qwen3:8b through an Ollama connector: HTTP load, `match_step_each.py`, unwind, branch on `ask`, a loop calling the model, `finish_step.py`, and an HTTP step writing the decisions out. On the 2,500 test records it returned the same decision as `../scale.py` for all 7,068 candidate pairs, in about 13 minutes on a laptop.

`parity.py` checks that `match_step.py` gives the same candidate pairs, decisions and LLM requests as `../scale.py` on the test half (`export_input.py` writes the records it needs). On our run: 7,068 pairs, no differences.
