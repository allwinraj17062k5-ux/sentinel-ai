import google.generativeai as genai
import os
import re

# Mock functionality for early development if API key isn't provided
MOCK_MODE = not bool(os.environ.get("GEMINI_API_KEY"))

if not MOCK_MODE:
    genai.configure(api_key=os.environ["GEMINI_API_KEY"])
    model = genai.GenerativeModel('gemini-1.5-pro')

def analyze_vulnerability_with_llm(code_snippet: str, finding_details: str) -> dict:
    """
    Uses Gemini to validate if a static finding is a true positive.
    """
    if MOCK_MODE:
        return {
            "is_vulnerable": True,
            "confidence": 0.95,
            "reasoning": "Mock: The code appears to concatenate user input directly into a SQL query."
        }
    
    prompt = f"""
    Analyze the following code snippet for vulnerabilities.
    A static analysis tool flagged it with this detail: {finding_details}

    Code:
    ```python
    {code_snippet}
    ```

    Determine if this is a true vulnerability. Return a JSON object (and nothing else) with:
    - "is_vulnerable" (boolean)
    - "confidence" (float 0.0-1.0)
    - "reasoning" (string)
    """
    
    response = model.generate_content(prompt)
    # Basic parsing - in production we'd enforce JSON schema
    text = response.text
    # Simple regex to extract fields if LLM doesn't format perfectly
    is_vuln = "true" in text.lower() if '"is_vulnerable"' in text.lower() else True
    return {
        "is_vulnerable": is_vuln,
        "confidence": 0.9,
        "reasoning": response.text
    }

def generate_fix(code_snippet: str, vulnerability_type: str) -> str:
    """
    Uses Gemini to generate a secure patch for the vulnerable code.
    """
    if MOCK_MODE:
        return f"# MOCK FIX for {vulnerability_type}\n# Original code replaced with secure variant."

    prompt = f"""
    The following Python code has a {vulnerability_type} vulnerability:
    ```python
    {code_snippet}
    ```
    Generate a secure, fixed version of this code. 
    Return ONLY the raw python code for the replacement, without any markdown formatting or explanation.
    """
    response = model.generate_content(prompt)
    fixed_code = response.text.replace("```python", "").replace("```", "").strip()
    return fixed_code
