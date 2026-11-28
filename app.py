

import streamlit as st
from pypdf import PdfReader
from question_generator import generate_questions

# Page configuration
st.set_page_config(
    page_title="Smart QGen",
    page_icon="📝",
    layout="wide"
)

# Main heading
st.title("📝 Smart QGen")
st.subheader("Intelligent Question Generation System")

st.write(
    "Upload your study PDF or enter text manually "
    "to generate questions automatically."
)

# PDF upload
st.markdown("### 📄 Upload Study PDF")

uploaded_file = st.file_uploader(
    "Choose your PDF file",
    type=["pdf"]
)

pdf_text = ""

if uploaded_file is not None:
    try:
        reader = PdfReader(uploaded_file)

        for page in reader.pages:
            pdf_text += page.extract_text() or ""

        if pdf_text.strip():
            st.success("PDF uploaded and text extracted successfully!")
        else:
            st.warning("No readable text found in this PDF.")

    except Exception as e:
        st.error(f"Error reading PDF: {e}")

# Manual text input
st.markdown("### ✍️ Or Enter Text Manually")

manual_text = st.text_area(
    "Enter your study material",
    height=200,
    placeholder="Enter your paragraph here..."
)

# Choose input source
if uploaded_file is not None:
    source_text = pdf_text
else:
    source_text = manual_text

# Generate questions
if st.button("🚀 Generate Questions", type="primary"):

    if source_text.strip():

        try:
            questions = generate_questions(source_text)

            st.markdown("## Generated Questions")

            if questions:
                for i, question in enumerate(questions, 1):
                    st.write(f"**Q{i}. {question}**")

                # Download questions
                result = "\n".join(
                    f"Q{i}. {q}"
                    for i, q in enumerate(questions, 1)
                )

                st.download_button(
                    label="Download Questions",
                    data=result,
                    file_name="SmartQGen_Questions.txt",
                    mime="text/plain"
                )

            else:
                st.warning("No questions generated.")

        except Exception as e:
            st.error(f"Question generation error: {e}")

    else:
        st.warning("Please upload a PDF or enter some text.")

st.markdown("---")
st.caption("Smart QGen | NLP-Based Question Generation System")

