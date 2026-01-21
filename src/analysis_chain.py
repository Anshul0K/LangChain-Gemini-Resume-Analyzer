from langchain_core.output_parsers import PydanticOutputParser

from settings import model
from resume_prompt import resume_analysis_prompt
from output_schema import ResumeAnalysis


def get_analysis_chain():
    """Create a chain for analyzing resumes."""

    parser = PydanticOutputParser(pydantic_object=ResumeAnalysis)

    prompt = resume_analysis_prompt.partial(
        format_instructions=parser.get_format_instructions()
    )

    chain = prompt | model | parser
    return chain
