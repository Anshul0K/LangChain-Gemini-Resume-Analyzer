from resume_loader import load_resume
from text_utils import clean_split
from analysis_chain import get_analysis_chain


def main():
    # Load the resume
    resume_path = "resumes/resume1.pdf"
    job_role = "Software Engineer"

    documents = load_resume(resume_path)

    # Clean and split the documents into chunks
    text_chunks = clean_split(documents)

    # Combine chunks into a single text
    resume_text = "\n".join(chunk.page_content for chunk in text_chunks)

    # Get the analysis chain
    chain = get_analysis_chain()

    # Run the analysis
    analysis = chain.invoke({
        "resume_content": resume_text,
        "job_role": job_role
    })

    # Print the analysis
    print("\n===== RESUME ANALYSIS =====\n")
    print(analysis)


if __name__ == "__main__":
    main()
