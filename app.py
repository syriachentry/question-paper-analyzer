import re
from collections import Counter
import pymupdf


# Normalize questions for comparison
def normalize_question(text):

    text = " ".join(text.lower().split()).rstrip(".?!").strip()

    if text.startswith("describe "):
        text = "explain " + text[len("describe "):]

    return text


# Group words into rows based on their position
def page_rows(page, exam_layout):

    words = page.get_text("words")

    rows = []
    last_y = None

    for word in sorted(words, key=lambda w: w[1] + w[3]):

        x, top, _, bottom, text = word[:5]

        y = (top + bottom) / 2

        if exam_layout:

            # Remove page headers and footers
            if y < page.rect.height * 0.085 or y > page.rect.height * 0.91:
                continue

            if x < page.rect.width * 0.04:
                continue

            # Remove marks from the right margin
            if x > page.rect.width * 0.83 and re.fullmatch(
                r"\(\d{1,2}[)\\]|[347]|10|a?J|g\)", text
            ):
                continue

        # Identify words belonging to the same row
        if last_y is None or y - last_y > page.rect.height * 0.0085:
            rows.append([])

        rows[-1].append((x, text))

        last_y = y

    # Arrange words from left to right
    for row in rows:

        row.sort()

        line = " ".join(text for x, text in row).strip()

        yield row[0][0] / page.rect.width, line


# Recognize question numbers and subquestions
NUMBER = re.compile(r"^(\d{1,2})(?:[.)]\s*|\s+)(?=[^\d\s])")

PART = re.compile(r"^\(?([a-d])\)\s+", re.I)


# Separate question numbers from question text
def split_label(line, exam_layout):

    if exam_layout:

        # Correct common scanning mistakes
        line = line.lstrip(".,'! ")

        line = re.sub(r"^[Il]\s?([0-9Il])(?=\s)", r"1\1", line)
        line = re.sub(r"^1[Il](?=\s)", "11", line)
        line = re.sub(r"^[Il](?=\s)", "1", line)
        line = re.sub(r"^J(?=\s)", "3", line)
        line = re.sub(r"^l(?=b\))", "", line)
        line = re.sub(r"^[A-Z]\s+a\)", "? a)", line)

    label = ""

    number = NUMBER.match(line)

    if number:
        label = number.group(1)
        line = line[number.end():].lstrip("', ")

    elif line.startswith("? a) "):
        label, line = "?", line[2:]

    part = PART.match(line)

    if part:
        label += part.group(1).lower()
        line = line[part.end():]

    return label, line


# Extract questions from the PDF
def extract_questions(document):

    header = document[0].get_text() if len(document) else ""

    exam_layout = bool(re.search(r"HUT\s*300", header, re.I))

    records = []
    warnings = []

    started = not exam_layout

    parent = ""

    for page in document:

        page_no = page.number + 1

        # Check whether the page contains readable text
        if not page.get_text().strip():

            warnings.append(
                f"Page {page_no} has no readable text."
            )

            continue

        current = None

        for left, line in page_rows(page, exam_layout):

            # Identify examination sections
            if re.match(r"^PART\s+[AB]\b", line, re.I):

                started = True
                parent = ""
                current = None

                continue

            if not started or not line:
                continue

            # Skip unnecessary headings and instructions
            if re.match(
                r"^(?:[-( ]*answer\b|module\b|-?or\b|page\s+\d|downloaded from)",
                line,
                re.I
            ):
                current = None
                continue

            # Skip centered headings
            if exam_layout and left > 0.35:

                current = None
                continue

            # Identify potentially unreadable text
            if re.search(r'[:;^"]{4,}', line):

                warnings.append(
                    f"Page {page_no} has a garbled line. "
                    "Check the original PDF."
                )

                current = None
                continue

            label, body = split_label(line, exam_layout)

            # Identify a new question
            if label and any(c.isalpha() for c in body):

                # Connect subquestions with parent numbers
                if label in ("a", "b", "c", "d"):

                    label = (parent or "?") + label

                else:

                    parent = label.rstrip("abcd")

                if "?" in label:

                    warnings.append(
                        f"Page {page_no} has an unclear question number."
                    )

                current = [page_no, label, body]

                records.append(current)

            # Combine multiline questions
            elif current and len(line) > 1 and any(
                c.isalpha() for c in line
            ):

                current[2] += " " + line

    return records, list(dict.fromkeys(warnings))


# Streamlit web application
def run_app():

    import streamlit as st

    # Page configuration
    st.set_page_config(
        page_title="Question Paper Analyzer",
        page_icon="📄",
        layout="wide"
    )

    st.title("Question Paper Analyzer")

    st.caption(
        "Upload one PDF per exam. "
        "Each question counts at most once per paper."
    )

    # PDF upload section
    files = st.file_uploader(
        "Upload your question papers",
        type=["pdf"],
        accept_multiple_files=True
    )

    if not files or not st.button("Analyze Questions"):
        return

    sources = {}
    originals = {}
    counts = Counter()

    readable_papers = 0

    # Process each uploaded PDF
    for file in files:

        try:

            with pymupdf.open(
                stream=file.getvalue(),
                filetype="pdf"
            ) as document:

                # Check for password-protected PDFs
                if document.needs_pass:

                    st.warning(
                        f"{file.name} needs a password and was skipped."
                    )

                    continue

                records, warnings = extract_questions(document)

        except (RuntimeError, ValueError, pymupdf.FileDataError):

            st.warning(
                f"Could not read {file.name}. This file was skipped."
            )

            continue

        # Display extraction warnings
        for warning in warnings:

            st.warning(f"{file.name} — {warning}")

        if not records:

            st.warning(
                f"No questions found in {file.name}. "
                "Excluded from the totals."
            )

            continue

        readable_papers += 1

        # Preview extracted questions
        with st.expander(
            f"{file.name} — {len(records)} questions and subquestions"
        ):

            for page, label, body in records:

                st.text(f"Page {page} | {label}   {body}")

        # Prevent duplicate counting within a paper
        seen = set()

        for page, label, body in records:

            key = normalize_question(body)

            if key and key not in seen:

                seen.add(key)

                counts[key] += 1

                originals.setdefault(key, body)

                sources.setdefault(key, []).append(
                    f"{file.name} (page {page}, {label})"
                )

    if not readable_papers:
        return

    # Display analysis summary
    st.subheader("Analysis Summary")

    col1, col2, col3 = st.columns(3)

    col1.metric("Question Papers", readable_papers)

    col2.metric("Unique Questions", len(counts))

    col3.metric(
        "Repeated Questions",
        sum(n > 1 for n in counts.values())
    )

    st.caption(
        "These counts use readable questions only. "
        "Check the previews for scan errors."
    )

    st.divider()

    # Display repeated questions
    st.subheader("Repeated Questions")

    if readable_papers == 1:

        st.info(
            "Upload at least two readable papers "
            "to find repetitions."
        )

    elif max(counts.values(), default=0) < 2:

        st.info("No repeated questions found in the extracted text.")

    for key, count in counts.most_common():

        if count > 1:

            with st.expander(originals[key]):

                st.write(
                    f"**Frequency:** {count}/{readable_papers} papers"
                )

                st.write(
                    f"**Percentage:** {100 * count / readable_papers:.1f}%"
                )

                st.write("**Sources**")

                for source in sources[key]:

                    st.text(source)


# Start the application
if __name__ == "__main__":
    run_app()