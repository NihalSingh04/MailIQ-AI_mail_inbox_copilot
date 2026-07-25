# 📬 MailIQ – AI Inbox Copilot

MailIQ is an AI-powered inbox assistant that transforms your Gmail into an intelligent workspace. Instead of manually searching through emails, users can ask natural language questions, retrieve relevant conversations, summarize threads, and extract actionable insights such as meetings, tasks, internships, and job opportunities.

Built using a multi-agent architecture, Retrieval-Augmented Generation (RAG), and semantic search, MailIQ acts as an intelligent email copilot.

---

## ✨ Features

- 🔐 Secure Gmail OAuth Authentication
- 📥 Automatic Gmail Synchronization
- 🧠 AI-powered Semantic Email Search
- 🤖 Multi-Agent Email Intelligence
- 📅 Meeting Detection
- ✅ Task & Deadline Extraction
- 💼 Internship Email Detection
- 🏢 Job Opportunity Detection
- 📝 AI Email Summaries
- 💬 Natural Language Chat Interface
- ⚡ FastAPI Backend
- 🎨 React Frontend
- 🗂️ ChromaDB Vector Database
- 🔍 SentenceTransformer Embeddings

---

## 🏗️ Architecture

```
                Gmail API
                    │
                    ▼
           Gmail Processing Layer
                    │
      ┌─────────────┴─────────────┐
      │                           │
 Email Cleaning             Metadata Extraction
      │                           │
      └─────────────┬─────────────┘
                    ▼
              Email Chunking
                    │
                    ▼
          Sentence Embeddings
                    │
                    ▼
             Chroma Vector DB
                    │
                    ▼
             Semantic Retrieval
                    │
                    ▼
          LangGraph Orchestrator
                    │
        ┌───────────┼────────────┐
        ▼           ▼            ▼
   Search Agent  Meeting Agent  Task Agent
        │           │            │
        ├───────────┼────────────┤
        ▼           ▼            ▼
 Internship      Job Agent   Summary Agent
        │
        ▼
     Gemini LLM
        │
        ▼
     React Frontend
```

---

## 🛠️ Tech Stack

### Frontend

- React.js
- Vite
- CSS
- Axios

### Backend

- FastAPI
- LangGraph
- Google Gemini API
- ChromaDB
- Sentence Transformers
- Pydantic
- Uvicorn

### AI Stack

- Retrieval-Augmented Generation (RAG)
- Multi-Agent Architecture
- Semantic Search
- Embedding-based Retrieval

---

## 📂 Project Structure

```
MailIQ/
│
├── backend/
│   ├── agents/
│   ├── core/
│   ├── database/
│   ├── gmail/
│   ├── graph/
│   ├── models/
│   ├── rag/
│   ├── routes/
│   ├── services/
│   ├── vector_db/
│   └── main.py
│
├── frontend/
│   ├── src/
│   ├── public/
│   └── package.json
│
├── README.md
└── .gitignore
```

---

## ⚙️ Installation

### Clone the Repository

```bash
git clone https://github.com/<your-username>/MailIQ.git

cd MailIQ
```

---

### Backend Setup

```bash
cd backend

python -m venv .venv

source .venv/bin/activate      # macOS/Linux

pip install -r requirements.txt
```

Create a `.env` file inside the backend directory.

```env
GEMINI_API_KEY=your_api_key
GOOGLE_CLIENT_ID=your_client_id
GOOGLE_CLIENT_SECRET=your_client_secret
```

Run the backend

```bash
uvicorn main:app --reload
```

---

### Frontend Setup

```bash
cd frontend

npm install

npm run dev
```

---

## 🚀 Workflow

1. Connect Gmail using OAuth
2. Fetch user emails
3. Clean and normalize email content
4. Chunk long emails
5. Generate vector embeddings
6. Store embeddings in ChromaDB
7. Perform semantic retrieval
8. Route query through LangGraph
9. Execute specialized AI agents
10. Generate contextual responses

---

## 📸 Demo

Add screenshots or a demo GIF here.

```
/assets/demo.gif
/assets/chat.png
/assets/dashboard.png
```

---

## 🔮 Future Improvements

- Voice-enabled AI assistant
- Email drafting and reply suggestions
- Calendar integration
- Slack integration
- Outlook support
- Real-time email monitoring
- Multi-user authentication
- Docker deployment
- Cloud-hosted vector database

---

## 🤝 Contributing

Contributions are welcome.

1. Fork the repository
2. Create a feature branch

```bash
git checkout -b feature/new-feature
```

3. Commit your changes

```bash
git commit -m "Add new feature"
```

4. Push to your branch

```bash
git push origin feature/new-feature
```

5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

**Nihal Singh**

AI • Full Stack • Generative AI • RAG • Multi-Agent Systems

GitHub: https://github.com/<your-username>
