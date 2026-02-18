
import ollama
import sys

def verify_ollama():
    print("[*] Checking Ollama Connection...")
    try:
        # Simple test to list models
        response = ollama.list()
        print("[+] Ollama responded.")
        
        # Taking a peek at the response structure for debugging
        # print(f"DEBUG: {response}") 

        # Handling different potential return types (dict vs object)
        models = []
        if hasattr(response, 'models'):
            models = response.models
        elif isinstance(response, dict) and 'models' in response:
            models = response['models']
        else:
            print("[-] Unexpected response format.")
            sys.exit(1)

        available_names = []
        for m in models:
            if hasattr(m, 'model'):
                available_names.append(m.model)
            elif isinstance(m, dict) and 'name' in m:
                available_names.append(m['name'])
            else:
                 # Fallback/Debug
                 available_names.append(str(m))

        print(f"[+] Available Models: {available_names}")
        
        bg_model = "llama3.2"
        found = False
        for name in available_names:
            if bg_model in name:
                found = True
                break
        
        if found:
             print(f"[+] Model {bg_model} found.")
        else:
             print(f"[-] Model {bg_model} NOT found in list. Please run 'ollama pull llama3.2'")
             
    except Exception as e:
        print(f"[-] ERROR: Could not connect to Ollama. Make sure it is running.")
        print(f"Details: {e}")
        # print(f"Exception type: {type(e)}")
        sys.exit(1)

if __name__ == "__main__":
    verify_ollama()
