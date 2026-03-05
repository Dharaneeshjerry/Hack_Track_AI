import os
import re

# Graceful import of google.generativeai
try:
    import google.generativeai as genai
    GENAI_AVAILABLE = True
except ImportError:
    GENAI_AVAILABLE = False
    genai = None

GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")

def get_model():
    """Return a Gemini model instance, or None if unavailable."""
    if GENAI_AVAILABLE and GEMINI_API_KEY:
        try:
            genai.configure(api_key=GEMINI_API_KEY)
            return genai.GenerativeModel("gemini-1.5-flash")
        except Exception:
            try:
                # Fallback model name for older SDK versions
                return genai.GenerativeModel("gemini-pro")
            except Exception:
                return None
    return None

def call_gemini(prompt: str, fallback: str = "") -> str:
    """Call Gemini API with robust fallback."""
    try:
        model = get_model()
        if model:
            response = model.generate_content(prompt)
            # Handle different response formats across SDK versions
            if hasattr(response, "text"):
                return response.text
            elif hasattr(response, "parts"):
                return "".join(part.text for part in response.parts if hasattr(part, "text"))
            else:
                return str(response)
        return fallback if fallback else generate_mock_response(prompt)
    except Exception:
        return fallback if fallback else generate_mock_response(prompt)

def generate_mock_response(prompt: str) -> str:
    """Smart mock responses when API key is not set."""
    p = prompt.lower()
    if "idea" in p or "project" in p or "generate" in p:
        return mock_ideas_response()
    elif "team" in p or "form" in p:
        return mock_team_response()
    elif "roadmap" in p or "preparation" in p or "week" in p:
        return mock_roadmap_response()
    elif "recommend" in p or "hackathon" in p or "suggest" in p:
        return mock_recommendations()
    else:
        return (
            "👋 I'm **HackTrack AI**, your hackathon mentor!\n\n"
            "I can help you with:\n"
            "- 💡 **Project Ideas** — domain-specific, buildable in 48h\n"
            "- 👥 **Team Formation** — match complementary skills\n"
            "- 🗺️ **Preparation Roadmap** — week-by-week plan\n"
            "- 🏆 **Hackathon Recommendations** — based on your profile\n\n"
            "> ⚙️ Set your **GEMINI_API_KEY** in the sidebar for full AI power!"
        )

def mock_ideas_response() -> str:
    return """
**Idea 1: MediScan AI** 🏥
- **Problem Statement:** Rural patients (500M+) lack access to specialist diagnosis due to doctor shortages
- **Solution Overview:** AI-powered symptom checker using NLP + medical image analysis via smartphone camera
- **Tech Stack:** Python, TensorFlow/Keras, Flutter, Firebase, FastAPI
- **Innovation Factor:** 94% diagnostic accuracy model trained on 1M+ anonymized cases; works offline
- **Real-World Impact:** Serve 500M+ underserved rural population, reduce misdiagnosis by 60%

---

**Idea 2: GreenRoute Navigator** 🌍
- **Problem Statement:** Urban commuters have no way to choose eco-friendly transport options in real-time
- **Solution Overview:** Carbon-footprint-aware routing app comparing walking, cycling, transit & driving
- **Tech Stack:** React Native, Google Maps API, Python FastAPI, PostgreSQL, ML carbon model
- **Innovation Factor:** Real-time carbon scoring algorithm with gamified eco-points reward system
- **Real-World Impact:** 30% reduction in per-capita urban carbon emissions if adopted city-wide

---

**Idea 3: EduBridge VR** 🎓
- **Problem Statement:** 200M+ students in remote areas lack access to quality interactive education
- **Solution Overview:** Browser-based VR classroom with AI-personalized learning paths & live tutors
- **Tech Stack:** Three.js, WebXR, Node.js, MongoDB, Python ML for personalization
- **Innovation Factor:** Works on basic smartphones; AI adjusts content difficulty in real-time
- **Real-World Impact:** Democratize quality education globally, reduce learning gap by 45%

---

**Idea 4: AgriBot Smart Farming** 🌾
- **Problem Statement:** Small-scale farmers lose 40% of crops due to poor pest/disease detection
- **Solution Overview:** IoT sensor network + computer vision for early crop disease detection & yield prediction
- **Tech Stack:** Raspberry Pi, Python, TensorFlow Lite, AWS IoT, React dashboard
- **Innovation Factor:** Edge AI runs on $20 devices without internet; SMS alerts for low-connectivity areas
- **Real-World Impact:** 40% increase in yield, reduce pesticide use by 35%, serve 500M smallholder farmers

---

**Idea 5: SafeCity Predictor** 🛡️
- **Problem Statement:** Law enforcement lacks proactive tools to prevent crime before it happens
- **Solution Overview:** ML-based spatiotemporal crime hotspot prediction + resource allocation system
- **Tech Stack:** Python, scikit-learn, XGBoost, React, Mapbox, PostgreSQL + PostGIS
- **Innovation Factor:** Combines 15+ data sources (weather, events, historical) for 89% prediction accuracy
- **Real-World Impact:** 25% reduction in urban crime rates, optimize police patrol routes
"""

