
import streamlit as st
import sys
import os
import pandas as pd
import json

# Add parent directory to path so we can import nexus modules
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from nexus.test_generator import TestGenerator

def set_custom_style():
    st.markdown("""
        <style>
        .main {
            padding: 2rem;
            background-color: #f8f9fa;
        }
        .stButton>button {
            width: 100%;
            background-color: #4CAF50;
            color: white;
            border-radius: 8px;
            padding: 0.75rem;
            font-weight: bold;
            border: none;
            transition: all 0.3s ease;
        }
        .stButton>button:hover {
            background-color: #45a049;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        }
        .stTextArea textarea {
            border-radius: 8px;
            border: 1px solid #ced4da;
        }
        .stTextInput input {
            border-radius: 8px;
            border: 1px solid #ced4da;
        }
        .css-1d391kg {
            padding-top: 3.5rem;
        }
        h1 {
            color: #2c3e50;
            font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif;
            font-weight: 700;
        }
        h2, h3 {
            color: #34495e;
        }
        .test-case-card {
            background-color: white;
            padding: 1.5rem;
            border-radius: 10px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.05);
            margin-bottom: 1rem;
            border-left: 5px solid #3498db;
        }
        .badge {
            display: inline-block;
            padding: 0.25em 0.4em;
            font-size: 75%;
            font-weight: 700;
            line-height: 1;
            text-align: center;
            white-space: nowrap;
            vertical-align: baseline;
            border-radius: 0.25rem;
            color: white;
        }
        .badge-success { background-color: #28a745; }
        .badge-danger { background-color: #dc3545; }
        .badge-warning { background-color: #ffc107; color: #212529; }
        .badge-info { background-color: #17a2b8; }
        </style>
    """, unsafe_allow_html=True)

def render_test_case(tc):
    priority_color = {
        "High": "#dc3545",
        "Medium": "#ffc107",
        "Low": "#28a745"
    }.get(tc.get('priority', 'Medium'), "#6c757d")
    
    type_badge = {
        "Happy Path": "#28a745",
        "Negative": "#dc3545",
        "Edge Case": "#fd7e14",
        "Security": "#6f42c1"
    }.get(tc.get('type', 'Other'), "#17a2b8")

    st.markdown(f"""
    <div class="test-case-card">
        <div style="display: flex; justify-content: space-between; align-items: start;">
            <h4 style="margin: 0; color: #2c3e50;">{tc.get('id', 'N/A')}: {tc.get('title', 'Untitled')}</h4>
            <span style="background-color: {priority_color}; color: white; padding: 2px 8px; border-radius: 12px; font-size: 0.8em;">{tc.get('priority', 'Medium')}</span>
        </div>
        <p style="color: #6c757d; font-size: 0.9em; margin-top: 0.5rem;">{tc.get('description', '')}</p>
        <div style="margin-top: 1rem;">
            <span style="background-color: {type_badge}; color: white; padding: 2px 8px; border-radius: 4px; font-size: 0.8em;">{tc.get('type', 'Type')}</span>
        </div>
        <hr style="margin: 1rem 0; border-top: 1px solid #eee;">
        <div style="font-size: 0.9em;">
            <strong>Preconditions:</strong> {tc.get('preconditions', 'None')}<br>
            <strong>Expected Result:</strong> {tc.get('expected_result', 'N/A')}
        </div>
        <details style="margin-top: 0.5rem; cursor: pointer;">
            <summary style="color: #3498db; font-weight: 500;">View Steps</summary>
            <ol style="margin-top: 0.5rem; padding-left: 1.2rem; color: #495057;">
                {''.join([f'<li>{step}</li>' for step in tc.get('steps', [])])}
            </ol>
        </details>
    </div>
    """, unsafe_allow_html=True)

def main():
    st.set_page_config(page_title="Local LLM Test Generator", page_icon="🧪", layout="wide")
    set_custom_style()
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown("## 🛠️ Configuration")
        with st.container():
            st.markdown("### Model Settings")
            model_name = st.selectbox("Select Model", ["llama3.2", "mistral", "llama3"], index=0)
            st.info(f"Running locally with **{model_name}**")
        
        st.markdown("---")
        
        with st.form("test_case_form"):
            st.markdown("### Input Details")
            project_name = st.text_input("Project Name", placeholder="e.g. E-Commerce Checkout")
            feature_desc = st.text_area("Feature Description", placeholder="Describe the feature logic...", height=150)
            acceptance_criteria = st.text_area("Acceptance Criteria", placeholder="- Valid login redirects to dashboard\n- Invalid login shows error...", height=150)
            
            test_types = st.multiselect(
                "Test Types",
                ["Happy Path", "Negative", "Edge Case", "Security", "Performance"],
                default=["Happy Path", "Negative"]
            )
            
            st.markdown("<br>", unsafe_allow_html=True)
            submitted = st.form_submit_button("Generate Test Cases 🚀")

    with col2:
        st.markdown("## 📋 Generated Test Cases")
        
        if submitted:
            if not feature_desc or not acceptance_criteria:
                st.error("Please fill in the Feature Description and Acceptance Criteria.")
            else:
                with st.spinner("🧠 Analyzing requirements & generating test cases..."):
                    generator = TestGenerator(model_name=model_name)
                    result = generator.generate_test_cases(project_name, feature_desc, acceptance_criteria, test_types)
                    
                    if "error" in result:
                        st.error(f"Failed to generate test cases: {result['error']}")
                    else:
                        test_cases = result.get('test_cases', [])
                        st.session_state['last_result'] = test_cases
                        
                        # Metrics Row
                        m1, m2, m3 = st.columns(3)
                        m1.metric("Total Cases", len(test_cases))
                        m2.metric("Happy Paths", len([tc for tc in test_cases if "Happy" in tc.get('type', '')]))
                        m3.metric("Edge/Negative", len([tc for tc in test_cases if "Negative" in tc.get('type', '') or "Edge" in tc.get('type', '')]))
                        
                        st.markdown("---")
                        
                        # Render Cards
                        for tc in test_cases:
                            render_test_case(tc)
                            
                        # Download Button
                        if test_cases:
                            # Convert to DataFrame for CSV
                            df = pd.DataFrame(test_cases)
                            # Flatten steps for CSV
                            df['steps'] = df['steps'].apply(lambda x: '\n'.join(x) if isinstance(x, list) else x)
                            csv = df.to_csv(index=False).encode('utf-8')
                            
                            st.download_button(
                                label="📥 Download as CSV",
                                data=csv,
                                file_name=f"{project_name}_test_cases.csv",
                                mime="text/csv"
                            )

        elif 'last_result' in st.session_state:
             # Re-render previous results if available
             test_cases = st.session_state['last_result']
             for tc in test_cases:
                render_test_case(tc)
        else:
            st.info("👈 Enter your requirements on the left to get started!")
            st.markdown("""
            ### How it works
            1. **Select your Model**: Ensure Ollama is running (`ollama serve`).
            2. **Describe Feature**: Paste your story or requirements.
            3. **Generate**: The AI creates structured, formatted test cases.
            """)

if __name__ == "__main__":
    main()
