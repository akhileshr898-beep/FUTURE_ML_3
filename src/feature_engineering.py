from sklearn.feature_extraction.text import TfidfVectorizer


def vectorize(
        resumes,
        job
):

    tfidf = (
        TfidfVectorizer(
            stop_words="english"
        )
    )

    matrix = (
        tfidf.fit_transform(
            resumes + [job]
        )
    )

    return matrix