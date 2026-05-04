```python
import os
import time
import google.generativeai as genai
from typing import Dict, Any

# ==========================================
# CONFIGURATION & API SETUP
# ==========================================
# The environment provides the API key at runtime
API_KEY = "" 
genai.configure(api_key=API_KEY)

class AIInboxIntelliSense:
    def __init__(self):
        # Using gemini-2.5-flash-preview-09-2025 as per environment requirements
        self.model_name = "gemini-2.5-flash-preview-09-2025"
        self.model = genai.GenerativeModel(
            model_name=self.model_name,
            system_instruction="You are an elite Executive Assistant. Your goal is to process incoming emails with 100% accuracy, providing intent categorization, a 1-sentence summary, and a professional draft reply."
        )

    def process_email(self, email_body: str) -> Dict[str, Any]:
        """
        Processes email text using Gemini API with exponential backoff.
        """
        prompt = f"""
        Analyze the following email and provide a structured response.
        
        EMAIL BODY:
        \"\"\"{email_body}\"\"\"

        REQUIRED OUTPUT FORMAT (JSON):
        {{
          "intent": "Categorize as: Urgent, Inquiry, Meeting, or Newsletter",
          "summary": "A 1-sentence executive summary",
          "reply": "A professional, concise smart reply"
        }}
        """

        # Exponential Backoff Implementation
        retries = 5
        for i in range(retries):
            try:
                response = self.model.generate_content(
                    prompt,
                    generation_config={"response_mime_type": "application/json"}
                )
                import json
                return json.parse(response.text)
            except Exception:
                if i == retries - 1:
                    return {
                        "intent": "Error",
                        "summary": "Failed to process email after multiple attempts.",
                        "reply": "Please check your connection or API status."
                    }
                time.sleep(2**i) # 1s, 2s, 4s, 8s, 16s

    def display_dashboard(self):
        """Displays the terminal-based UI."""
        os.system('cls' if os.name == 'nt' else 'clear')
        print("="*60)
        print("        📧 AI-INBOX-INTELLISENSE: DASHBOARD")
        print("        Developer: Hammad Virk")
        print("="*60)
        print("\n[1] Process New Email")
        print("[2] Exit")
        
        choice = input("\nSelect an option: ")
        return choice

def main():
    app = AIInboxIntelliSense()
    
    while True:
        choice = app.display_dashboard()
        
        if choice == '1':
            print("\n" + "-"*40)
            print("Paste the Email Body below (Press Ctrl+D or Ctrl+Z on Windows + Enter to finish):")
            print("-"*40)
            
            lines = []
            try:
                while True:
                    line = input()
                    lines.append(line)
            except EOFError:
                email_text = "\n".join(lines)

            if not email_text.strip():
                print("\n[!] Email body cannot be empty.")
                time.sleep(2)
                continue

            print("\n[⚡] AI is analyzing your inbox... please wait.")
            result = app.process_email(email_text)

            print("\n" + "="*60)
            print(f"INTENT:   {result.get('intent', 'N/A').upper()}")
            print(f"SUMMARY:  {result.get('summary', 'N/A')}")
            print("-" * 60)
            print(f"SMART REPLY:\n\n{result.get('reply', 'N/A')}")
            print("="*60)
            
            input("\nPress Enter to return to dashboard...")
        
        elif choice == '2':
            print("\nExiting... Stay productive!")
            break

if __name__ == "__main__":
    main()

```
