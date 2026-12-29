import pandas as pd
import streamlit as st

from extract import read_pdf, split_questions
from load_bank import read_bank
from similar import find_similar

st.title("Exam Question Analyzer")
files = st.file_uploader(
    "Upload question papers (PDF) or question banks (Excel)",
    type=["pdf", "xls", "xlsx"],
    accept_multiple_files=True,
)

questions, sources = [], []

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
