# **Development Log**

## Day 1 - Project Setup
- Created the project folder.
- Verified Python installation.
- Created and executed the first Python program.

## Day 2 - PDF Text Extraction
- Installed PyMuPDF.
- Created a sample question paper.
- Extracted text from a PDF using Python.

## Day 3 - Question Extraction
- Separated extracted text into individual lines.
- Filtered out unnecessary headings.
- Stored questions in a list.

## Day 4 - Question Normalization
- Removed question numbers.
- Converted text to lowercase.
- Removed unnecessary spaces.

## Day 5 - Multiple PDF Processing
- Created additional sample question papers.
- Implemented processing of multiple PDFs.

## Day 6 - Repeated Question Detection
- Used Counter to identify repeated questions.
- Sorted questions by occurrence frequency.

## Day 7 - Frequency Analysis
- Prevented duplicate counting within individual papers.
- Calculated historical frequency percentages.

## Day 8 - Text Similarity Detection
- Attempted to implement TF-IDF using Scikit-learn.
- Encountered a Windows Application Control restriction.
- Switched to Python's built-in difflib library.
- Implemented automated question comparison.
- Used an initial similarity threshold of 75%.

## Day 9 - Question Source and Year Tracking

- Associated PDF filenames with examination years using a Python dictionary.
- Implemented source tracking for extracted questions.
- Displayed examination years and corresponding PDF filenames.
- Verified frequency calculations and source information using sample papers.
- Confirmed that existing text similarity detection still works.

### Current Limitations
- Examination years are assigned manually.
- Source information is displayed only for exact repeated questions.