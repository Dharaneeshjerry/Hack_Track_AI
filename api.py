from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from database import (
    init_db, authenticate_student, authenticate_faculty, authenticate_hod,
    get_all_hackathons, get_student_participations, register_hackathon,
    update_participation_status, save_idea, get_student_ideas,
    get_all_students, get_all_participations, get_department_analytics
)
from agents import (
    recommendation_agent, idea_generation_agent, team_formation_agent,
    roadmap_agent, analytics_agent, chat_agent
)

app = FastAPI(
    title="HackTrack AI API",
    description="Hackathon Assistance & Tracking AI Agent Backend",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

init_db()

# ── Schemas ───────────────────────────────────────────────────────────────────

class LoginRequest(BaseModel):
    user_id: str
    password: str
    role: str  # student, faculty, hod

class RegisterHackathonRequest(BaseModel):
    student_id: str
    hackathon_id: str
    team_name: str
    role: str

class IdeaRequest(BaseModel):
    student_id: str
    domain: str
    skills: Optional[str] = ""

class ChatRequest(BaseModel):
    message: str
    user_context: dict
    chat_history: Optional[list] = []

class RoadmapRequest(BaseModel):
    hackathon_name: str
    domain: str
    skills: str
    weeks: Optional[int] = 4

class TeamRequest(BaseModel):
    student_skills: str
    student_interests: str

class UpdateStatusRequest(BaseModel):
    participation_id: int
    status: str
    result: Optional[str] = None

# ── Routes ────────────────────────────────────────────────────────────────────

@app.get("/")
def root():
    return {"message": "HackTrack AI API is running!", "version": "1.0.0"}

@app.post("/login")
def login(req: LoginRequest):
    role = req.role.lower()
    if role == "student":
        user = authenticate_student(req.user_id, req.password)
    elif role == "faculty":
        user = authenticate_faculty(req.user_id, req.password)
    elif role == "hod":
        user = authenticate_hod(req.user_id, req.password)
    else:
        raise HTTPException(status_code=400, detail="Invalid role")
    
    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    
    # Remove password from response
    user.pop("password", None)
    return {"success": True, "user": user, "role": role}

@app.get("/hackathons")
def list_hackathons():
    return get_all_hackathons()

@app.post("/register_hackathon")
def api_register_hackathon(req: RegisterHackathonRequest):
    success, msg = register_hackathon(req.student_id, req.hackathon_id, req.team_name, req.role)
    if not success:
        raise HTTPException(status_code=400, detail=msg)
    return {"success": True, "message": msg}

@app.get("/track_progress/{student_id}")
def track_progress(student_id: str):
    participations = get_student_participations(student_id)
    stats = analytics_agent(participations)
    return {"participations": participations, "stats": stats}

@app.put("/update_status")
def api_update_status(req: UpdateStatusRequest):
    update_participation_status(req.participation_id, req.status, req.result)
    return {"success": True}

@app.post("/generate_idea")
def api_generate_idea(req: IdeaRequest):
    ideas = idea_generation_agent(req.domain, req.skills)
    if req.student_id:
        save_idea(req.student_id, req.domain, ideas)
    return {"ideas": ideas}

@app.get("/recommend_hackathons/{student_id}")
def api_recommend_hackathons(student_id: str):
    from database import get_connection
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT * FROM students WHERE student_id=?", (student_id,))
    row = c.fetchone()
    conn.close()
    
    if not row:
        raise HTTPException(status_code=404, detail="Student not found")
    
    student = dict(row)
    hackathons = get_all_hackathons()
    recommendations = recommendation_agent(student.get("skills",""), student.get("interests",""), hackathons)
    return {"recommendations": recommendations}

@app.post("/generate_team")
def api_generate_team(req: TeamRequest):
    all_students = get_all_students()
    team = team_formation_agent(req.student_skills, req.student_interests, all_students)
    return {"team": team}

@app.post("/generate_roadmap")
def api_generate_roadmap(req: RoadmapRequest):
    roadmap = roadmap_agent(req.hackathon_name, req.domain, req.skills, req.weeks)
    return {"roadmap": roadmap}

@app.post("/chat")
def api_chat(req: ChatRequest):
    response = chat_agent(req.message, req.user_context, req.chat_history)
    return {"response": response}

@app.get("/analytics")
def api_analytics():
    all_p = get_all_participations()
    stats = analytics_agent(all_p)
    
    dept_stats = {}
    for p in all_p:
        dept = p.get("department", "Unknown")
        if dept not in dept_stats:
            dept_stats[dept] = {"total": 0, "wins": 0}
        dept_stats[dept]["total"] += 1
        if p.get("result","").lower() in ["winner","runner-up","top 10"]:
            dept_stats[dept]["wins"] += 1
    
    return {"overall": stats, "by_department": dept_stats}

@app.get("/student_ideas/{student_id}")
def api_student_ideas(student_id: str):
    return get_student_ideas(student_id)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("api:app", host="0.0.0.0", port=8000, reload=True)
