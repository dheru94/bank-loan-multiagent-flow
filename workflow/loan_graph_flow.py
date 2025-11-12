from langgraph.graph import StateGraph, END
from supervisor.supervisor_state import SupervisorState
from agents.document_agent import document_agent
from agents.risk_agent import risk_agent
from agents.compliance_agent import compliance_agent
from agents.decision_agent import decision_agent
from agents.report_agent import report_agent

def build_graph():
    workflow = StateGraph(SupervisorState)

    # Add nodes (agents)
    workflow.add_node("document_agent", document_agent)
    workflow.add_node("risk_agent", risk_agent)
    workflow.add_node("compliance_agent", compliance_agent)
    workflow.add_node("decision_agent", decision_agent)
    workflow.add_node("report_agent", report_agent)

    # Define edges (execution flow)
    workflow.set_entry_point("document_agent")
    workflow.add_edge("document_agent", "risk_agent")
    workflow.add_edge("risk_agent", "compliance_agent")
    workflow.add_edge("compliance_agent", "decision_agent")
    workflow.add_edge("decision_agent", "report_agent")
    workflow.add_edge("report_agent", END)

    return workflow.compile()
