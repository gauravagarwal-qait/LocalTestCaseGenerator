# Project 1: Local Testcase Generator with Ollama

## Project Constitution

### 1. Data Schemas

#### Input Payload (User Prompt Template)
```json
{
  "project_name": "string",
  "feature_description": "string",
  "acceptance_criteria": [
    "string"
  ],
  "test_types": [
    "Happy Path",
    "Negative",
    "Edge Case",
    "Security"
  ]
}
```

#### Output Payload (Structure Test Cases)
```json
{
  "test_cases": [
    {
      "id": "TC_001",
      "title": "string",
      "description": "string",
      "preconditions": "string",
      "steps": [
        "1. Step one",
        "2. Step two"
      ],
      "expected_result": "string",
      "type": "Happy Path | Negative | Edge Case | Security",
      "priority": "High | Medium | Low"
    }
  ]
}
```

### 2. Behavioral Rules
- **Deterministic**: Logic must be predictable.
- **Self-Healing**: The system should handle errors gracefully (e.g., Ollama service down).
- **Privacy-First**: Run completely locally using Ollama.

### 3. Architectural Invariants
- **Model**: Ollama (Local LLM) specifically `llama3.2`.
- **Protocol**: B.L.A.S.T.
- **Architecture**: A.N.T. (Adapter: `ollama` lib, Nexus: `TestGenerator` class, Tool: UI Frontend).
- **Interface**: Web UI (Simple HTML/JS or Streamlit/Gradio - *Decision: Streamlit for fast prototyping*).

### 4. Constraints
- OS: Windows.
- No external API calls for LLM (Local only).
