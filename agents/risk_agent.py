"""
RiskAgent
---------
Evaluates the financial risk of a loan applicant.
Takes applicant_data and outputs risk_data.
"""

from typing import Dict, Any
from supervisor.supervisor_state import SupervisorState

def risk_agent(state: SupervisorState) -> Dict[str, Any]:
    """
    Calculates a risk score and category based on applicant data.

    Expected input:
        state['applicant_data'] = {
            'name': str,
            'income': float,
            'loan_amount': float,
            'existing_debt': float
        }

    Output:
        state['risk_data'] = {
            'risk_score': float,
            'risk_category': str
        }
    """
    def to_int(value):
        try:
            return int(value)
        except (ValueError, TypeError):
            return 0
        
    applicant = state.get("applicant_data")
    if not applicant:
        raise ValueError("Applicant data missing in state.")
    
    for key, val in applicant.items():
        print(f"  - {key}: {val} (type: {type(val).__name__})")

    income = applicant.get("income", 0)
    loan_amount = applicant.get("loan_amount", 0)
    existing_debt = applicant.get("existing_debt", 0)

    # --------------------------
    # Simple Risk Scoring Logic
    # --------------------------
    # Debt-to-Income ratio (DTI)
    dti = (existing_debt + loan_amount) / income if income > 0 else 1

    # Risk Score: 0 (low) to 100 (high)
    risk_score = min(max(dti * 100, 0), 100)

    # Risk Category
    if risk_score < 30:
        risk_category = "Low"
    elif risk_score < 60:
        risk_category = "Medium"
    else:
        risk_category = "High"

    risk_data = {
        "risk_score": round(risk_score, 2),
        "risk_category": risk_category,
        "dti": round(dti, 2)
    }

    return {"risk_data": risk_data}
