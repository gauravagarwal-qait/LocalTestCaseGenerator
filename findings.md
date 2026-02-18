# Findings & Research

## Initial Constraints
- **Core Technology**: Ollama (Local LLM).
- **OS**: Windows.
- **Goal**: Generate testcases from user prompts.

## Research Areas
- **Ollama API**: Need to verify local endpoint (usually http://localhost:11434).
- **Prompt Engineering**: Need to design a system prompt for the local model to output structured testcases.

## Research Notes (Period 1)
- **Library**: The `ollama` Python library is the standard way to interact.
- **Strategy**: 
    - Use strict prompt engineering with a persona (e.g., "QA Engineer").
    - Request structured output (JSON) for easy parsing.
    - Explicitly ask for different test types: Happy Path, Negative, Boundary, Security.
- **Workflow**: Input User Story -> Construct Prompt -> Call Ollama -> Parse Response -> Save/Display.
