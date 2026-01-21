# Resume Analyzer using LangChain & Gemini

A backend-only resume analysis system built using **LangChain** and **Google Gemini**.  
The application ingests PDF resumes and generates structured, role-specific feedback including skills, strengths, weaknesses, and improvement suggestions.

This project focuses on **clean LLM backend architecture**, **schema-validated outputs**, and **production-style Python practices**.

---

## Features

- PDF resume ingestion
- Text cleaning and intelligent chunking
- Resume analysis using Google Gemini
- Structured output validated using Pydantic
- Role-aware analysis (e.g., Software Engineer)
- Modular LangChain pipeline
- Secure API key handling via environment variables

---

## Tech Stack

- Python 3.12
- LangChain
- Google Gemini (`gemini-2.5-flash`)
- Pydantic
- PyPDF
- langchain-community
- langchain-text-splitters

---

## Project Structure

Resume_Analyzer/
├── src/
│ ├── main.py # Orchestrates the pipeline
│ ├── settings.py # Gemini model configuration
│ ├── resume_loader.py # PDF resume loader
│ ├── text_utils.py # Cleaning & chunking logic
│ ├── resume_prompt.py # Prompt template
│ ├── analysis_chain.py # LangChain pipeline
│ └── output_schema.py # Structured output schema
│
├── resumes/
│ └── resume1.pdf # Sample resume
│
├── .env # API key (ignored by git)
├── .env.example # Example env file
├── requirements.txt
└── README.md

