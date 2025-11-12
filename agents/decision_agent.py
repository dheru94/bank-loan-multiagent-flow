"""
DecisionAgent
-------------
Decides whether a loan is approved or rejected based on:
- RiskAgent output
- ComplianceAgent output
"""

from typing import Dict, Any
from supervisor.supervisor_state import SupervisorState

def decision_agent(state: SupervisorState) -> Dict[str, Any]:
    """
    Input:
        state['risk_data'] -> contains risk_score, risk_category
        state['compliance_data'] -> contains kyc_complete, age_valid, documents_valid
    Output:
        state['decision_data'] -> {'approved': bool, 'reason': str}
    """

    risk = state.get("risk_data")
    compliance = state.get("compliance_data")

    if not risk:
        raise ValueError("Risk data missing in state.")
    if not compliance:
        raise ValueError("Compliance data missing in state.")

    decision = {
        "approved": False,
        "reason": ""
    }

    # --------------------------
    # Approval Logic
    # --------------------------
    # Check compliance first
    if not (compliance.get("kyc_complete") and compliance.get("age_valid") and compliance.get("documents_valid")):
        decision["approved"] = False
        decision["reason"] = "Failed compliance checks: " + ", ".join(compliance.get("issues", []))
        return {"decision_data": decision}

    # Check risk
    risk_category = risk.get("risk_category", "High")
    if risk_category == "Low":
        decision["approved"] = True
        decision["reason"] = "Low risk applicant"
    elif risk_category == "Medium":
        # Optionally approve medium risk if loan is small
        applicant = state.get("applicant_data", {})
        income = applicant.get("income", 0)
        loan_amount = applicant.get("loan_amount", 0)
        if loan_amount <= 0.5 * income:  # simple rule
            decision["approved"] = True
            decision["reason"] = "Medium risk, loan within safe limit"
        else:
            decision["approved"] = False
            decision["reason"] = "Medium risk, loan too high"
    else:  # High risk
        decision["approved"] = False
        decision["reason"] = "High risk applicant"

    return {"decision_data": decision}


# --------------------------
# Example Test
# --------------------------
if __name__ == "__main__":
    test_state = {
        "applicant_data": {
            "name": "John Doe",
            "income": 50000,
            "loan_amount": 20000
        },
        "risk_data": {
            "risk_score": 50.0,
            "risk_category": "Medium",
            "dti": 0.5
        },
        "compliance_data": {
            "kyc_complete": True,
            "age_valid": True,
            "documents_valid": True,
            "issues": []
        }
    }

    result = decision_agent(test_state)
    print("Decision Agent Output:")
    print(result)
