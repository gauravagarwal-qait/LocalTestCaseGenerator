
# Navigation Layer (Decision Making)

## Purpose
Routes user inputs to the correct specific SOPs and Tools.

## Routing Logic
1.  **User Interacts with UI**:
    - If `Generate` button clicked -> Trigger `TestGenerationSOP`.
2.  **TestGenerationSOP Execution**:
    - Call `nexus.test_generator.TestGenerator.generate_test_cases()`.
3.  **Result Handling**:
    - If Success -> Display JSON in Streamlit.
    - If Error -> Show Error Toaster in Streamlit.
