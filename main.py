import json
from pathlib import Path
import streamlit as st

from engine.connectors import connect_sqlite
from engine.evaluator import evaluate_sqlite_governance
from engine.scoring import score_from_auto_evaluation, score_assessment


BASE_DIR = Path(__file__).resolve().parent
QUESTIONS_PATH = BASE_DIR / "data" / "questions.json"


st.set_page_config(page_title="AI Governance Scorecard", layout="wide")

st.title("AI Governance Scorecard")

mode = st.radio(
    "Select mode",
    ["Demo Questionnaire", "Database Evaluator"]
)

# ---------------------------------------------------------
# QUESTIONNAIRE MODE
# ---------------------------------------------------------

if mode == "Demo Questionnaire":

    st.header("Governance Assessment Questionnaire")

    with open(QUESTIONS_PATH) as f:
        questions = json.load(f)

    responses = {}

    # group questions by domain
    domains = {}

    for q in questions:
        domains.setdefault(q["domain"], []).append(q)

    for domain, items in domains.items():
        st.subheader(domain)

        for q in items:
            st.markdown(f"**{q['question']}**")

            st.caption(q["description"])

            responses[q["id"]] = st.slider(
                "Score",
                min_value=1,
                max_value=5,
                value=3,
                key=q["id"]
            )

            st.markdown(
                """
1 — No formal governance practices exist  
2 — Ad-hoc or inconsistent governance practices  
3 — Defined processes exist but are inconsistently applied  
4 — Governance practices are well established  
5 — Mature governance with continuous monitoring and improvement
"""
            )

            st.divider()

    if st.button("Calculate Governance Score"):

        result = score_assessment(responses, questions)

        st.subheader("Overall Governance Maturity")
        st.metric("Score", f'{result["overall_score"]:.2f} / 5')

        st.subheader("Domain Scores")
        st.json(result["domain_scores"])

        st.subheader("Recommendations")

        for rec in result["recommendations"]:
            st.write(f"- {rec}")


# ---------------------------------------------------------
# DATABASE EVALUATOR MODE
# ---------------------------------------------------------

elif mode == "Database Evaluator":

    st.header("Database Governance Evaluator")

    db_path = st.text_input(
        "SQLite database path",
        "data/sample.db"
    )

    if st.button("Run Evaluation"):

        conn = connect_sqlite(db_path)

        evaluation = evaluate_sqlite_governance(conn)

        result = score_from_auto_evaluation(evaluation["auto_scores"])

        st.subheader("Overall Governance Maturity")

        st.metric(
            "Score",
            f'{result["overall_score"]:.2f} / 5'
        )

        st.subheader("Domain Scores")

        st.json(result["domain_scores"])

        st.subheader("Findings")

        for finding in evaluation["findings"]:
            st.write(
                f"[{finding['severity']}] {finding['domain']} - "
                f"{finding['object']}: {finding['issue']}"
            )

        st.subheader("Recommendations")

        for rec in result["recommendations"]:
            st.write(f"- {rec}")
