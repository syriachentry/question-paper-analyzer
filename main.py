import pymupdf
from collections import Counter
from difflib import SequenceMatcher

pdf_files = {
    "sample.pdf": 2024,
    "sample2.pdf": 2023,
    "sample3.pdf": 2022
}

questions = []
question_sources = {}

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

                    if question not in question_sources:
                        question_sources[question] = []

                    question_sources[question].append(pdf_file)

    document.close()

    questions.extend(paper_questions)

question_counts = Counter(questions)

total_papers = len(pdf_files)

for question, count in question_counts.most_common():
    if count > 1:
        frequency = (count / total_papers) * 100
        
        sources = question_sources[question]
        years = [str(pdf_files[file]) for file in sources]

        print(f"\nQuestion: {question}")
        print(f"Frequency: {count}/{total_papers} papers ({frequency:.1f}%)")
        print(f"Years: {', '.join(years)}")
        print(f"Sources: {', '.join(sources)}")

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