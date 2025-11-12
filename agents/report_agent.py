"""
ReportAgent (LLM-powered via LangChain + Groq)
-----------------------------------------------
Generates a natural-language loan application report
using Groq LLM. Produces a summary based on all agent outputs:
- Applicant data
- Risk assessment
- Compliance check
- Loan decision
"""

from typing import Dict, Any
from datetime import datetime
from utils.llm import run_llm
from supervisor.supervisor_state import SupervisorState

def report_agent(state: SupervisorState) -> Dict[str, Any]:
    """
    Input:
        state['applicant_data']
        state['risk_data']
        state['compliance_data']
        state['decision_data']
    Output:
        state['report_data'] with human-readable summary
        
    """
    
    variables = {"applicant" : state.get("applicant_data", {}),
        "risk" : state.get("risk_data", {}),
        "compliance" : state.get("compliance_data", {}),
        "decision" : state.get("decision_data", {})}
        
        
    # variables = f' applicant : {state.get("applicant_data", {})} , risk : {state.get("risk_data", {})} , compliance : {state.get("compliance_data", {})} , decission : {state.get("decision_data", {})}'


    # Build prompt for the LLM
    # prompt = f"""
    # You are a banking assistant. Generate a clear, concise, professional report
    # for a loan application.

    # Applicant data: {variables}

    # Provide a summary including:
    # - Applicant details
    # - Risk summary
    # - Compliance summary
    # - Final decision and reasoning
    # - Recommendations if applicable
    # """
    prompt_template = """
    You are a banking assistant. Generate a clear, concise, professional report
    for a loan application.

    Applicant data: {applicant}
    Risk summary: {risk}
    Compliance summary: {compliance}
    Decision: {decision}

    Provide a summary including recommendations if applicable.
    """

    # Call Groq LLM
    summary_report = run_llm(prompt_template, variables)

    # Build final report
    report_data = {
        "timestamp": datetime.now().isoformat(),
        "summary_report": summary_report
    }

    # Optionally: save report to JSON file
    applicant_name = variables["applicant"].get("name", "unknown").replace(" ", "_")
    filename = f"report_{applicant_name}.json"
    try:
        import json
        with open(filename, "w") as f:
            json.dump(report_data, f, indent=4)
    except Exception as e:
        print(f"Warning: Could not save report to file: {e}")

    # Update state
    return {"report_data": report_data}
