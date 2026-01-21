from pydantic import BaseModel, Field
from typing import List


class ResumeAnalysis(BaseModel):
    key_skills: List[str] = Field(
        description="List of key technical and professional skills mentioned in the resume"
    )

    experience_summary: str = Field(
        description="Concise summary of the candidate's professional experience"
    )

    strengths: List[str] = Field(
        description="Strong aspects of the resume relevant to the target role"
    )

    weaknesses: List[str] = Field(
        description="Identified gaps, missing skills, or weak areas in the resume"
    )

    improvement_suggestions: List[str] = Field(
        description="Actionable suggestions to improve the resume for the target role"
    )
