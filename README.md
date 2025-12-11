# 🤖 Containerized Deep Learning NLP Chatbot

**Course:** Professional Training (Intermediate Level) – YN3012170034  
**Assignment:** Final Project  
**Author:** [Your Name]  
**Student ID:** [Your Student ID]

---

## 📖 Overview
This project is a **Retrieval-Augmented Generation (RAG) Chatbot** designed to answer domain-specific questions about Machine Learning, Docker, and Deep Learning. 

It solves the problem of model hallucination by grounding answers in a vector database (**ChromaDB**). The entire application is containerized using **Docker** to ensure reproducibility, eliminating "dependency hell" issues often found in Python ML environments.

## 🚀 Key Features
*   **Semantic Search:** Uses `Sentence-BERT` to understand the *meaning* of questions, not just keywords.
*   **Generative AI:** Uses `LaMini-Flan-T5` (Deep Learning Transformer) to generate human-like answers.
*   **Microservices Architecture:** Fully decoupled services (Frontend, Backend, Database).
*   **Vector Database:** Stores knowledge efficiently using ChromaDB.
*   **Zero-Setup Deployment:** Runs on any machine with Docker installed (Windows/Linux/Mac).

---

## 🛠️ Tech Stack

| Component | Technology | Description |
| :--- | :--- | :--- |
| **Frontend** | Streamlit | Interactive Chat UI |
| **Backend** | FastAPI | High-performance inference API |
| **ML Model** | LaMini-Flan-T5 | Text-to-Text Generation Transformer |
| **Embedding** | all-MiniLM-L6-v2 | Vector Embedding Model |
| **Database** | ChromaDB | Vector Storage & Similarity Search |
| **Container** | Docker & Compose | Orchestration & Virtualization |

---

## 📂 Project Structure

```text
nlp_chatbot_project/
├── docker-compose.yml       # Main orchestration file
├── README.md                # Project documentation
├── backend/
│   ├── app.py               # ML Logic, Model Loading, & API
│   ├── Dockerfile           # Backend container config
│   └── requirements.txt     # Python dependencies (Torch, Transformers)
└── frontend/
    ├── app.py               # UI Logic
    ├── Dockerfile           # Frontend container config
    └── requirements.txt     # UI dependencies (Streamlit)
