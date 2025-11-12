"""
Document Agent
----------------
Extracts applicant information from uploaded loan documents (PDFs).
This agent can use either OCR + regex or an LLM for semi-structured data parsing.
"""

import os
import json
from utils.pdf_extraction import extract_text_from_pdf
from utils.llm import run_llm
import json
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from utils.json_parsor import safe_json_parse
from supervisor.supervisor_state import SupervisorState



def document_agent(state: SupervisorState) -> dict:
    """
    Extract applicant details from a PDF or image document.

    Args:
        state (dict): The shared state containing {"input_file": path_to_pdf}

    Returns:
        dict: Updated state with extracted applicant data
    """
    input_file = state.get("input_file")

    if not input_file or not os.path.exists(input_file):
        raise FileNotFoundError("No valid input file found for DocumentAgent.")

    # 🔍 Extract data from the document
    
    pdf_text = extract_text_from_pdf(input_file)
    print(pdf_text)

    prompt = ChatPromptTemplate.from_template("""
        You are an intelligent assistant.

Extract the following fields from the provided text:
- name
- income
- loan_amount
- loan_type
- cibil_score
- existing_debt

If a field is missing, return "Missing".

Return your output **strictly as a JSON object** like :
{{
  "name": "John Doe",
  "income": 80000,
  "loan_amount": 250000,
  "loan_type": "Home loan",
  "cibil_score": 400,
  "existing_debt": 400000
}}

Text:
{pdf_text}
""")


    response = run_llm(prompt, {"pdf_text": pdf_text})
    
    good_response = safe_json_parse(response)

    # Try to load clean JSON
    if isinstance(good_response, dict):
        # if it is python dict already
        structured_data = good_response
    else:
        try:
            structured_data = json.loads(response)
        except json.JSONDecodeError:
            structured_data = {"error": "Invalid JSON", "raw_output": response}

    state["applicant_data"] = structured_data
    
    return {"applicant_data": structured_data}
    # return state
