from langgraph.graph import MessagesState
from typing import Optional, Dict, Any



class SupervisorState(MessagesState):
    """State schema for the Banking Multi-Agent Supervisor"""

    next_agent: str = ""                  # Name of next agent to run
    input_file: Optional[str] = None      # Path to uploaded PDF
    applicant_data: Optional[Dict[str, Any]] = None  # Extracted fields
    risk_data: Optional[Dict[str, Any]] = None        # Risk evaluation results
    compliance_data: Optional[Dict[str, Any]] = None  # Compliance checks
    decision_data: Optional[Dict[str, Any]] = None    # Final approval/rejection
    report_data: Optional[Dict[str, Any]] = None      # Final report summary
    
    
    
    
    
    
    
    
    
