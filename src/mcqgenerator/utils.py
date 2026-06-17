import os
import json
import traceback
import PyPDF2
import pandas as pd

def read_file(file):

    try:

        if file.name.lower().endswith(".pdf"):

            pdf_reader = PyPDF2.PdfReader(file)

            text = ""

            for page in pdf_reader.pages:

                page_text = page.extract_text()

                if page_text:
                    text += page_text + "\n"

            return text.strip()

        elif file.name.lower().endswith(".txt"):

            return file.read().decode("utf-8").strip()

        else:
            raise ValueError(
                "Unsupported file format. Upload PDF or TXT."
            )

    except Exception as e:

        traceback.print_exc()

        raise ValueError(
            f"Error reading file: {str(e)}"
        )
    




def get_table_data(quiz):

    try:

        # If quiz comes as string
        if isinstance(quiz, str):

            quiz = (
                quiz
                .replace("```json", "")
                .replace("```", "")
                .strip()
            )

            quiz = json.loads(quiz)

        quiz_table_data = []

        for key, value in quiz.items():

            mcq = value["mcq"]

            options = " | ".join([
                f"{option}: {option_value}"
                for option, option_value in value["options"].items()
            ])

            correct = value["correct"]

            quiz_table_data.append({
                "Question No": key,
                "MCQ": mcq,
                "Choices": options,
                "Correct": correct
            })

        return pd.DataFrame(quiz_table_data)

    except Exception as e:
        raise ValueError(
            f"Error creating quiz table: {str(e)}"
        )