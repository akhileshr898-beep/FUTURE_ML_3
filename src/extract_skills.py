import spacy

nlp = spacy.load(
    "en_core_web_sm"
)


SKILLS = {

"python",
"machine learning",
"sql",
"nlp",
"excel",
"power bi",
"deep learning",
"tensorflow",
"pandas",
"numpy",
"tableau",
"scikit learn",
"data analysis",
"statistics"

}


def extract_skills(text):

    doc = nlp(text)

    found = []

    for skill in SKILLS:

        if skill in text:

            found.append(
                skill
            )

    return sorted(
        list(
            set(found)
        )
    )