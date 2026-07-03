OWASP_TOP_10_MAPPING = {
    "sql_injection": "A03:2021-Injection",
    "hardcoded_password": "A07:2021-Identification and Authentication Failures",
    "xss": "A03:2021-Injection",
    "command_injection": "A03:2021-Injection",
    "weak_cryptography": "A02:2021-Cryptographic Failures",
    "default": "A00:2021-General Vulnerability"
}

def generate_compliance_report(threats: list) -> dict:
    """
    Compliance Agent
    Maps findings to OWASP Top 10 and generates a report structure.
    """
    report = {
        "total_vulnerabilities": len(threats),
        "owasp_distribution": {},
        "findings": []
    }
    
    for threat in threats:
        # Simple keyword matching for mapping
        vuln_type = threat.get("type", "").lower()
        owasp_category = OWASP_TOP_10_MAPPING.get("default")
        
        for key, category in OWASP_TOP_10_MAPPING.items():
            if key.replace("_", " ") in vuln_type:
                owasp_category = category
                break
                
        report["owasp_distribution"][owasp_category] = report["owasp_distribution"].get(owasp_category, 0) + 1
        
        report["findings"].append({
            "id": threat.get("id"),
            "risk_score": threat.get("risk_score"),
            "owasp_category": owasp_category
        })
        
    return report
