
import os
import json
import time
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel, Field, EmailStr
from typing import Optional
from pypdf import PdfReader
from docx import Document


# ============================================================
# 1. GROQ CONFIGURATION
# ============================================================

class GroqError(Exception):
    pass


load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise GroqError("My API key is not present")

client = Groq(api_key=my_api_key)

model = "openai/gpt-oss-120b"


# ============================================================
# 2. JOB DESCRIPTION
# ============================================================

job_description = """
Amazon Software Development Engineer

Basic Qualifications:

- 1+ years of professional software development experience.
- Experience with at least one programming language.
- Knowledge of data structures and algorithms.
- Experience with software development life cycle.
- Ability to write clean and maintainable code.
- Experience with debugging and troubleshooting.

Responsibilities:

- Design, develop, test and maintain software applications.
- Write clean and efficient code.
- Work with data structures and algorithms.
- Participate in code reviews.
- Troubleshoot and resolve technical issues.
- Collaborate with cross-functional teams.

Preferred Qualifications:

- Bachelor's degree in Computer Science or related field.
- Experience with scalable software systems.
- Knowledge of software engineering best practices.
"""


# ============================================================
# 3. JOB DESCRIPTION SCHEMA
# ============================================================

class JobDescription(BaseModel):

    role: str = Field(
        description="Job title or position"
    )

    required_skills: list[str] = Field(
        description="Skills that are mandatory for the job"
    )

    preferred_skills: list[str] = Field(
        description="Additional skills that are preferred but not mandatory"
    )

    minimum_experience: Optional[str] = Field(
        default=None,
        description="Minimum years of experience required"
    )

    educational_requirements: str = Field(
        description="Required educational qualifications or degree"
    )

    responsibilities: list[str] = Field(
        description="Key responsibilities associated with the job"
    )


# ============================================================
# 4. RESUME AND MATCH SCHEMAS
# ============================================================

class Experience(BaseModel):

    company: Optional[str] = Field(
        default=None,
        description="Company name"
    )

    role: str = Field(
        description="Job title or designation"
    )

    duration: str = Field(
        description="Employment duration, including start and end dates"
    )

    description: Optional[str] = Field(
        default=None,
        description="Job responsibilities and work experience details"
    )

    skills_used: list[str] = Field(
        default_factory=list,
        description="Technical and professional skills used in this role"
    )


class Resume(BaseModel):

    name: str = Field(description="Candidate's full name")

    email: EmailStr = Field(description="Candidate's email address")

    phone: str = Field(description="Candidate's contact number")

    total_year_exp: Optional[float] = Field(
        default=None,
        description="Total professional work experience"
    )

    skills: list[str] = Field(
        default_factory=list,
        description="Candidate's technical and professional skills"
    )

    experience: Optional[list[Experience]] = Field(
        default=None,
        description="Candidate's work experience"
    )

    project: list[str] = Field(default_factory=list)

    certification: Optional[list[str]] = Field(
        default=None,
        description="Professional certifications"
    )


class MatchDetails(BaseModel):

    matched_skills: list[str]

    missing_skills: list[str]

    experience_match: str

    summary: str


class MatchResult(BaseModel):

    score: float = Field(ge=0, le=100)

    details: MatchDetails


# ============================================================
# 5. GENERATE SCHEMAS
# ============================================================

jobd_schema = JobDescription.model_json_schema()

resume_schema = Resume.model_json_schema()


# ============================================================
# 6. PARSE JOB DESCRIPTION
# ============================================================

system_prompt = f"""
You are an expert job description parser.

Extract job requirements from the given job description.

Return only valid JSON matching this schema:

{json.dumps(jobd_schema, indent=2)}

Do not invent any information.
Use null for missing optional values.
"""

user_prompt = job_description

message_system = {
    "role": "system",
    "content": system_prompt
}

message_user = {
    "role": "user",
    "content": user_prompt
}

response_format = {
    "type": "json_object"
}

messages = [
    message_system,
    message_user
]

response = client.chat.completions.create(
    model=model,
    messages=messages,
    response_format=response_format
)

answer = response.choices[0].message.content

raw_json = json.loads(answer)

job_data = raw_json

jobs = JobDescription(**job_data)

print("\nJOB DESCRIPTION")
print(jobs.model_dump_json(indent=4))


# ============================================================
# 7. PARSE RESUME
# ============================================================