def mock_team_response() -> str:
    return """
## 🤝 Optimal Team Composition

Based on your profile analysis, here's the ideal 4-person team:

---

### 👑 Team Lead — **Arjun Kumar** (S001)
- **Skills:** Python, Machine Learning, Leadership, System Design
- **Why chosen:** Strong technical + soft skills; can coordinate AI development and team direction
- **Primary Responsibility:** Project architecture, AI model development, demo presentation

---

### ⚙️ Backend Developer — **Karan Singh** (S005)
- **Skills:** Data Science, SQL, REST APIs, Python
- **Why chosen:** Complements ML focus with data pipeline and backend expertise
- **Primary Responsibility:** Database design, API endpoints, data processing pipeline

---

### 🎨 Frontend Developer — **Priya Sharma** (S002)
- **Skills:** React, Node.js, UI/UX, MongoDB
- **Why chosen:** Full-stack web skills fill the UI gap perfectly
- **Primary Responsibility:** Dashboard UI, data visualization, user experience

---

### 📱 Mobile/IoT — **Sneha Patel** (S004)
- **Skills:** Flutter, Firebase, Dart, Mobile Development
- **Why chosen:** Cross-platform mobile skills add deployment versatility
- **Primary Responsibility:** Mobile app, real-time data sync, demo interface

---

### 📊 Team Synergy Score: **96 / 100**

**Success Strategy:**
1. Day 1: Architecture planning + role assignment
2. Day 2: Parallel development (each member owns their module)
3. Day 3: Integration, testing, and polished demo
"""

def mock_roadmap_response() -> str:
    return """
## 🗺️ 4-Week Hackathon Preparation Roadmap

---

### 📅 Week 1: Foundation & Research
| Day | Task |
|-----|------|
| 1–2 | Read problem statement × 3 times, define scope & constraints |
| 3–4 | Technology research, choose final stack, set up GitHub repo |
| 5–7 | System architecture diagram + database schema design |

**🎯 Milestone:** Finalized tech stack, architecture doc, team GitHub ready  
**📚 Skills:** System Design, Git/GitHub, Project Management  
**🔗 Resources:** System Design Primer (GitHub), draw.io for diagrams

---

### 📅 Week 2: Core Development
| Day | Task |
|-----|------|
| 1–3 | Backend API development (FastAPI/Node.js) + database setup |
| 4–5 | AI/ML model training or integration (if applicable) |
| 6–7 | Unit testing, fix bugs, API documentation |

**🎯 Milestone:** Working backend with all core endpoints + basic AI  
**📚 Skills:** FastAPI, SQLite/PostgreSQL, Python ML Libraries  
**🔗 Resources:** FastAPI official docs, Hugging Face models, Kaggle datasets

---

### 📅 Week 3: Frontend & Integration
| Day | Task |
|-----|------|
| 1–3 | Build complete UI (React/Streamlit/Flutter) |
| 4–5 | Connect frontend to backend APIs |
| 6–7 | End-to-end testing, fix integration bugs |

**🎯 Milestone:** Fully integrated working prototype  
**📚 Skills:** React/Streamlit, REST API integration, Postman testing  
**🔗 Resources:** React official docs, Streamlit docs, Postman tutorials

---

### 📅 Week 4: Polish, Deploy & Present
| Day | Task |
|-----|------|
| 1–2 | Performance optimization + edge case handling |
| 3–4 | Deploy to Render/Railway/Vercel (free tier) |
| 5–6 | Create demo video + presentation slides |
| 7   | Final rehearsal + submission |

**🎯 Milestone:** Live deployed app + winning pitch deck  
**📚 Skills:** Deployment (Docker/Render), Presentation, Storytelling  
**🔗 Resources:** Render.com free hosting, Canva for slides, Loom for demo video

---

> 💡 **Pro Tip:** Judges value **working demo > perfect code**. Deploy early, iterate often!
"""

