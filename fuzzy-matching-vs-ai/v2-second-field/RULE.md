# Rule, written before the code and before any run
1. Run the frozen pipeline.py (rules, fuzzy at 93, LLM) unchanged.
2. If the account came from fuzzy matching or the LLM, accept it only when the record's email domain equals the account's known domain. Otherwise the answer becomes REVIEW.
3. Exact-name matches from rules and NEW answers are left alone. A domain never creates a match by itself.
Measure on the account question: right, wrong, review, with and without the check, from the same LLM answers. The cost is true matches sent to review.
