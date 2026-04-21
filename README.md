# JanSahayak AI — Government Form Intelligence Assistant

JanSahayak AI is a Generative AI-inspired document intelligence assistant that helps users understand complex government forms and scheme documents.

The system allows users to upload a government form PDF, extracts text, generates simplified explanations such as eligibility criteria, required documents, rejection reasons, and provides an eligibility checker.

For demonstration, the PRAGATI Scholarship document was used as sample input.

---

## Features

- Upload government form PDF  
- Extract text from document  
- Generate form explanation  
- Show eligibility conditions  
- Show required documents  
- Identify rejection risks  
- Eligibility checker  
- Hindi/Punjabi translation support (prototype)

---

## Tech Stack

- Python  
- Streamlit  
- pdfplumber  
- VS Code

---

## Project Structure

```bash
jansahayak-ai/
│
├── app.py
│
└── modules/
    ├── __init__.py
    ├── ocr.py
    ├── explainer.py
    └── translator.py
```

---

## Installation

Clone repository:

```bash
git clone https://github.com/your-username/jansahayak-ai.git
cd jansahayak-ai
```

Install dependencies:

```bash
pip install streamlit
pip install pdfplumber
```

Run project:

```bash
python3 -m streamlit run app.py
```

---

## Usage

1. Launch application  
2. Upload government form PDF  
3. Click **Explain Form**  
4. View:
   - Eligibility criteria  
   - Required documents  
   - Rejection reasons

5. Use Eligibility Checker.

---

## Sample Eligibility Logic

```python
if income < 800000 and girls <=2:
   Eligible
else:
   Not Eligible
```

---

## Challenges Solved

- Python package import errors  
- Streamlit interpreter mismatch  
- API quota limitations  
- Structured explanation logic implementation

---

## Future Improvements

- Multilingual voice support  
- RAG-based question answering  
- Mobile app deployment  
- Integration with government portals

---

## Demonstration Dataset

- PRAGATI Scholarship PDF

---

## Author

Aayush Kumar  
MCA (AI & ML)
