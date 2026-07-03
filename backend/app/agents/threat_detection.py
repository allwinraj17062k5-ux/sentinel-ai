import subprocess
import json
import tempfile
import os
from .llm import analyze_vulnerability_with_llm

def scan_code_with_bandit(code: str) -> list:
    """
    Runs Bandit static analysis on the provided code string.
    Returns a list of finding dictionaries.
    """
    # Write code to a temporary file
    with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as temp_file:
        temp_file.write(code)
        temp_file_path = temp_file.name

    try:
        # Run Bandit and output JSON
        result = subprocess.run(
            ['bandit', '-f', 'json', '-q', temp_file_path],
            capture_output=True,
            text=True
        )
        
        # Bandit exits with 1 if vulnerabilities are found
        if result.stdout:
            try:
                report = json.loads(result.stdout)
                return report.get('results', [])
            except json.JSONDecodeError:
                pass
        return []
    finally:
        os.remove(temp_file_path)

def analyze_threats(code: str) -> list:
    """
    Hybrid Fusion Engine: Combines SAST (Bandit) with LLM validation.
    """
    sast_results = scan_code_with_bandit(code)
    validated_threats = []
    
    for finding in sast_results:
        # Extract snippet for the LLM
        line_num = finding.get('line_number')
        snippet = code.split('\n')[max(0, line_num - 3) : min(len(code.split('\n')), line_num + 3)]
        snippet_str = '\n'.join(snippet)
        
        # Validate with LLM
        details = f"Issue: {finding.get('issue_text')}, Severity: {finding.get('issue_severity')}"
        llm_analysis = analyze_vulnerability_with_llm(snippet_str, details)
        
        if llm_analysis.get('is_vulnerable', False):
            validated_threats.append({
                "id": finding.get('test_id'),
                "type": finding.get('issue_text'),
                "severity": finding.get('issue_severity'),
                "line_number": line_num,
                "confidence": llm_analysis.get('confidence', 0.8),
                "reasoning": llm_analysis.get('reasoning'),
                "snippet": snippet_str
            })
            
    return validated_threats
