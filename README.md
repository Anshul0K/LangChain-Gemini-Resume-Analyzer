# Resume Analyzer using LangChain & Gemini

A backend-only resume analysis system built using LangChain and Google Gemini.  
It analyzes PDF resumes and produces structured, role-specific feedback.

---

## Features

- PDF resume ingestion
- Text cleaning and chunking
- Resume analysis using Google Gemini
- Structured output using Pydantic
- Secure API key handling

---

## Tech Stack

- Python 3.12
- LangChain
- Google Gemini
- Pydantic
- PyPDF

---

## Project Structure

```yaml
Resume_Analyzer/
├── src/
│   ├── main.py
│   ├── settings.py
│   ├── resume_loader.py
│   ├── text_utils.py
│   ├── resume_prompt.py
│   ├── analysis_chain.py
│   └── output_schema.py
│
├── resumes/
│   └── resume1.pdf
│
├── .env
├── .env.example
├── requirements.txt
└── README.md
```

---

## Setup Instructions

### Clone the repository
```bash
git clone https://github.com/your-username/resume-analyzer-langchain.git
cd resume-analyzer-langchain
```

### Create virtual environment
```bash
python -m venv temp
source temp/bin/activate
```

### Install dependencies
```bash
pip install -r requirements.txt
```

### Add API key
Create a `.env` file:
```
GOOGLE_API_KEY=your_api_key_here
```

---

## Run the project

```bash
temp/bin/python src/main.py
```

---

## Output

The program prints a structured resume analysis including:
- key skills
- experience summary
- strengths
- weaknesses
- improvement suggestions

---

## License

MIT License
