"""
ComplianceAgent
---------------
Checks applicant compliance for a banking loan.
Validates KYC, age, and required documents.
"""

from typing import Dict, Any
from datetime import datetime
from supervisor.supervisor_state import SupervisorState

def compliance_agent(state: SupervisorState) -> Dict[str, Any]:
    """
    Input: state['applicant_data']
    Output: state['compliance_data']
    """

    applicant = state.get("applicant_data")
    print(applicant)
    if not applicant:
        raise ValueError("Applicant data missing in state.")

    compliance_result = {
        "kyc_complete": True,
        "age_valid": True,
        "documents_valid": True,
        "issues": []
    }

    # -----------------------
    # KYC Check: Required fields
    # -----------------------
    required_fields = ["name", "dob", "id_number", "address", "income", "loan_amount"]
    for field in required_fields:
        if field not in applicant or not applicant[field]:
            compliance_result["kyc_complete"] = False
            compliance_result["issues"].append(f"Missing field: {field}")

    # -----------------------
    # Age Check (18-65)
    # -----------------------
    if "dob" in applicant and applicant["dob"]:
        try:
            dob = datetime.strptime(applicant["dob"], "%Y-%m-%d")
            age = (datetime.today() - dob).days // 365
            if age < 18 or age > 65:
                compliance_result["age_valid"] = False
                compliance_result["issues"].append(f"Age {age} not in valid range 18-65")
        except Exception as e:
            compliance_result["age_valid"] = False
            compliance_result["issues"].append(f"Invalid DOB format: {applicant['dob']}")

    # -----------------------
    # Documents Validity Placeholder
    # -----------------------
    if "documents" in applicant:
        if not isinstance(applicant["documents"], list) or len(applicant["documents"]) == 0:
            compliance_result["documents_valid"] = False
            compliance_result["issues"].append("No documents provided")
    else:
        compliance_result["documents_valid"] = False
        compliance_result["issues"].append("Documents field missing")

    return {"compliance_data": compliance_result}


# -----------------------
# Example Test
# -----------------------
if __name__ == "__main__":
    test_state = {
        "applicant_data": {
            "name": "John Doe",
            "dob": "1990-05-15",
            "id_number": "ID12345",
            "address": "123 Main Street",
            "income": 50000,
            "loan_amount": 20000,
            "documents": ["ID Proof", "Address Proof"]
        }
    }

    result = compliance_agent(test_state)
    print("Compliance Agent Output:")
    print(result)
