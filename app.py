import streamlit as st
import pymupdf
from collections import Counter


# Normalize questions for comparison
def normalize_question(question):

    question = question.lower()

    question = " ".join(question.split())

    question = question.rstrip(".?!").strip()

    if question.startswith("describe "):
        question = "explain " + question[len("describe "):]

    return question


# Page configuration
st.set_page_config(
    page_title="Question Paper Analyzer",
    page_icon="📄",
    layout="wide"
)

st.title("Question Paper Analyzer")

st.caption(
    "Upload previous examination papers to identify "
    "repeated questions and their frequency."
)

st.divider()


# Upload PDF files
uploaded_files = st.file_uploader(
    "Upload your question papers",
    type=["pdf"],
    accept_multiple_files=True
)


if uploaded_files:

    st.success(f"{len(uploaded_files)} PDF files uploaded successfully!")

    if st.button("Analyze Questions"):

        questions = []
        question_sources = {}
        original_questions = {}

        # Read uploaded PDF files
        for file in uploaded_files:

            document = pymupdf.open(
                stream=file.getvalue(),
                filetype="pdf"
            )

            paper_questions = []

            # Extract text from each page
            for page in document:

                text = page.get_text()
                lines = text.splitlines()

                for line in lines:

                    line = line.strip()

                    if line and line[0].isdigit():

                        question = line.split(".", 1)[-1].strip()

                        normalized = normalize_question(question)

                        # Avoid duplicates within the same paper
                        if normalized and normalized not in paper_questions:

                            paper_questions.append(normalized)

                            # Store original questions
                            if normalized not in original_questions:
                                original_questions[normalized] = question

                            # Store source filenames
                            if normalized not in question_sources:
                                question_sources[normalized] = []

                            question_sources[normalized].append(file.name)

            document.close()

            questions.extend(paper_questions)

        # Calculate frequency
        question_counts = Counter(questions)

        total_papers = len(uploaded_files)
        total_unique = len(question_counts)

        total_repeated = sum(
            1 for count in question_counts.values() if count > 1
        )

        # Display summary
        st.subheader("Analysis Summary")

        col1, col2, col3 = st.columns(3)

        col1.metric("Question Papers", total_papers)
        col2.metric("Unique Questions", total_unique)
        col3.metric("Repeated Questions", total_repeated)

        st.divider()

        # Display expandable results
        st.subheader("Repeated Questions")

        if total_repeated == 0:
            st.info("No repeated questions found.")

        for question, count in question_counts.most_common():

            if count > 1:

                frequency = (count / total_papers) * 100

                sources = question_sources[question]

                original = original_questions[question]

                with st.expander(original):

                    st.write(f"**Frequency:** {count}/{total_papers} papers")

                    st.write(f"**Percentage:** {frequency:.1f}%")

                    st.write(f"**Sources:** {', '.join(sources)}")