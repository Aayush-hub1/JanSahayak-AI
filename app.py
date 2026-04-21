import streamlit as st

from modules.ocr import extract_text
from modules.explainer import explain_form
from modules.translator import translate_text


st.title("JanSahayak AI")
st.subheader("Government Form Assistant")


uploaded_file = st.file_uploader(
    "Upload Government Form PDF",
    type="pdf"
)


if uploaded_file:

    st.success("PDF uploaded")

    text = extract_text(uploaded_file)


    if st.button("Explain Form"):

        explanation = explain_form(text)

        st.write("### Form Explanation")

        st.write(explanation)


        language = st.selectbox(
            "Choose Language",
            ["Hindi","Punjabi"]
        )


        if st.button("Translate"):

            translated = translate_text(
                explanation,
                language
            )

            st.write("### Translation")

            st.write(translated)

            st.subheader("Eligibility Checker")

income = st.number_input(
    "Family Income"
)

girls = st.selectbox(
    "Girls in Family",
    [1,2,3,4]
)

if st.button("Check Eligibility"):

    if income < 800000 and girls <= 2:

        st.success(
           "Eligible for PRAGATI Scholarship"
        )

    else:

        st.error(
           "Not Eligible"
        )