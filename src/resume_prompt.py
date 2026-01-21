from langchain_core.prompts import PromptTemplate

resume_analysis_prompt = PromptTemplate(
    template="""
You are an expert resume analyzer.

The candidate is applying for the role of: {job_role}

Analyze the resume content below and provide a structured evaluation covering:
1. Key skills and technologies
2. Summary of professional experience
3. Strengths relevant to the role
4. Weaknesses or gaps
5. Specific suggestions for improvement

Resume Content:
{resume_content}

Return the response strictly in the following format:
{format_instructions}
""",
    input_variables=["resume_content", "job_role", "format_instructions"]
)
