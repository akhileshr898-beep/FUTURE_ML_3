import os

from preprocess import *
from extract_skills import *


folder = "data/resumes"


for file in os.listdir(folder):

    path = os.path.join(
        folder,
        file
    )

    text = extract_text(path)

    text = clean_text(text)

    skills = extract_skills(text)

    print("\n")

    print(file)

    print(skills)