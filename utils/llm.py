import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

# Load environment variables
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")


# --- LLM Initialization ---
def get_llm(model: str = "llama-3.3-70b-versatile", temperature: float = 0.2):
    """
    Returns a configured Groq LLM instance using LangChain integration.
    Automatically picks up GROQ_API_KEY from environment.
    """
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("GROQ_API_KEY not found")
    
    
    return llm


def run_llm(prompt_template: str, variables: dict, model: str = "llama-3.3-70b-versatile"):

    llm = ChatGroq(model=model, temperature=0.2, api_key=api_key)
        
    # Detect if prompt_template is already a ChatPromptTemplate
    if isinstance(prompt_template, ChatPromptTemplate):
        prompt = prompt_template
    else:
        prompt = ChatPromptTemplate.from_template(prompt_template)
        
    # # Show the final prompt before sending to llm
    # show_prompt = prompt.format(**variables)
    # print("\n================ PROMPT SENT TO LLM ================")
    # print(show_prompt)
    # print("====================================================\n")

    chain = prompt | llm

    response = chain.invoke(variables)
    return response.content.strip()
