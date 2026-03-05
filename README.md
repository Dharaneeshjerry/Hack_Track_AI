# ⚡ HackTrack AI
### Hackathon Assistance & Tracking AI Agent

A full-stack AI-powered platform for managing hackathon participation for engineering students, with role-based dashboards for Students, Faculty, and HOD.

---

## 🏗️ Architecture

```
Frontend:   Streamlit Web Dashboard (app.py)
Backend:    FastAPI REST API (api.py)
AI Layer:   Google Gemini 1.5 Flash + LangChain + Multi-Agent System
Database:   SQLite (hacktrack.db)
```

---

## 🚀 Quick Start

### Option 1: Run Script
```bash
chmod +x run.sh
./run.sh
```

### Option 2: Manual
```bash
# Install dependencies
pip install -r requirements.txt

# Initialize database
python3 -c "from database import init_db; init_db()"

# Run Streamlit frontend
streamlit run app.py

# Run FastAPI backend (optional, in separate terminal)
uvicorn api:app --reload --port 8000
```

### Open browser: http://localhost:8501

---

## 🔑 Demo Login Credentials

| Role    | ID   | Password    |
|---------|------|-------------|
| Student | S001 | student123  |
| Student | S002 | student123  |
| Student | S003 | student123  |
| Faculty | F001 | faculty123  |
| HOD     | H001 | hod123      |

---

## 🤖 AI Features (Gemini API Key Required)

To enable real AI responses, set your Google Gemini API key:

**In the app:** Enter your API key in the sidebar input field.

**Or via environment:**
```bash
export GEMINI_API_KEY="your_api_key_here"
streamlit run app.py
```

Get a free API key at: https://aistudio.google.com/app/apikey

> **Without API key:** The app works fully with smart mock responses demonstrating all features.

---

## 👨‍🎓 Student Dashboard Features

| Feature | Description |
|---------|-------------|
| 🏠 Home | Stats overview, skill profile |
| 🏆 Hackathons | Discover & register for hackathons |
| 💡 Idea Generation | AI generates 5 project ideas with full details |
| 👥 Team Formation | AI suggests optimal team composition |
| 🗺️ Roadmap | Week-by-week preparation plan |
| 📊 Progress | Visual charts, timeline tracking |
| 💾 Saved Ideas | Library of generated ideas |
| 🤖 AI Chat | Conversational mentor with intent routing |

---

## 👩‍🏫 Faculty Dashboard Features
- Class participation overview
- Student performance ranking
- Hackathon results analytics
- Department statistics

---

## 🎓 HOD Dashboard Features
- Department Innovation Score (0-100)
- Cross-department comparison charts
- Top performer leaderboard
- Domain distribution analytics

---

## 📡 API Endpoints (FastAPI)

```
POST /login                       - Authentication
GET  /hackathons                  - List all hackathons
POST /register_hackathon          - Register for hackathon
GET  /track_progress/{student_id} - Get progress + stats
POST /generate_idea               - AI idea generation
GET  /recommend_hackathons/{id}   - Personalized recommendations
POST /generate_team               - AI team formation
POST /generate_roadmap            - Preparation roadmap
POST /chat                        - AI chat agent
GET  /analytics                   - Overall analytics
```

API Documentation: http://localhost:8000/docs

---

## 📁 Project Structure

```
hacktrack_ai/
├── app.py          # Main Streamlit frontend (all dashboards)
├── api.py          # FastAPI REST backend
├── agents.py       # AI agents (Gemini + fallback mocks)
├── database.py     # SQLite database + seed data
├── requirements.txt
├── run.sh          # Quick start script
└── README.md
```

---

## 🗄️ Database Schema

- **students** - Student profiles (ID, name, dept, skills, interests)
- **faculty** - Faculty accounts
- **hod** - HOD accounts
- **hackathons** - 8 pre-seeded hackathons
- **participation** - Registration + status + results
- **ideas** - Saved AI-generated ideas

---

## 🤖 AI Agents

1. **Recommendation Agent** - Match hackathons to student profile
2. **Idea Generation Agent** - 5 structured project ideas
3. **Team Formation Agent** - Complementary skills matching
4. **Roadmap Agent** - Week-by-week learning plan
5. **Analytics Agent** - Success rate computation
6. **Chat Agent** - Intent-based query routing

---

*Built with ❤️ using Streamlit, FastAPI, Google Gemini, LangChain*
