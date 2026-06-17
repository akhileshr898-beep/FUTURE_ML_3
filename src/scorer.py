from sklearn.metrics.pairwise import cosine_similarity


def score_resume(
        vectors
):

    job = vectors[-1]

    results = []

    for i in range(
        vectors.shape[0]-1
    ):

        score = (
            cosine_similarity(
                vectors[i],
                job
            )[0][0]
        )

        results.append(
            round(
                score*100,
                2
            )
        )

    return results