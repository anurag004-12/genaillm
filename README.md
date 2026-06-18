# MCQ Generator and Evaluator using LangChain + Gemini

## Live Demo

Access the deployed application here:

https://mcqgenerator-zmfbdd5dsftbauwadi2x27.streamlit.app/

---

## Overview

MCQ Generator and Evaluator is an AI-powered application that generates Multiple Choice Questions (MCQs) from uploaded PDF or TXT files and evaluates the quality and complexity of the generated quiz.

The application uses Large Language Models through LangChain and Google Gemini to create subject-specific quizzes with adjustable difficulty levels.

---

## Features

* Upload PDF and TXT documents
* Generate custom number of MCQs
* Select subject and difficulty level
* AI-generated quiz creation
* Automatic quiz evaluation and review
* Streamlit-based interactive UI
* LangChain pipeline integration
* Google Gemini model support

---

## Tech Stack

Frontend:

* Streamlit

Backend:

* Python
* LangChain
* Google Gemini

Libraries:

* PyPDF2
* Pandas
* python-dotenv

---

## Project Structure

```plaintext
genaillm/
│
├── Streamlit.py
├── requirements.txt
├── setup.py
├── Response.json
├── README.md
├── .gitignore
│
├── src/
│   └── mcqgenerator/
│       ├── MCQGENERATOR.py
│       ├── utils.py
│       └── logger.py
│
└── logs/
```

---

## Installation

Clone repository: 

```bash
git clone https://github.com/anurag004-12/MCQGenerator.git
cd genaillm
```

Create environment:

```bash
conda create -p env python=3.11 -y
conda activate ./env
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create `.env`

```env
GOOGLE_API_KEY=YOUR_API_KEY
```

---

## Run Application

```bash
streamlit run Streamlit.py
```

Application will run locally.

---

## Usage

1. Upload PDF or TXT file
2. Enter number of questions
3. Select subject
4. Choose difficulty level
5. Click Generate MCQs
6. View generated quiz and evaluation

---

## Deployment

This project can be deployed using:

* Streamlit Community Cloud
* Render
* Hugging Face Spaces

---

## Example Workflow

```plaintext
Upload File
     ↓
Extract Text
     ↓
Generate MCQs
     ↓
Evaluate Quiz
     ↓
Display Results
```

---

## Future Improvements

* Export MCQs to PDF
* Add authentication
* Store generated quizzes
* Support DOCX files
* Add multilingual support

---

## Author

Anurag Patel


