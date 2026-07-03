from .threat_detection import scan_code_with_bandit
from ..core.llm import generate_fix

def validate_fix(original_code: str, fixed_snippet: str, line_num: int) -> bool:
    """
    Validation Loop:
    Replaces the vulnerable snippet in the original code with the fixed snippet
    and re-runs the static analyzer to ensure the vulnerability is gone.
    (Simplified string replacement for demo purposes)
    """
    # Naive replacement - in a robust system we'd use AST manipulation
    lines = original_code.split('\n')
    
    # Very crude replacement logic for demo
    start_idx = max(0, line_num - 3)
    end_idx = min(len(lines), line_num + 3)
    
    new_code = '\n'.join(lines[:start_idx]) + '\n' + fixed_snippet + '\n' + '\n'.join(lines[end_idx:])
    
    # Re-scan the "fixed" full code
    new_findings = scan_code_with_bandit(new_code)
    
    # Check if a finding on roughly the same line/type still exists
    for finding in new_findings:
        if finding.get('line_number', -1) >= start_idx and finding.get('line_number', -1) <= start_idx + len(fixed_snippet.split('\n')):
             return False # Vulnerability or new issue introduced in the same block

    return True

def auto_fix_vulnerabilities(original_code: str, threats: list) -> list:
    """
    Generates fixes for a list of validated threats and validates them.
    """
    results = []
    for threat in threats:
        vulnerability_type = threat['type']
        snippet = threat['snippet']
        
        # 1. Generate Fix using LLM
        proposed_fix = generate_fix(snippet, vulnerability_type)
        
        # 2. Validate Fix Loop
        is_valid = validate_fix(original_code, proposed_fix, threat['line_number'])
        
        results.append({
            "threat_id": threat['id'],
            "original_snippet": snippet,
            "proposed_fix": proposed_fix,
            "validation_passed": is_valid
        })
        
    return results
