# 🏦 Banking Loan System — Multi-Agent AI Workflow (LangGraph + Pydantic)

An **AI-powered Loan Processing System** that uses a **multi-agent architecture** built with [LangGraph](https://github.com/langchain-ai/langgraph).  
It automates document parsing, applicant evaluation, risk analysis, compliance checks, and report generation for banking loan applications.

---

## 🚀 Features

- 🧠 **LangGraph-based Multi-Agent Workflow**
  - Each stage (Document, Risk, Compliance, Report) is handled by a specialized agent.
- 📄 **Document Parsing Agent**
  - Extracts applicant details such as name, income, loan amount, and CIBIL score from PDF applications.
- 💡 **Risk Assessment Agent**
  - Calculates debt-to-income ratio, evaluates credit score, and classifies applicant risk.
- ✅ **Compliance Check Agent**
  - Ensures KYC completion, document validity, and mandatory field availability.
- 📝 **Report Generation Agent**
  - Generates a human-readable final decision report using an LLM (e.g., GPT / Groq / Claude).
- 🧩 **Pydantic-Based Data Validation**
  - Ensures structured, type-safe data flow across agents.
- 💾 **Shared Memory State**
  - All agents share a unified state (applicant data, risk data, etc.) maintained in memory via LangGraph’s state model.

---

## 🧠 Architecture

```
PDF Input (Loan Application)
        │
        ▼
 ┌──────────────────────┐
 │   Document Agent     │ → Extracts ApplicantData (Pydantic)
 └──────────────────────┘
        │
        ▼
 ┌──────────────────────┐
 │     Risk Agent       │ → Evaluates DTI, risk category
 └──────────────────────┘
        │
        ▼
 ┌──────────────────────┐
 │  Compliance Agent    │ → Checks KYC & regulatory compliance
 └──────────────────────┘
        │
        ▼
 ┌──────────────────────┐
 │   Report Agent       │ → Summarizes results into professional report
 └──────────────────────┘
```

---

## ⚙️ Tech Stack

| Component | Technology |
|------------|-------------|
| Workflow Engine | LangGraph |
| LLM Interface | LangChain |
| Model Validation | Pydantic v2 |
| PDF Parsing | pdfplumber |
| Language Model | GPT / Claude / Groq |
| Visualization | Rich / PrettyTable |

---

## 🧩 State Schema

### `ApplicantData`
```python
class ApplicantData(BaseModel):
    name: str
    age: int
    income: int
    loan_amount: int
    existing_debt: int
    cibil_score: int
    employment_status: str
    loan_type: str
```

### `SupervisorState`
```python
class SupervisorState(MessagesState):
    next_agent: str = ""
    input_file: Optional[str] = None
    applicant_data: Optional[ApplicantData] = None
    risk_data: Optional[Dict[str, Any]] = None
    compliance_data: Optional[Dict[str, Any]] = None
    decision_data: Optional[Dict[str, Any]] = None
    report_data: Optional[Dict[str, Any]] = None
```

---

## 🧰 Installation

```bash
git clone https://github.com/<your-username>/banking_loan_system.git
cd banking_loan_system
python -m venv myenv
myenv\Scripts\activate  # or source myenv/bin/activate on mac/linux
pip install -r requirements.txt
```

---

## ▶️ Usage

### 1. Add your loan application file
Place your input file (e.g., `LOAN_APPLICATION.pdf`) in the project directory.

### 2. Run the workflow
```bash
python app.py
```

### 3. Example Output
```
=== Final Report ===
**Loan Application Report**

Applicant: Dheru  
Loan Type: Home Loan  
CIBIL Score: 400  
Risk Category: High  
Compliance: ❌ Missing KYC and documents  
Decision: Rejected

Recommendations:
- Complete KYC
- Submit missing documents
- Reduce debt and improve credit score
```

---

## 🧮 Safe JSON Parsing

```python
def safe_json_parse(response):
    match = re.search(r"\{.*\}", response, re.DOTALL)
    if not match:
        return {"error": "No JSON found", "raw": response}
    try:
        return json.loads(match.group())
    except json.JSONDecodeError:
        return {"error": "Invalid JSON", "raw": match.group()}
```

---

## 🧠 Future Enhancements

- 🔍 OCR-based extraction for scanned PDFs
- 🌐 API endpoint for real-time loan evaluation
- 📊 Streamlit dashboard for visualization
- 🧾 Auto-email loan summary to applicants
- 🤖 Integrate document verification using AI Vision models (e.g., SAM / PaddleOCR)

---

## 🧑‍💻 Author

**Dheeraj**  
📧 [your-dheerajkumar.sm.cse@gmail.com]  
[GitHub](https://github.com/dheru94)

---

## 🪪 License

This project is licensed under the **MIT License**.

> ⚡ *“Automating intelligent banking decisions through modular AI agents.”*
