
import ollama
import json

class TestGenerator:
    """
    Nexus Layer: Handles the business logic for generating test cases.
    It constructs the prompt and interacts with the Ollama Adapter.
    """
    def __init__(self, model_name="llama3.2"):
        self.model_name = model_name

    def generate_test_cases(self, project_name, feature_desc, acceptance_criteria, test_types):
        """
        Generates structured test cases based on user input.
        """
        prompt = self._construct_prompt(project_name, feature_desc, acceptance_criteria, test_types)
        
        try:
            print(f"[Nexus] Sending prompt to {self.model_name}...")
            response = ollama.chat(model=self.model_name, messages=[
                {
                    'role': 'system',
                    'content': 'You are an expert QA Automation Engineer. You must output ONLY valid JSON. No other text.'
                },
                {
                    'role': 'user',
                    'content': prompt
                }
            ])
            
            content = response['message']['content']
            # Find JSON content if the model adds extra text
            start = content.find('{')
            end = content.rfind('}') + 1
            if start != -1 and end != -1:
                json_str = content[start:end]
                return json.loads(json_str)
            else:
                raise ValueError("No JSON found in response")
                
        except Exception as e:
            print(f"[Nexus] Error generating test cases: {e}")
            return {"error": str(e)}

    def _construct_prompt(self, project_name, feature_desc, acceptance_criteria, test_types):
        return f"""
        Generate a set of detailed test cases for the following feature.
        
        Project: {project_name}
        Feature Description: {feature_desc}
        Acceptance Criteria:
        {acceptance_criteria}
        
        Required Test Types: {', '.join(test_types)}
        
        Output Format:
        Return a JSON object with this exact structure:
        {{
          "test_cases": [
            {{
              "id": "TC_001",
              "title": "Concise title",
              "description": "What is being tested",
              "preconditions": "Setup steps",
              "steps": ["1. Step 1", "2. Step 2"],
              "expected_result": "Expected outcome",
              "type": "Test Type (Happy Path, Negative, etc.)",
              "priority": "High/Medium/Low"
            }}
          ]
        }}
        """
