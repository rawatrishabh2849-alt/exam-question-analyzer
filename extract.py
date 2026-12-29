import re
from pypdf import PdfReader

# A new question starts like "1." , "2)" , "Q3." or "Q.4"
START = re.compile(r"^\s*(?:Q\.?\s*\d+[.)]?|\d+[.)])\s+")
# Marks at the end of a question, like "[5]", "(10 marks)" or "[2 Marks]"
MARKS = re.compile(r"[\[(]\s*(\d+)\s*(?:marks?)?\s*[\])]\s*$", re.IGNORECASE)


def read_pdf(file):
    return "\n".join(page.extract_text() or "" for page in PdfReader(file).pages)


def split_questions(text):
    questions = []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.lower().startswith(("section", "unit")):
            continue
        if START.match(line):
            questions.append(START.sub("", line))
        elif questions:
            questions[-1] += " " + line

    result = []
    for q in questions:
        found = MARKS.search(q)
        marks = int(found.group(1)) if found else None
        result.append({"question": MARKS.sub("", q).strip(), "marks": marks})
    return result
