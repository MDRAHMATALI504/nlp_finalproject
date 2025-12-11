import streamlit as st
import requests

# Define Backend URL (use service name 'backend' from docker-compose)
API_URL = "http://backend:8000"

st.set_page_config(page_title="DocuMind", layout="wide")
st.title("📄 DocuMind: Containerized RAG System")

# Sidebar for Ingestion
with st.sidebar:
    st.header("1. Upload Document")
    uploaded_file = st.file_uploader("Upload a PDF", type="pdf")
    
    if uploaded_file is not None:
        if st.button("Process Document"):
            with st.spinner("Processing..."):
                files = {"file": (uploaded_file.name, uploaded_file, "application/pdf")}
                response = requests.post(f"{API_URL}/ingest", files=files)
                if response.status_code == 200:
                    st.success(f"Done! {response.json().get('chunks')} chunks stored.")
                else:
                    st.error("Error processing document.")

# Main Chat Interface
st.header("2. Ask Questions")
user_query = st.text_input("What would you like to know about your document?")

if st.button("Get Answer"):
    if user_query:
        with st.spinner("Thinking..."):
            response = requests.post(f"{API_URL}/ask", params={"query": user_query})
            if response.status_code == 200:
                data = response.json()
                st.subheader("Answer:")
                st.write(data['answer'])
                
                with st.expander("View Retrieved Context"):
                    st.write(data['context'])
            else:
                st.error("Error connecting to backend.")