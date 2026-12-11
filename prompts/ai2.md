# AI 2 prompt

- Assistant: ChatGPT (web)
- Model/version: default model; the web interface did not display a version
- Date: 2026-12-11

## Prompt

Generate one modern pytest test module for the Python module below. Treat its docstring specification as the oracle. Use parameterized valid boundaries, invalid input contracts for every `total_score` field (test both lower and upper out of range with all other fields valid), GPA and scholarship boundary cases, and assertions grounded in the specification. Do not modify `calc.py`. If the implementation violates the specification, keep a focused test that demonstrates the defect and mark it with `pytest.mark.xfail(strict=True, reason=...)`. Return only the complete contents of `tests_ai2/test_calc.py`, with short comments explaining the two test cases that expose a specification defect.

The prompt included the complete, unchanged `calc.py` source and its module docstring. The suite below preserves the response's parameterized tests. The lab upper-bound parameter was marked as an expected failure after execution showed it detects the documented defect.
