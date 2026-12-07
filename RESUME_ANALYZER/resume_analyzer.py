# # from pypdf import PdfReader

# # def extract_resume_text(pdf_path):

# #     reader = PdfReader(pdf_path)

# #     resume_text = ""

# #     for page in reader.pages:

# #         resume_text += page.extract_text() or ""

# #     return resume_text


# # PART 1: Import libraries

# import os
# from pypdf import PdfReader
# from dotenv import load_dotenv
# from google import genai


# # PART 2: Load environment variables

# load_dotenv()

# api_key = os.getenv("GEMINI_API_KEY")
# model_name = os.getenv("GEMINI_MODEL")

# if not api_key or not model_name:
#     raise ValueError("API key or model name is missing.")

# client = genai.Client(api_key=api_key)


# # PART 3: Extract resume text

# def extract_resume_text(pdf_path):

#     reader = PdfReader(pdf_path)

#     resume_text = ""

#     for page in reader.pages:
#         resume_text += page.extract_text() or ""

#     return resume_text


# # PART 4: Analyze resume

# def analyze_resume(resume_text, job_description):

#     prompt = f"""
#     You are an AI Resume Analyzer.

#     Analyze the resume for the given job description.

#     RESUME:
#     {resume_text[:12000]}

#     JOB DESCRIPTION:
#     {job_description}

#     Provide the following:

#     1. Matching technical skills
#     2. Missing technical skills
#     3. Resume strengths
#     4. Areas for improvement
#     5. Suggested projects
#     6. Overall recommendations

#     Be honest and do not invent experience
#     or skills that are not present in the resume.
#     """

#     response = client.models.generate_content(
#         model=model_name,
#         contents=prompt
#     )

#     return response.text


# # PART 5: Main program

# print("Welcome to AI Resume Analyzer!")

# pdf_path = input("Enter your resume PDF path: ")

# job_description = input(
#     "Enter the job description: "
# )

# try:

#     resume_text = extract_resume_text(pdf_path)

#     if not resume_text.strip():
#         print("No readable text found in the PDF.")

#     else:

#         print("\nAnalyzing your resume...")

#         result = analyze_resume(
#             resume_text,
#             job_description
#         )

#         print("\nRESUME ANALYSIS")
#         print(result)

# except Exception as e:

#     print("Something went wrong:", e)


import os
from dotenv import load_dotenv
from google import genai
from pypdf import PdfReader

# Load environment variables
load_dotenv()

# Get Gemini API key and model
api_key = os.getenv("GEMINI_API_KEY")
model_name = os.getenv("GEMINI_MODEL")

# Create Gemini client
client = genai.Client(api_key=api_key)


# Extract text from resume PDF
def extract_resume_text(pdf_path):

    reader = PdfReader(pdf_path)

    resume_text = ""

    for page in reader.pages:
        text = page.extract_text()

        if text:
            resume_text += text + "\n"

    return resume_text


# Analyze resume using Gemini
def analyze_resume(resume_text, job_description):

    prompt = f"""
    You are an expert technical recruiter.

    Analyze this resume for a Backend Developer role.

    RESUME:
    {resume_text[:12000]}

    JOB DESCRIPTION:
    {job_description}

    Provide the following analysis:

    1. Matching Skills
    Identify the skills in the resume
    that match the job description.

    2. Missing Technical Skills
    Identify important backend skills
    that are missing from the resume.

    3. Resume Strengths
    Explain the strongest points of the resume.

    4. Areas for Improvement
    Suggest improvements to make
    the resume better for a Backend Developer role.

    5. Project Suggestions
    Suggest exactly 3 practical Backend Developer
    projects that would improve this resume.
    Explain the purpose and important features
    of each project.

    6. Missing Resume Sections
    Check whether these sections are present
    or missing:

    - Professional Summary
    - Technical Skills
    - Projects
    - Work Experience
    - Education
    - Certifications

    7. Final Suggestions
    Give clear recommendations to improve
    the resume for a Backend Developer job.

    Use simple English and clear bullet points.
    Do not invent qualifications or experience.
    """

    response = client.models.generate_content(
        model=model_name,
        contents=prompt
    )

    return response.text


# Main program
print("===== AI RESUME ANALYZER =====")

pdf_path = input("Enter your resume PDF path: ")

job_description = """
We are looking for a Backend Developer.

Required skills:
Python, FastAPI, REST APIs, SQL, databases,
JSON, Git, and problem-solving.
"""

try:

    resume_text = extract_resume_text(pdf_path)

    if not resume_text.strip():
        print("No readable text found in the PDF.")
    else:
        print("\nAnalyzing your resume...\n")

        result = analyze_resume(
            resume_text,
            job_description
        )

        print("===== RESUME ANALYSIS RESULT =====")
        print(result)

except FileNotFoundError:
    print("Error: Resume PDF file not found.")

except Exception as e:
    print("An error occurred:", e)
