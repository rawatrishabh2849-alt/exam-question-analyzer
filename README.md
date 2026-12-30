# Exam Question Analyzer

Syllabuses are often unorganised, so it is hard to know what to revise first. This app sorts exam questions to help students plan their revision.

## What you can upload
- Question papers (PDF with selectable text)
- Question banks (Excel, with a `question` column; `unit_no` and `marks` are optional)
- A syllabus (PDF with `Unit 1: Title` headings), optional

## What you get
- The questions found in each file
- Questions per unit, by marks (banks with `unit_no` and `marks`)
- Similar questions
- Questions matched to syllabus units and topics
- A revision list of questions that you can download

## Where it can go wrong
- It can miss questions that are worded differently but need the same answer, because it compares words (TF-IDF), not meaning.
- Questions that look alike may still need different answers.
- Scanned PDFs are not supported.
- The revision list is not a prediction of the exam.

## Run it
```
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m streamlit run app.py
```

To try it, upload `sample_question_bank.xlsx`, which contains made-up questions.
