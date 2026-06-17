from preprocess import *

path="data/resumes/resume1.pdf"

text=extract_text(path)

clean=clean_text(text)

print(clean[:1000])