def mock_recommendations() -> str:
    return """
## 🏆 Top Hackathon Recommendations For You

---

**1. Smart India Hackathon 2025** 🇮🇳
- **Match Score:** 95% | **Domain:** GovTech / National Problems
- **Prize:** ₹1,00,000 | **Deadline:** Aug 30, 2025 | **Mode:** Hybrid
- **Why you:** Your Python + ML skills align perfectly with government problem statements
- **Tip:** Focus on rural/agriculture or healthcare problem statements — highest win rate

---

**2. Healthcare AI Hackathon** 🏥
- **Match Score:** 92% | **Domain:** Healthcare + AI
- **Prize:** ₹50,000 | **Deadline:** Sep 1, 2025 | **Mode:** Online
- **Why you:** Your ML background is ideal; healthcare AI has huge impact potential
- **Tip:** Build a working prototype, not just a concept — judges test the demo live

---

**3. Google Solution Challenge** 🌍
- **Match Score:** 88% | **Domain:** UN SDGs / Sustainability
- **Prize:** Mentorship + Global Recognition | **Deadline:** Jul 31, 2025
- **Why you:** Great for portfolio building; Google provides Firebase + Cloud credits
- **Tip:** Pick SDG Goal 3 (Health) or Goal 4 (Education) — highest competition success rates
"""

# ═══════════════════════════════════════════════════════════════════════════════
# AGENT FUNCTIONS
# ═══════════════════════════════════════════════════════════════════════════════

def recommendation_agent(student_skills: str, student_interests: str, hackathons: list) -> str:
    hackathon_list = "\n".join([
        f"- {h['name']} | Domain: {h.get('domain','')} | Skills: {h.get('skills_required','')} | Prize: {h.get('prize','')} | Deadline: {h['deadline']}"
        for h in hackathons
    ])
    prompt = f"""You are a hackathon recommendation expert. Recommend the best hackathons for this student.

Student Skills: {student_skills}
Student Interests: {student_interests}

Available Hackathons:
{hackathon_list}

Give top 3-5 recommendations with:
- Skill match percentage
- Why it suits this student
- Specific winning tips
Format with emojis and clear sections."""
    return call_gemini(prompt, mock_recommendations())

def idea_generation_agent(domain: str, skills: str) -> str:
    prompt = f"""You are a creative hackathon idea generator. Generate exactly 5 innovative project ideas.

Domain: {domain}
Student Skills: {skills}

For EACH idea provide:
**Idea N: [Name]**
- **Problem Statement:** specific real-world problem
- **Solution Overview:** how it solves the problem
- **Tech Stack:** specific technologies to use
- **Innovation Factor:** what makes it unique
- **Real-World Impact:** measurable impact

Make ideas genuinely innovative and buildable in a 48-72 hour hackathon."""
    return call_gemini(prompt, mock_ideas_response())

def team_formation_agent(student_skills: str, student_interests: str, all_students: list) -> str:
    students_info = "\n".join([
        f"- {s['student_id']}: {s['name']} | Skills: {s.get('skills','')} | Interests: {s.get('interests','')}"
        for s in all_students[:8]
    ])
    prompt = f"""You are a hackathon team formation expert. Form the optimal 4-person team.

Current Student Skills: {student_skills}
Current Student Interests: {student_interests}

Available Students:
{students_info}

Assign roles: Team Lead, Backend Developer, ML/AI Engineer, Frontend Developer.
For each member explain: why chosen, primary responsibility, complementary skills.
Also give a Team Synergy Score (0-100) and 3-step success strategy."""
    return call_gemini(prompt, mock_team_response())

