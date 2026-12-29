import pandas as pd
import streamlit as st

from extract import read_pdf, split_questions
from load_bank import read_bank
from revision import revision_list
from similar import find_similar
from syllabus import match_topics, read_syllabus

st.title("Exam Question Analyzer")
files = st.file_uploader(
    "Upload question papers (PDF) or question banks (Excel)",
    type=["pdf", "xls", "xlsx"],
    accept_multiple_files=True,
)

syllabus_file = st.file_uploader("Upload a syllabus (PDF), optional", type="pdf")
topics = None
if syllabus_file:
    topics = read_syllabus(read_pdf(syllabus_file))
    if topics.empty:
        st.warning("No 'Unit 1: ...' headings found in the syllabus.")
    else:
        with st.expander("Syllabus topics"):
            st.dataframe(topics, hide_index=True)

questions, sources, marks = [], [], []

for file in files:
    st.subheader(file.name)
    try:
        if file.name.lower().endswith(".pdf"):
            table = pd.DataFrame(split_questions(read_pdf(file)))
        else:
            table = read_bank(file)
    except Exception as error:
        st.error(f"Could not read this file: {error}")
        continue

    if table.empty:
        st.warning("No questions found.")
        continue

    questions += table["question"].astype(str).tolist()
    sources += [file.name] * len(table)
    column = table["marks"] if "marks" in table.columns else pd.Series([None] * len(table))
    marks += pd.to_numeric(column, errors="coerce").tolist()
    st.write(f"{len(table)} questions found")
    st.dataframe(table, hide_index=True)

    if {"unit_no", "marks"} <= set(table.columns):
        st.write("Questions per unit, by marks")
        st.dataframe(pd.crosstab(table["unit_no"], table["marks"]))

if questions:
    st.header("Similar questions")
    threshold = st.slider("How similar should they be?", 0.3, 1.0, 0.6, 0.05)
    pairs = find_similar(questions, sources, threshold)
    if pairs.empty:
        st.info("No similar pairs at this level. Try lowering the slider.")
    else:
        st.dataframe(pairs, hide_index=True)

if questions and topics is not None and not topics.empty:
    st.header("Syllabus matching")
    matches = match_topics(questions, topics)
    st.dataframe(matches, hide_index=True)
    missing = topics[~topics["topic"].isin(matches["topic"])]
    st.subheader("Topics with no matching question")
    if missing.empty:
        st.success("Every topic has at least one question.")
    else:
        st.dataframe(missing, hide_index=True)

if questions:
    st.header("Revision list")
    st.caption("Ordered by how many similar questions appear, then by marks. It is not a prediction.")
    plan = revision_list(questions, marks)
    st.dataframe(plan, hide_index=True)
    st.download_button("Download revision list", plan.to_csv(index=False).encode("utf-8-sig"), "revision_list.csv", "text/csv")
