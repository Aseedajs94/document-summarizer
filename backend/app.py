import streamlit as st
import fitz  # PyMuPDF
import time
from summarizer import summarize_text

st.set_page_config(page_title="Document Summarizer", layout="wide")
st.title("📄 Document Summarization Tool")

# File upload
uploaded_file = st.file_uploader("Upload a PDF or TXT file", type=["pdf", "txt"])

if uploaded_file:
    file_type = uploaded_file.name.split('.')[-1].lower()
    full_text = ""

    # PDF processing
    if file_type == "pdf":
        with st.spinner("Extracting text from PDF..."):
            try:
                doc = fitz.open(stream=uploaded_file.read(), filetype="pdf")
                for page in doc:
                    full_text += page.get_text()
            except Exception as e:
                st.error(f"❌ Failed to extract text: {str(e)}")
                st.stop()

    # TXT file processing
    elif file_type == "txt":
        try:
            full_text = uploaded_file.read().decode("utf-8")
        except Exception as e:
            st.error(f"❌ Failed to read TXT file: {str(e)}")
            st.stop()

    if not full_text.strip():
        st.error("❌ No text could be extracted from the file.")
        st.stop()

    # Store in session
    st.session_state["document_text"] = full_text
    st.success("✅ Text extracted successfully!")
    with st.expander("📃 Show extracted text"):
        st.write(full_text[:2000])  # limit preview

# Summarization
# Summarization
if "document_text" in st.session_state and st.button("📝 Generate Summary"):
    with st.spinner("Summarizing... please wait"):
        start_time = time.time()  # ⏱️ start timer

        summary = summarize_text(st.session_state["document_text"])

        end_time = time.time()  # ⏱️ end timer
        elapsed = end_time - start_time

    st.subheader("🧠 Summary")
    st.write(summary)

    # Show processing time
    st.info(f"⏱️ Time taken: {elapsed:.2f} seconds")
