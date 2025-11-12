from workflow.loan_graph_flow import build_graph
from rich.console import Console
from rich.markdown import Markdown

if __name__ == "__main__":
    graph = build_graph()
    final_state = graph.invoke({"input_file": "LOAN_APPLICATION.pdf"})
    print("\n=== Final Report ===")
    print(final_state.get("report_data"))


    console = Console()

    # Get the report string
    report_text = final_state["report_data"]["summary_report"]

    console.rule("[bold yellow]Final Loan Report[/bold yellow]")

    # Pretty print the markdown-formatted report
    console.print(Markdown(report_text))

