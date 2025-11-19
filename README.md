**Minu – AI Chatbot with Retrieval-Augmented Generation (RAG)**
Internship Project – AI Chatbot Developer

Minu is an intelligent RAG-based chatbot designed to provide accurate, context-aware answers by retrieving information from a local knowledge base. The system combines document processing, embedding generation, vector search, and large language model inference to deliver reliable responses.

🚀 Features

Retrieval-Augmented Generation (RAG):
Uses document retrieval + LLMs to ensure grounded responses.

Document Loading & Chunking:
Automatically loads info.txt, splits it into optimal chunks using recursive text splitting.

Vector Store with FAISS:
Creates a high-performance FAISS index for fast similarity search.

Embeddings with HuggingFace:
Generates dense embeddings using sentence-transformers/all-MiniLM-L6-v2.

LLM Integration via Groq:
Uses LLaMA 3.1 70B Versatile (default) through Groq’s high-speed inference API.

Context-Aware Answering:
If information is missing or irrelevant, the chatbot responds with “I don't know”.

Console-based Interaction:
Simple terminal interface for user queries.

📁 Project Structure
.
├── app.py                  # Main chatbot program
├── info.txt                # Knowledge base used for retrieval
├── .env                    # Environment variables (API keys, model names)
└── requirements.txt        # Required Python dependencies

⚙️ Setup
1. Install Dependencies
pip install -r requirements.txt

2. Configure Environment Variables

Create a .env file:

GROQ_API_KEY=your_api_key
GROQ_CHAT_MODEL=llama-3.1-70b-versatile
EMBEDDING_MODEL_NAME=sentence-transformers/all-MiniLM-L6-v2

3. Add Your Knowledge Base

Place your domain-specific content inside info.txt.
The chatbot will learn only from this file.

▶️ Running the Chatbot

Start the chatbot:

python app.py


You will see:

Minu: Hello! I am Minu. How can I help you today?
Type 'exit' to quit.


Ask any question:

User: What is the project about?
Minu: ...


Exit using:

User: exit

🧠 How It Works

Load Documents:
Reads data from info.txt.

Split into Chunks:
Uses recursive splitter for optimal context windows.

Embed Chunks:
Converts text to embeddings using HuggingFace models.

Build Vector Store:
FAISS index enables fast similarity search.

Retrieve Relevant Chunks:
Top-k similar chunks are fetched for each query.

LLM Generates Answer:
Groq LLaMA model produces responses grounded in retrieved context.

💡 Customization Options

Replace info.txt with any domain document (FAQs, project docs, manuals).

Change embedding model via .env.

Swap Groq model for another supported LLM.

Extend the code into a web UI using Streamlit or FastAPI.
