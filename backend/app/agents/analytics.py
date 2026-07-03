def calculate_analytics(threats: list, fix_results: list) -> dict:
    """
    Analytics Agent
    Aggregates data for the frontend dashboard.
    """
    total_threats = len(threats)
    total_fixes = len(fix_results)
    successful_fixes = sum(1 for fix in fix_results if fix.get("validation_passed"))
    
    avg_risk_score = sum(t.get("risk_score", 0) for t in threats) / max(1, total_threats)
    
    return {
        "summary": {
            "total_vulnerabilities": total_threats,
            "high_risk_count": sum(1 for t in threats if t.get("risk_level") in ["HIGH", "CRITICAL"]),
            "fix_success_rate": round((successful_fixes / max(1, total_fixes)) * 100, 1),
            "average_risk_score": round(avg_risk_score, 2)
        },
        "trends": [
            # Placeholder for historical data
            {"date": "2023-10-01", "vuln_count": 5},
            {"date": "2023-10-02", "vuln_count": 8},
            {"date": "2023-10-03", "vuln_count": 3}
        ]
    }
