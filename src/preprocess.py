import PyPDF2
import re


def extract_text(path):

    text = ""

    with open(path,"rb") as file:

        pdf = PyPDF2.PdfReader(file)

        for page in pdf.pages:

            content = page.extract_text()

            if content:

                text += content

    return text


def clean_text(text):

    text = text.lower()

    text = re.sub(
        r'\n',
        ' ',
        text
    )

    text = re.sub(
        r'[^a-zA-Z ]',
        ' ',
        text
    )

    text = " ".join(
        text.split()
    )

    return text