from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn

from agents.threat_detection import analyze_threats
from agents.auto_fix import auto_fix_vulnerabilities
from agents.risk_assessment import calculate_risk_score
from agents.compliance import generate_compliance_report
from agents.analytics import calculate_analytics

app = FastAPI(title="SentinelAI", description="Hybrid Multi-Agent System for Vulnerability Detection")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ScanRequest(BaseModel):
    code: str
    context: dict = None

class ScanResponse(BaseModel):
    threats: list
    fixes: list
    compliance_report: dict
    analytics: dict

@app.get("/")
def read_root():
    return {"status": "SentinelAI Backend is running."}

@app.post("/scan", response_model=ScanResponse)
def scan_code(request: ScanRequest):
    code = request.code
    
    # 1. Threat Detection Agent (Hybrid Fusion Engine)
    threats = analyze_threats(code)
    
    if not threats:
        return ScanResponse(
            threats=[], fixes=[], compliance_report={"total_vulnerabilities": 0}, analytics={}
        )

    # 2. Risk Assessment Agent
    context = request.context or {"is_public_facing": True, "has_sensitive_data": True}
    threats = calculate_risk_score(threats, context)
    
    # 3. Auto-Fix Agent (with Validation Loop)
    fixes = auto_fix_vulnerabilities(code, threats)
    
    # 4. Compliance Agent
    compliance_report = generate_compliance_report(threats)
    
    # 5. Analytics Agent
    analytics = calculate_analytics(threats, fixes)
    
    return ScanResponse(
        threats=threats,
        fixes=fixes,
        compliance_report=compliance_report,
        analytics=analytics
    )

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
