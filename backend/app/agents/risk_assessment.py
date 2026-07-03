def calculate_risk_score(threats: list, context_factors: dict = None) -> list:
    """
    Risk Assessment Agent
    Assigns a context-aware severity score (similar to CVSS) to each threat.
    """
    if context_factors is None:
        context_factors = {"is_public_facing": True, "has_sensitive_data": True}
        
    for threat in threats:
        base_score = 5.0
        severity_map = {"HIGH": 8.0, "MEDIUM": 5.0, "LOW": 3.0}
        
        # Base score from Bandit severity
        base_score = severity_map.get(threat.get("severity", "MEDIUM").upper(), 5.0)
        
        # Contextual modifiers
        if context_factors.get("is_public_facing"):
            base_score += 1.0
        if context_factors.get("has_sensitive_data") and threat.get("type", "").lower() in ["sql injection", "hardcoded password"]:
            base_score += 2.0
            
        # LLM Confidence modifier
        confidence = threat.get("confidence", 0.5)
        adjusted_score = base_score * (0.5 + (confidence * 0.5))
        
        # Cap at 10.0
        threat["risk_score"] = min(10.0, round(adjusted_score, 1))
        
        if threat["risk_score"] >= 9.0:
            threat["risk_level"] = "CRITICAL"
        elif threat["risk_score"] >= 7.0:
            threat["risk_level"] = "HIGH"
        elif threat["risk_score"] >= 4.0:
            threat["risk_level"] = "MEDIUM"
        else:
            threat["risk_level"] = "LOW"
            
    return threats
