import streamlit as st
import os
from ranker import rank_candidates


# -----------------------
# PAGE
# -----------------------

st.set_page_config(
    page_title="Resume Screening System",
    page_icon="✨",
    layout="wide"
)

# -----------------------
# STYLE
# -----------------------

st.markdown("""
<style>

.block-container{
padding-top:3rem;
padding-left:5rem;
padding-right:5rem;
}

.main-title{

font-size:52px;

font-weight:800;

text-align:center;

color:#4F46E5;

margin-bottom:10px;

}

.subtitle{

text-align:center;

color:#666;

font-size:18px;

margin-bottom:50px;

}

.card{

background:white;

padding:30px;

border-radius:20px;

margin-bottom:25px;

box-shadow:

0 5px 25px rgba(
0,
0,
0,
0.08
);

}

.skill{

display:inline-block;

padding:8px 16px;

margin:5px;

border-radius:20px;

background:#E0F2FE;

}

.missing{

display:inline-block;

padding:8px 16px;

margin:5px;

border-radius:20px;

background:#FFE4E6;

}

</style>
""",
unsafe_allow_html=True)

# -----------------------
# HEADER
# -----------------------

st.markdown(
"""
<div class='main-title'>

✨ Resume Screening System

</div>

<div class='subtitle'>

Screen resumes and rank candidates automatically

</div>
""",
unsafe_allow_html=True
)

# -----------------------
# JOB
# -----------------------

st.subheader("🧾 Job Description")

job = st.text_area(
"Paste Job Description",
height=180
)

# Save only when screening starts

# -----------------------
# RESUME
# -----------------------

st.subheader(
"📎 Upload Candidate Resumes"
)

files = st.file_uploader(
"Upload PDF resumes",
type=["pdf"],
accept_multiple_files=True
)

# -----------------------
# SCREEN
# -----------------------

if st.button(
"🚀 Start Screening",
use_container_width=True
):

    if not job.strip():

        st.error(
            "Enter a complete job description"
        )

        st.stop()

    if not files:

        st.error(
            "Upload at least one resume"
        )

        st.stop()

    os.makedirs(
        "data/resumes",
        exist_ok=True
    )

    with open(
        "data/job_description.txt",
        "w",
        encoding="utf-8"
    ) as f:

        f.write(job)

    for file in files:

        path = os.path.join(
            "data/resumes",
            file.name
        )

        with open(
            path,
            "wb"
        ) as out:

            out.write(
                file.read()
            )

    with st.spinner(
        "Analyzing resumes..."
    ):

        results = (
            rank_candidates()
        )

    st.success(
        "Screening Completed"
    )

    for i,r in enumerate(
        results,
        start=1
    ):

        st.markdown(
f"""
<div class='card'>
<h2>
🏆 Rank {i}
</h2>
<h3>
{r["candidate"]}
</h3>
</div>
""",
unsafe_allow_html=True
)

        left,right=st.columns(
            [1,2]
        )

        with left:

            st.metric(
                "Match Score",
                f"{r['score']}%"
            )

            st.progress(
                int(r["score"])
            )

        with right:

            st.write(
                "Matched Skills"
            )

            if r["skills"]:

                for s in r["skills"]:

                    st.markdown(
f"<span class='skill'>{s}</span>",
unsafe_allow_html=True
)

            else:

                st.write(
                    "No skills detected"
                )

            st.write(
                "Missing Skills"
            )

            if r["missing"]:

                for s in r["missing"]:

                    st.markdown(
f"<span class='missing'>{s}</span>",
unsafe_allow_html=True
)

            else:

                st.success(
                    "No missing skills"
                )

        st.divider()

st.caption(
"Built using Python • spaCy • Scikit-learn"
)