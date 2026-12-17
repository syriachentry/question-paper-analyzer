import pymupdf
from collections import Counter
from difflib import SequenceMatcher

pdf_files = ["sample.pdf", "sample2.pdf", "sample3.pdf"]

questions = []

for pdf_file in pdf_files:
    document = pymupdf.open(pdf_file)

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

                if question not in paper_questions:
                    paper_questions.append(question)

    document.close()

    questions.extend(paper_questions)

question_counts = Counter(questions)

total_papers = len(pdf_files)

for question, count in question_counts.most_common():
    if count > 1:
        frequency = (count / total_papers) * 100
        print(f"{question} - {count} papers - {frequency:.1f}%")

unique_questions = list(question_counts.keys())

for i in range(len(unique_questions)):
    for j in range(i + 1, len(unique_questions)):

        question1 = unique_questions[i]
        question2 = unique_questions[j]

        similarity = SequenceMatcher(None, question1, question2).ratio()

        if similarity >= 0.75:
            print(f"\nQuestion 1: {question1}")
            print(f"Question 2: {question2}")
            print(f"Similarity: {similarity * 100:.1f}%")