def parse_resume(resume_text):

    system_prompt = f"""
    You are an expert resume parser.

    Extract all information from the resume.

    Return only valid JSON matching this schema:

    {json.dumps(resume_schema, indent=2)}

    Do not invent any information.
    Use null for missing optional values.
    Use empty lists for missing list values.
    """

    messages = [
        {
            "role": "system",
            "content": system_prompt
        },
        {
            "role": "user",
            "content": resume_text
        }
    ]

    response = client.chat.completions.create(
        model=model,
        messages=messages,
        response_format={"type": "json_object"}
    )

    answer = response.choices[0].message.content

    raw_json = json.loads(answer)

    return Resume(**raw_json)


# ============================================================
# 8. FINAL SCORE
# ============================================================

def final_score(job, resume):

    match_schema = MatchResult.model_json_schema()

    system_prompt = f"""
    You are an expert technical recruiter.

    Compare the candidate resume with the job description.

    Job Description:
    {job.model_dump_json(indent=2)}

    Candidate Resume:
    {resume.model_dump_json(indent=2)}

    Evaluate:
    - Required skills
    - Missing skills
    - Relevant experience
    - Projects
    - Overall job suitability

    Return only valid JSON matching this schema:

    {json.dumps(match_schema, indent=2)}

    Give a score between 0 and 100.
    Do not invent any candidate information.
    """

    messages = [
        {
            "role": "system",
            "content": system_prompt
        },
        {
            "role": "user",
            "content": "Evaluate this candidate."
        }
    ]

    response = client.chat.completions.create(
        model=model,
        messages=messages,
        response_format={"type": "json_object"}
    )

    answer = response.choices[0].message.content

    raw_json = json.loads(answer)

    return MatchResult(**raw_json)


# ============================================================
# 9. READ PDF
# ============================================================

def read_pdf(filepath):

    reader = PdfReader(filepath)

    text = ""

    for page in reader.pages:

        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text


# ============================================================
# 10. READ DOCX
# ============================================================

def read_docx(file_path):

    document = Document(file_path)

    text = ""

    for paragraph in document.paragraphs:

        if paragraph.text.strip():
            text += paragraph.text + "\n"

    for table in document.tables:

        for row in table.rows:

            for cell in row.cells:

                if cell.text.strip():
                    text += cell.text + "\n"

    return text


# ============================================================
# 11. READ RESUME
# ============================================================

def read_resume(file_path):

    if file_path.suffix.lower() == ".pdf":

        return read_pdf(filepath=file_path)

    elif file_path.suffix.lower() == ".docx":

        return read_docx(file_path=file_path)

    else:

        return None


# ============================================================
# 12. PROCESS ALL RESUMES
# ============================================================

resume_folder = Path("resumes")

allresults = []

if not resume_folder.exists():
    raise FileNotFoundError("Resumes folder does not exist")

resume_files = [
    file_path
    for file_path in resume_folder.iterdir()
    if file_path.is_file()
    and file_path.suffix.lower() in [".pdf", ".docx"]
]

if not resume_files:
    raise FileNotFoundError(
        "No PDF or DOCX resumes found in the resumes folder"
    )

for file_path in resume_files:

    print("\nProcessing:", file_path.name)

    resume_text = read_resume(file_path)

    parsed_resume = parse_resume(resume_text)

    time.sleep(5)

    result = final_score(jobs, parsed_resume)

    time.sleep(5)

    print("Score:", result.score)

    allresults.append({
        "name": parsed_resume.name,
        "score": result.score,
        "details": result.details
    })


# ============================================================
# 13. SORT CANDIDATES
# ============================================================

allresults.sort(
    key=lambda candidate: candidate["score"],
    reverse=True
)


# ============================================================
# 14. TOP 2 CANDIDATES
# ============================================================

top_2 = allresults[:2]

print("\nTOP 2 CANDIDATES")

for candidate in top_2:

    print(
        candidate["name"],
        "-",
        candidate["score"],
        "%"
    )

    print(candidate["details"])


# ============================================================
# 15. LOWEST 2 CANDIDATES
# ============================================================

worst_2 = allresults[-2:]

print("\nLOWEST 2 CANDIDATES")

for candidate in worst_2:

    print(
        candidate["name"],
        "-",
        candidate["score"],
        "%"
    )

    print(candidate["details"])
