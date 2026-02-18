
# Technical SOP: Local Test Case Generation

## Goal
Generate structured JSON test cases from user-provided project details and acceptance criteria using a local Llama3.2 model via Ollama.

## Inputs
- **Project Name** (String)
- **Feature Description** (String)
- **Acceptance Criteria** (String/List)
- **Test Types** (List[String]: Happy Path, Negative, etc.)

## Tool Logic
1.  **Receive Inputs**: Collect data from UI (`tools/app.py`).
2.  **Construct Prompt**: Format strings into a strict system prompt (`nexus/test_generator.py`).
3.  **Call Ollama**: Send prompt to `llama3.2` model.
4.  **Parse Response**: Extract JSON from the LLM's raw text response.
5.  **Validate JSON**: Ensure keys `test_cases`, `id`, `steps`, `expected_result` exist.
6.  **Return Data**: Pass structured data back to UI for display.

## Edge Cases
- **Ollama Down**: Return explicit error message "Ollama connection failed".
- **Invalid JSON**: If LLM returns non-JSON text, attempt to regex extract `{...}` or return "Parsing Error".
- **Empty Inputs**: UI should block submission if critical fields are missing.