def roadmap_agent(hackathon_name: str, domain: str, skills: str, duration_weeks: int = 4) -> str:
    prompt = f"""You are a hackathon preparation coach. Create a detailed {duration_weeks}-week roadmap.

Hackathon: {hackathon_name}
Domain: {domain}
Student Skills: {skills}

For each week provide:
- Daily task breakdown
- Week milestone
- Skills to learn
- Specific resources (courses, docs, tutorials)
- Potential challenges and how to overcome them

Make it actionable and focused on winning."""
    return call_gemini(prompt, mock_roadmap_response())

def analytics_agent(participations: list) -> dict:
    """Compute analytics from participation data."""
    total = len(participations)
    if total == 0:
        return {
            "total": 0, "wins": 0, "success_rate": 0.0,
            "in_progress": 0, "submitted": 0, "registered": 0, "lost": 0, "won": 0
        }
    wins = sum(1 for p in participations
               if p.get("result", "").lower() in ["winner", "runner-up", "top 10", "won"])
    in_progress = sum(1 for p in participations if p.get("status") == "In Progress")
    submitted   = sum(1 for p in participations if p.get("status") == "Submitted")
    lost        = sum(1 for p in participations if p.get("result", "").lower() in ["participant", "lost"])
    registered  = sum(1 for p in participations if p.get("status") == "Registered")
    return {
        "total": total,
        "wins": wins,
        "success_rate": round((wins / total) * 100, 1),
        "in_progress": in_progress,
        "submitted": submitted,
        "registered": registered,
        "lost": lost,
        "won": wins
    }

def chat_agent(message: str, user_context: dict, chat_history: list = []) -> str:
    """Intent-routing chat agent."""
    msg_lower = message.lower()

    # Simple local intent detection (no API call needed)
    if any(w in msg_lower for w in ["idea", "project", "build", "create", "innovate"]):
        intent = "idea"
    elif any(w in msg_lower for w in ["team", "member", "partner", "group", "find people"]):
        intent = "team"
    elif any(w in msg_lower for w in ["roadmap", "plan", "prepare", "week", "schedule", "study"]):
        intent = "roadmap"
    elif any(w in msg_lower for w in ["recommend", "suggest", "which hackathon", "what hackathon", "best hackathon"]):
        intent = "recommend"
    elif any(w in msg_lower for w in ["analytic", "performance", "success", "rate", "stat", "improve"]):
        intent = "analytics"
    else:
        intent = "general"

    context = (
        f"You are HackTrack AI, an expert hackathon mentor for engineering students.\n"
        f"Student: {user_context.get('name', 'Student')}\n"
        f"Department: {user_context.get('department', 'CSE')}\n"
        f"Skills: {user_context.get('skills', '')}\n"
        f"Interests: {user_context.get('interests', '')}\n\n"
    )

    if intent == "idea":
        prompt = context + f"The student wants hackathon project ideas.\nMessage: {message}\nProvide 2-3 specific, creative ideas matching their skills. Be concise."
        fallback = mock_ideas_response()
    elif intent == "team":
        prompt = context + f"The student wants team formation advice.\nMessage: {message}\nAdvise on ideal team composition and how to find the right teammates."
        fallback = mock_team_response()
    elif intent == "roadmap":
        prompt = context + f"The student wants a preparation roadmap.\nMessage: {message}\nGive a structured plan with specific steps they can start today."
        fallback = mock_roadmap_response()
    elif intent == "recommend":
        prompt = context + f"The student wants hackathon recommendations.\nMessage: {message}\nRecommend 3 hackathons that match their profile with clear reasoning."
        fallback = mock_recommendations()
    else:
        prompt = context + f"Message: {message}\nRespond as a helpful hackathon mentor. Be encouraging and specific. Keep it concise (2-3 paragraphs)."
        fallback = generate_mock_response(message)

    return call_gemini(prompt, fallback)
