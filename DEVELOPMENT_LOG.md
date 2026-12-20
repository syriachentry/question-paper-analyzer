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

## Day 10 - Web Interface

- Created a separate Git branch for development.
- Built a simple web interface using Streamlit.
- Added multiple PDF upload functionality.
- Displayed repeated questions and their frequencies.
- Added similar question detection to the webpage.
- Removed manual year input for easier use.
- Tested the application using sample question papers.
- Updated the README and requirements file.

## Day 11 - User Interface Improvements

- Improved the webpage layout.
- Added summary statistics.
- Removed the separate similarity detection section.
- Improved question matching by handling punctuation and selected instruction words.
- Added expandable question results.
- Tested the application with sample PDFs.
- Removed main.py to avoid duplicate code.
- Updated the README.

## Day 12 - Testing with Actual Question Papers

- Tested the application using four question papers.
- Improved PDF text extraction using word positions.
- Added support for multiline questions and subquestions.
- Improved question number detection.
- Removed unnecessary headings and examination marks.
- Added page numbers and question numbers to results.
- Added warnings for unreadable text.
- Identified remaining text recognition issues.