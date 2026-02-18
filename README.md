
# 🧪 Local AI Test Case Generator

This project is a **Privacy-First** test case generator that runs **100% Locally** on your machine. It uses [Ollama](https://ollama.com/) (running `llama3.2`) to analyze requirements and generate structured test cases, ensuring your data never leaves your environment.

## 🏗️ Architecture

The project follows the **A.N.T. (Adapter, Nexus, Tools)** architecture:

```mermaid
graph TD
    User[User] -->|Input Req| UI[Tools Layer: Streamlit UI]
    UI -->|Trigger| Nexus[Nexus Layer: TestGenerator]
    Nexus -->|Construct Prompt| Adapter[Adapter: Ollama Client]
    Adapter -->|Inference| Model[Local LLM: Llama 3.2]
    Model -->|JSON Response| Adapter
    Adapter -->|Structured Data| Nexus
    Nexus -->|Final Test Cases| UI
    UI -->|Display/Export| User
```

### Components
1.  **Tools (UI)**: A Python Streamlit app (`tools/app.py`) for user interaction.
2.  **Nexus (Logic)**: A Python class (`nexus/test_generator.py`) that handles prompt engineering and logic.
3.  **Adapter (LLM)**: The `ollama` Python library connecting to the local model.

---

## 🚀 Getting Started

### Prerequisites

1.  **Python 3.10+** installed.
2.  **Ollama** installed from [ollama.com](https://ollama.com).
3.  Pull the Llama 3.2 model:
    ```bash
    ollama pull llama3.2
    ```

### Installation

1.  Clone the repository:
    ```bash
    git clone https://github.com/gauravagarwal-qait/LocalTestCaseGenerator.git
    cd LocalTestCaseGenerator
    ```

2.  Install dependencies:
    ```bash
    pip install ollama streamlit pandas
    ```

### Running the App

1.  Start the Streamlit application:
    ```bash
    streamlit run tools/app.py
    ```
2.  Open your browser at `http://localhost:8501`.

---

## 💡 How to Use

1.  **Select Model**: Choose `llama3.2` from the sidebar.
2.  **Enter Details**:
    *   **Project Name**: e.g., "Login Module".
    *   **Feature Description**: Explain what the feature does.
    *   **Acceptance Criteria**: Paste your ACs or User Story.
3.  **Select Test Types**: Choose "Happy Path", "Negative", "Security", etc.
4.  **Generate**: Click the "Generate Test Cases 🚀" button.
5.  **Export**: Download the results as a CSV file.

## 🛡️ License

MIT License. Local & Private for your Testing Needs.
