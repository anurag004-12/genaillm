import os
import json
import traceback
import pandas as pd
from dotenv import load_dotenv
from src.mcqgenerator.utils import read_file,get_table_data 
from src.mcqgenerator.logger import logging
from langchain_google_genai import ChatGoogleGenerativeAI
from src.mcqgenerator.MCQGENERATOR import generate_evaluate_chain
import streamlit as st

#loading json file

with open("Response.json", "r", encoding="utf-8") as file:
    RESPONSE_JSON = json.load(file)

#Creating the title for app
st.title("MCQ Generator and Evaluator Application with Langchain")

#creating the form using st.form
with st.form("mcq_form"):

    uploaded_file = st.file_uploader(
        "Upload PDF/TXT",
        type=["pdf", "txt"]
    )

    number = st.number_input(
        "Number of Questions",
        min_value=1,
        max_value=50,
        value=5
    )

    subject = st.text_input(
        "Subject",
        placeholder="Machine Learning"
    )

    tone = st.selectbox(
        "Complexity Level",
        [
            "Easy",
            "Medium",
            "Hard"
        ]
    )

    submit = st.form_submit_button(
        "Generate MCQs"
    )


if submit:

    try:

        if uploaded_file is None:
            st.error("Please upload a file.")

        else:

            with st.spinner("Generating Quiz..."):

                text = read_file(uploaded_file)

                response = generate_evaluate_chain.invoke({
                    "text": text,
                    "number": number,
                    "subject": subject,
                    "tone": tone,
                    "response_json": RESPONSE_JSON
                })

                st.success("Quiz Generated")

                st.subheader("Quiz")

                quiz_df = get_table_data(
                    response["quiz"]
                )

                st.dataframe(
                    quiz_df,
                    use_container_width=True
                )

                st.subheader("Review")

                st.write(
                    response["review"]
                )

    except Exception as e:

        st.error(
            f"Error: {str(e)}"
        )

