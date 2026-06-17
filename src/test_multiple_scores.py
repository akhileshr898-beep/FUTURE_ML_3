import os

from preprocess import *
from scorer import *


with open(
    "data/job_description.txt",
    "r",
    encoding="utf-8"
) as file:

    job = file.read()


job = clean_text(job)


folder = (
    "data/resumes"
)


for file in os.listdir(
    folder
):

    path = os.path.join(
        folder,
        file
    )

    resume = extract_text(
        path
    )

    resume = clean_text(
        resume
    )

    score = calculate_score(
        resume,
        job
    )

    print(
        file,
        "→",
        score,
        "%"
    )