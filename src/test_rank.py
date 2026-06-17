from ranker import *


results = rank_candidates()


print("\nCandidate Ranking\n")


for i, r in enumerate(
    results,
    start=1
):

    print("\n")

    print(
        f"Rank {i}"
    )

    print(
        f"{r['candidate']}"
    )

    print(
        f"Score: {r['score']}%"
    )

    print(
        f"Matched Skills: {r['skills']}"
    )

    print(
        f"Missing Skills: {r['missing']}"
    )

    print(
        "Reason:"
    )

    if len(
        r["missing"]
    ) == 0:

        print(
            "Strong alignment with role."
        )

    else:

        print(
            "Missing required skills."
        )