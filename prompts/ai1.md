# AI 1 prompt

- Assistant: OpenAI Codex
- Model/version: GPT-6
- Date: 2026-12-11

## Prompt

Write modern pytest tests for the attached `calc.py` module. Use the specification in its module docstring as the oracle. Cover valid boundaries, invalid inputs with `pytest.raises`, and parameterized cases for every `total_score` field. Preserve any test that demonstrates a mismatch between the implementation and the specification, and mark that test with `pytest.mark.xfail(strict=True)` and a reason. Do not modify `calc.py`.

## Generation note

The test file was drafted in this Codex session from the prompt above, then run against the unchanged module. The lab upper-bound test is retained as an expected failure because the implementation accepts 41 although the documented maximum is 40.
