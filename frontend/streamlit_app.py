import streamlit as st
import requests

BACKEND_URL = "http://127.0.0.1:5000"

st.set_page_config(page_title="Offline AI Research Assistant")

st.title("🧠 Offline AI Research Assistant")
st.write("Upload a research paper and ask academic questions.")

# ---------- PDF UPLOAD ----------
uploaded_file = st.file_uploader("Upload PDF", type="pdf")

if uploaded_file:
    files = {"file": uploaded_file}
    res = requests.post(f"{BACKEND_URL}/upload", files=files)

    if res.status_code == 200:
        st.success(res.json().get("message", "Uploaded successfully"))
    else:
        st.error("PDF upload failed")
        st.text(res.text)

# ---------- QUESTION ASK ----------
question = st.text_input("Ask a research question")

if st.button("Ask"):
    if not question.strip():
        st.warning("Please enter a question")
    else:
        res = requests.post(
            f"{BACKEND_URL}/ask",
            json={"question": question}
        )

        if res.status_code == 200:
            st.write("### Answer")
            st.write(res.json().get("answer"))
        else:
            st.error("Failed to get answer")
            st.text(res.text)
