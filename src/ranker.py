import os

from preprocess import *
from extract_skills import *
from feature_engineering import *
from scorer import *


def rank_candidates():

    with open(
        "data/job_description.txt",
        "r",
        encoding="utf-8"
    ) as file:

        job = file.read()

    job = clean_text(job)

    required = (
        extract_skills(
            job
        )
    )

    resumes = []

    names = []

    skills = []

    folder = (
        "data/resumes"
    )

    for file in os.listdir(
        folder
    ):

        if file.endswith(
            ".pdf"
        ):

            text = (
                extract_text(
                    os.path.join(
                        folder,
                        file
                    )
                )
            )

            text = clean_text(
                text
            )

            resumes.append(
                text
            )

            names.append(
                file
            )

            skills.append(
                extract_skills(
                    text
                )
            )

    vectors = (
        vectorize(
            resumes,
            job
        )
    )

    scores = (
        score_resume(
            vectors
        )
    )

    results = []

    for i in range(
        len(
            names
        )
    ):

        missing = list(

            set(
                required
            )

            -

            set(
                skills[i]
            )

        )

        results.append({

            "candidate":
            names[i],

            "score":
            scores[i],

            "skills":
            skills[i],

            "missing":
            missing

        })

    results.sort(

        key=lambda x:
        x["score"],

        reverse=True

    )

    return results