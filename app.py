import streamlit as st
import pymupdf
from collections import Counter
from difflib import SequenceMatcher

st.title("Question Paper Analyzer")

st.write("Identify repeated and similar examination questions.")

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

        for file in uploaded_files:
            document = pymupdf.open(
                stream=file.getvalue(),
                filetype="pdf"
            )

            paper_questions = []

            for page in document:
                text = page.get_text()
                lines = text.splitlines()

                for line in lines:
                    line = line.strip()

                    if line and line[0].isdigit():
                        question = line.split(".", 1)[-1].strip()
                        question = " ".join(question.split())
                        question = question.lower()

                        if question and question not in paper_questions:
                            paper_questions.append(question)

                            if question not in question_sources:
                                question_sources[question] = []

                            question_sources[question].append(file.name)

            document.close()
            questions.extend(paper_questions)

        question_counts = Counter(questions)
        total_papers = len(uploaded_files)

        st.subheader("Repeated Questions")

        for question, count in question_counts.most_common():
            if count > 1:
                frequency = (count / total_papers) * 100

                sources = question_sources[question]

                st.write(f"**Question:** {question}")
                st.write(f"Frequency: {count}/{total_papers} papers")
                st.write(f"Percentage: {frequency:.1f}%")
                st.write(f"Sources: {', '.join(sources)}")

                st.divider()

        st.subheader("Similar Questions")

        unique_questions = list(question_counts.keys())

        for i in range(len(unique_questions)):
            for j in range(i + 1, len(unique_questions)):

                question1 = unique_questions[i]
                question2 = unique_questions[j]

                similarity = SequenceMatcher(
                    None, question1, question2
                ).ratio()

                if similarity >= 0.75:
                    st.write(f"**Question 1:** {question1}")
                    st.write(f"**Question 2:** {question2}")
                    st.write(f"Similarity: {similarity * 100:.1f}%")

                    st.divider()