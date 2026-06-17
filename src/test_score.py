from preprocess import *
from scorer import *


resume_path = (
    "data/resumes/resume1.pdf"
)

job_path = (
    "data/job_description.txt"
)


resume = extract_text(
    resume_path
)

resume = clean_text(
    resume
)


with open(
    job_path,
    "r",
    encoding="utf-8"
) as file:

    job = file.read()


job = clean_text(job)


score = calculate_score(
    resume,
    job
)


print(
    "\nMatch Score:",
    score,
    "%"
)