import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import sys
import os

# Add current dir to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from database import (
    init_db, authenticate_student, authenticate_faculty, authenticate_hod,
    get_all_hackathons, get_student_participations, register_hackathon,
    update_participation_status, save_idea, get_student_ideas,
    get_all_students, get_all_participations, get_department_analytics,
    register_new_student, faculty_add_student, delete_student,
    update_student_profile, get_students_by_department, generate_student_id,
    authenticate_admin, add_faculty, add_hod, get_all_faculty, get_all_hods,
    delete_faculty, delete_hod, generate_faculty_id, generate_hod_id
)
from agents import (
    recommendation_agent, idea_generation_agent, team_formation_agent,
    roadmap_agent, analytics_agent, chat_agent
)

# ─── Page Config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="HackTrack AI",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─── CSS Styling ──────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=DM+Sans:wght@300;400;500;600;700&display=swap');

:root {
    --bg: #0a0e1a;
    --bg2: #111827;
    --bg3: #1a2236;
    --accent: #00d4ff;
    --accent2: #7c3aed;
    --accent3: #10b981;
    --danger: #ef4444;
    --warn: #f59e0b;
    --text: #e2e8f0;
    --muted: #64748b;
    --border: #1e293b;
    --card: #111827;
}

* { box-sizing: border-box; }

.stApp {
    background: var(--bg) !important;
    font-family: 'DM Sans', sans-serif !important;
    color: var(--text) !important;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0d1117 0%, #111827 100%) !important;
    border-right: 1px solid var(--border) !important;
}

section[data-testid="stSidebar"] .stSelectbox label,
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] .stMarkdown {
    color: var(--text) !important;
}

/* Hide Streamlit branding */
#MainMenu, footer, header { visibility: hidden; }

/* Buttons */
.stButton > button {
    background: linear-gradient(135deg, var(--accent), var(--accent2)) !important;
    color: #000 !important;
    font-weight: 700 !important;
    font-family: 'DM Sans', sans-serif !important;
    border: none !important;
    border-radius: 8px !important;
    padding: 0.5rem 1.5rem !important;
    letter-spacing: 0.5px !important;
    transition: all 0.2s !important;
}

.stButton > button:hover {
    opacity: 0.85 !important;
    transform: translateY(-1px) !important;
}

/* Inputs */
.stTextInput input, .stSelectbox select, .stTextArea textarea {
    background: var(--bg3) !important;
    border: 1px solid var(--border) !important;
    color: var(--text) !important;
    border-radius: 8px !important;
    font-family: 'DM Sans', sans-serif !important;
}

.stTextInput input:focus, .stTextArea textarea:focus {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 2px rgba(0, 212, 255, 0.2) !important;
}

/* Metrics */
[data-testid="stMetric"] {
    background: var(--card) !important;
    border: 1px solid var(--border) !important;
    border-radius: 12px !important;
    padding: 1.25rem !important;
}

[data-testid="stMetricLabel"] {
    color: var(--muted) !important;
    font-size: 0.8rem !important;
    text-transform: uppercase !important;
    letter-spacing: 0.1em !important;
}

[data-testid="stMetricValue"] {
    color: var(--accent) !important;
    font-family: 'Space Mono', monospace !important;
    font-size: 2rem !important;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    background: var(--bg2) !important;
    border-radius: 12px !important;
    padding: 4px !important;
    gap: 4px !important;
}

.stTabs [data-baseweb="tab"] {
    color: var(--muted) !important;
    font-weight: 600 !important;
    border-radius: 8px !important;
    font-family: 'DM Sans', sans-serif !important;
}

.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, var(--accent), var(--accent2)) !important;
    color: #000 !important;
}

/* Cards */
.hacktrack-card {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 1.5rem;
    margin: 0.75rem 0;
    transition: all 0.2s;
}

.hacktrack-card:hover {
    border-color: var(--accent);
    box-shadow: 0 4px 24px rgba(0,212,255,0.08);
}

.hero-header {
    background: linear-gradient(135deg, #0d1117 0%, #1a2236 50%, #0d1117 100%);
    border: 1px solid var(--border);
    border-radius: 20px;
    padding: 2.5rem 3rem;
    margin-bottom: 2rem;
    position: relative;
    overflow: hidden;
}

.hero-header::before {
    content: '';
    position: absolute;
    top: -50%;
    left: -50%;
    width: 200%;
    height: 200%;
    background: radial-gradient(ellipse at 30% 50%, rgba(0,212,255,0.05) 0%, transparent 60%),
                radial-gradient(ellipse at 70% 50%, rgba(124,58,237,0.05) 0%, transparent 60%);
    pointer-events: none;
}

.hero-title {
    font-family: 'Space Mono', monospace;
    font-size: 2.5rem;
    font-weight: 700;
    background: linear-gradient(135deg, #00d4ff, #7c3aed, #10b981);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin: 0;
    line-height: 1.2;
}

.hero-sub {
    color: var(--muted);
    font-size: 1rem;
    margin-top: 0.5rem;
    font-weight: 400;
}

.stat-badge {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: rgba(0,212,255,0.1);
    border: 1px solid rgba(0,212,255,0.2);
    border-radius: 100px;
    padding: 4px 12px;
    font-size: 0.8rem;
    color: var(--accent);
    font-weight: 600;
}

.status-badge {
    display: inline-block;
    padding: 3px 10px;
    border-radius: 100px;
    font-size: 0.75rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.05em;
}

.status-won { background: rgba(16,185,129,0.15); color: #10b981; }
.status-progress { background: rgba(0,212,255,0.15); color: #00d4ff; }
.status-submitted { background: rgba(245,158,11,0.15); color: #f59e0b; }
.status-registered { background: rgba(124,58,237,0.15); color: #a78bfa; }
.status-lost { background: rgba(239,68,68,0.15); color: #ef4444; }

.ai-output {
    background: linear-gradient(135deg, var(--bg2), var(--bg3));
    border: 1px solid rgba(0,212,255,0.2);
    border-radius: 16px;
    padding: 1.5rem;
    margin-top: 1rem;
    font-family: 'DM Sans', sans-serif;
    line-height: 1.7;
    color: var(--text);
}

.login-container {
    max-width: 420px;
    margin: 3rem auto;
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 24px;
    padding: 2.5rem;
}

.section-title {
    font-family: 'Space Mono', monospace;
    font-size: 1.1rem;
    color: var(--accent);
    text-transform: uppercase;
    letter-spacing: 0.1em;
    margin-bottom: 1rem;
    padding-bottom: 0.5rem;
    border-bottom: 1px solid var(--border);
}

.chat-msg-user {
    background: rgba(124,58,237,0.15);
    border: 1px solid rgba(124,58,237,0.2);
    border-radius: 12px 12px 2px 12px;
    padding: 0.75rem 1rem;
    margin: 0.5rem 0;
    text-align: right;
    color: var(--text);
}

.chat-msg-ai {
    background: var(--bg3);
    border: 1px solid var(--border);
    border-radius: 12px 12px 12px 2px;
    padding: 0.75rem 1rem;
    margin: 0.5rem 0;
    color: var(--text);
}

.hackathon-card {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 1.25rem 1.5rem;
    margin: 0.5rem 0;
    transition: all 0.2s;
}

.hackathon-card:hover {
    border-color: var(--accent2);
    transform: translateY(-2px);
}

.progress-bar-container {
    background: var(--bg3);
    border-radius: 100px;
    height: 6px;
    overflow: hidden;
    margin: 4px 0;
}

.progress-bar-fill {
    height: 100%;
    border-radius: 100px;
    background: linear-gradient(90deg, var(--accent), var(--accent2));
}

/* DataFrames */
.stDataFrame {
    background: var(--card) !important;
}

/* Expanders */
.streamlit-expanderHeader {
    background: var(--bg2) !important;
    color: var(--text) !important;
    border-radius: 8px !important;
}

/* Alert boxes */
.stAlert {
    border-radius: 12px !important;
}

div[data-testid="stHorizontalBlock"] > div {
    gap: 0 !important;
}
</style>
""", unsafe_allow_html=True)

# ─── Initialize DB ─────────────────────────────────────────────────────────────
init_db()

# ─── Session State ─────────────────────────────────────────────────────────────
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.user_type = None
    st.session_state.user_data = None
    st.session_state.chat_history = []

# ─── Helper Functions ──────────────────────────────────────────────────────────
def get_status_class(status):
    mapping = {
        "Won": "won", "In Progress": "progress", "Submitted": "submitted",
        "Registered": "registered", "Lost": "lost",
        "Winner": "won", "Runner-up": "progress", "Pending": "registered",
        "Participant": "lost"
    }
    return mapping.get(status, "registered")

def render_hackathon_card(h, show_register=False, student_id=None, participated=False):
    domain_colors = {
        "Healthcare": "#10b981", "FinTech": "#f59e0b", "EdTech": "#7c3aed",
        "GovTech": "#00d4ff", "Security": "#ef4444", "General": "#64748b",
        "Sustainability": "#10b981", "ClimaTech": "#10b981"
    }
    color = domain_colors.get(h.get("domain", "General"), "#64748b")
    
    st.markdown(f"""
    <div class="hackathon-card">
        <div style="display:flex; justify-content:space-between; align-items:flex-start;">
            <div>
                <span style="color:{color}; font-size:0.72rem; font-weight:700; text-transform:uppercase; letter-spacing:0.08em;">{h.get('domain','')}</span>
                <h4 style="margin:4px 0 8px; color:#e2e8f0; font-size:1.05rem;">{h['name']}</h4>
                <p style="color:#64748b; font-size:0.85rem; margin:0 0 8px;">{h.get('description','')[:100]}...</p>
            </div>
            <div style="text-align:right; min-width:120px;">
                <div style="color:#10b981; font-weight:700; font-size:0.9rem;">{h.get('prize','')}</div>
                <div style="color:#64748b; font-size:0.78rem;">{h.get('mode','Online')}</div>
            </div>
        </div>
        <div style="display:flex; gap:12px; flex-wrap:wrap; margin-top:8px;">
            <span class="stat-badge">📅 {h['deadline']}</span>
            <span class="stat-badge">🏢 {h.get('organizer','')}</span>
        </div>
        <div style="margin-top:8px; color:#64748b; font-size:0.8rem;">
            <strong>Skills:</strong> {h.get('skills_required','')}
        </div>
    </div>
    """, unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
# LOGIN PAGE
# ═══════════════════════════════════════════════════════════════════════════════
def show_login():
    # ── Top hero ──────────────────────────────────────────────────────────────
    st.markdown("""
    <div style="text-align:center; padding: 2.5rem 0 1rem;">
        <div style="font-family:'Space Mono',monospace; font-size:3rem; font-weight:700;
             background:linear-gradient(135deg,#00d4ff,#7c3aed,#10b981);
             -webkit-background-clip:text; -webkit-text-fill-color:transparent; background-clip:text;">
            ⚡ HackTrack AI
        </div>
        <p style="color:#64748b; font-size:1rem; margin-top:6px;">
            Hackathon Assistance &amp; Tracking AI Agent
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 1.3, 1])
    with col2:
        # Toggle between Login and Register
        if "auth_mode" not in st.session_state:
            st.session_state.auth_mode = "login"

        tab_login, tab_register = st.tabs(["🔐 Sign In", "📝 New Student Register"])

        # ── LOGIN TAB ──────────────────────────────────────────────────────
        with tab_login:
            st.markdown("<br>", unsafe_allow_html=True)
            role = st.selectbox("Login As", ["Student", "Faculty", "HOD", "Super Admin"], key="login_role")

            if role == "Student":
                user_id = st.text_input("Student ID", placeholder="e.g. S001", key="login_id")
                st.caption("Demo: S001 to S005 / student123")
            elif role == "Faculty":
                user_id = st.text_input("Faculty ID", placeholder="e.g. F001", key="login_id")
                st.caption("Demo: F001 / faculty123")
            elif role == "HOD":
                user_id = st.text_input("HOD ID", placeholder="e.g. H001", key="login_id")
                st.caption("Demo: H001 / hod123")
            else:
                user_id = st.text_input("Admin ID", placeholder="ADMIN", key="login_id")
                st.caption("Default: ADMIN / admin@123")

            password = st.text_input("Password", type="password", key="login_pw")

            if st.button("→ Sign In", use_container_width=True, key="btn_signin"):
                if not user_id or not password:
                    st.error("Please enter your ID and password.")
                else:
                    if role == "Student":
                        user = authenticate_student(user_id.strip(), password)
                    elif role == "Faculty":
                        user = authenticate_faculty(user_id.strip(), password)
                    elif role == "HOD":
                        user = authenticate_hod(user_id.strip(), password)
                    else:
                        user = authenticate_admin(user_id.strip(), password)

                    if user:
                        st.session_state.logged_in = True
                        st.session_state.user_type = role
                        st.session_state.user_data = user
                        st.session_state.chat_history = []
                        st.success(f"✅ Welcome, {user['name']}!")
                        st.rerun()
                    else:
                        st.error("❌ Invalid credentials. Please try again.")

        # ── REGISTER TAB ──────────────────────────────────────────────────
        with tab_register:
            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown("""
            <div style="background:rgba(0,212,255,0.07); border:1px solid rgba(0,212,255,0.2);
                 border-radius:12px; padding:0.75rem 1rem; margin-bottom:1rem; font-size:0.85rem; color:#00d4ff;">
                🤖 Your Student ID will be auto-generated (e.g. S006, S007...)
            </div>
            """, unsafe_allow_html=True)

            DEPARTMENTS   = ["CSE", "ECE", "IT", "Mechanical", "Civil", "EEE", "AIDS", "AIML"]
            YEARS         = ["1st Year", "2nd Year", "3rd Year", "4th Year"]
            SKILLS_LIST   = ["Python", "Java", "C++", "JavaScript", "React", "Node.js", "Flutter",
                             "Machine Learning", "Deep Learning", "Data Science", "IoT", "Blockchain",
                             "Cybersecurity", "Cloud (AWS/GCP)", "SQL", "MongoDB", "Embedded Systems",
                             "Computer Vision", "NLP", "Web Development", "Mobile Development"]
            INTERESTS_LIST = ["AI / Machine Learning", "Web Development", "Mobile Apps", "IoT / Hardware",
                              "Cybersecurity", "Blockchain / Web3", "Data Analytics", "Healthcare Tech",
                              "FinTech", "EdTech", "Smart Cities", "Agriculture Tech",
                              "Gaming", "Sustainability / ClimaTech", "Robotics"]

            r_name  = st.text_input("Full Name *", placeholder="e.g. Dharani Priya", key="reg_name")
            r_email = st.text_input("Email", placeholder="you@college.edu", key="reg_email")

            rc1, rc2 = st.columns(2)
            with rc1:
                r_dept = st.selectbox("Department *", DEPARTMENTS, key="reg_dept")
            with rc2:
                r_year = st.selectbox("Year *", YEARS, index=1, key="reg_year")

            r_skills = st.multiselect("Your Skills *", SKILLS_LIST, key="reg_skills",
                                      placeholder="Select all that apply...")
            r_interests = st.multiselect("Your Interests *", INTERESTS_LIST, key="reg_interests",
                                         placeholder="Select your domains of interest...")

            rp1, rp2 = st.columns(2)
            with rp1:
                r_pw  = st.text_input("Password *", type="password", key="reg_pw",
                                      placeholder="Min 6 characters")
            with rp2:
                r_pw2 = st.text_input("Confirm Password *", type="password", key="reg_pw2",
                                      placeholder="Re-enter password")

            # Preview auto-generated ID
            next_id = generate_student_id()
            st.markdown(f"""
            <div style="background:rgba(16,185,129,0.08); border:1px solid rgba(16,185,129,0.2);
                 border-radius:8px; padding:8px 14px; font-size:0.85rem; color:#10b981; margin:6px 0;">
                ✦ Your Student ID will be: <strong>{next_id}</strong>
            </div>
            """, unsafe_allow_html=True)

            if st.button("🚀 Create My Account", use_container_width=True, key="btn_register"):
                # Validation
                errors = []
                if not r_name.strip():
                    errors.append("Name is required.")
                if not r_skills:
                    errors.append("Please select at least one skill.")
                if not r_interests:
                    errors.append("Please select at least one interest.")
                if not r_pw:
                    errors.append("Password is required.")
                elif len(r_pw) < 6:
                    errors.append("Password must be at least 6 characters.")
                elif r_pw != r_pw2:
                    errors.append("Passwords do not match.")

                if errors:
                    for e in errors:
                        st.error(e)
                else:
                    skills_str    = ", ".join(r_skills)
                    interests_str = ", ".join(r_interests)
                    success, result = register_new_student(
                        r_name, r_dept, r_year, r_email,
                        skills_str, interests_str, r_pw
                    )
                    if success:
                        st.balloons()
                        st.success(f"🎉 Account created! Your Student ID is **{result}**")
                        st.info(f"👉 Go to **Sign In** tab → enter **{result}** and your password to login.")
                    else:
                        st.error(f"Registration failed: {result}")

        # ── Demo accounts reminder ─────────────────────────────────────────
        st.markdown("""
        <div style="text-align:center; margin-top:1.5rem; color:#475569; font-size:0.8rem;">
            Student: S001–S005 / student123 &nbsp;|&nbsp; Faculty: F001 / faculty123<br>
            HOD: H001 / hod123 &nbsp;|&nbsp; <strong style="color:#f59e0b;">Super Admin: ADMIN / admin@123</strong>
        </div>
        """, unsafe_allow_html=True)


def show_student_dashboard():
    user = st.session_state.user_data
    participations = get_student_participations(user["student_id"])
    stats = analytics_agent(participations)
    hackathons = get_all_hackathons()

    # Sidebar
    with st.sidebar:
        st.markdown(f"""
        <div style="padding:1rem 0.5rem; border-bottom:1px solid #1e293b; margin-bottom:1rem;">
            <div style="font-size:0.75rem; color:#64748b; text-transform:uppercase; letter-spacing:0.1em;">Student</div>
            <div style="font-size:1.1rem; font-weight:700; color:#e2e8f0;">{user['name']}</div>
            <div style="font-size:0.82rem; color:#00d4ff;">{user['department']} · {user.get('year','')}</div>
        </div>
        """, unsafe_allow_html=True)
        
        nav = st.radio("Navigation", [
            "🏠 Home", "🏆 Hackathons", "💡 Idea Generation",
            "👥 Team Formation", "🗺️ Roadmap", "📊 Progress",
            "💾 Saved Ideas", "🤖 AI Chat"
        ], key="student_nav")
        
        st.markdown("---")
        if st.button("← Logout", use_container_width=True):
            st.session_state.logged_in = False
            st.session_state.user_data = None
            st.rerun()
        
        # API Key input
        st.markdown("---")
        st.markdown('<p style="font-size:0.75rem; color:#64748b;">GEMINI API KEY (Optional)</p>', unsafe_allow_html=True)
        api_key = st.text_input("", type="password", key="api_key_input", placeholder="AIza...")
        if api_key:
            os.environ["GEMINI_API_KEY"] = api_key
            st.success("✓ API Key set")

    # ── HOME ──────────────────────────────────────────────────────────────────
    if nav == "🏠 Home":
        st.markdown(f"""
        <div class="hero-header">
            <div class="hero-title">⚡ Welcome back, {user['name'].split()[0]}!</div>
            <div class="hero-sub">Your hackathon command center · {user['department']} Department</div>
            <div style="margin-top:1rem; display:flex; gap:12px; flex-wrap:wrap;">
                <span class="stat-badge">🎓 {user.get('year','3rd Year')}</span>
                <span class="stat-badge">🛠️ {user.get('skills','').split(',')[0] if user.get('skills') else 'Add skills'}</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        c1, c2, c3, c4 = st.columns(4)
        with c1:
            st.metric("🏆 Hackathons Joined", stats["total"])
        with c2:
            st.metric("🥇 Wins & Podiums", stats["wins"])
        with c3:
            st.metric("📈 Success Rate", f"{stats['success_rate']}%")
        with c4:
            st.metric("🔄 Active Now", stats["in_progress"])
        
        st.markdown("---")
        
        col1, col2 = st.columns([3, 2])
        with col1:
            st.markdown('<div class="section-title">📋 Recent Activity</div>', unsafe_allow_html=True)
            if participations:
                for p in participations[:5]:
                    sc = get_status_class(p["result"] if p["result"] != "Pending" else p["status"])
                    st.markdown(f"""
                    <div class="hacktrack-card" style="padding:1rem; display:flex; justify-content:space-between; align-items:center;">
                        <div>
                            <div style="font-weight:600; color:#e2e8f0;">{p['hackathon_name']}</div>
                            <div style="font-size:0.8rem; color:#64748b;">{p['team_name']} · {p['role']}</div>
                        </div>
                        <span class="status-badge status-{sc}">{p['status']}</span>
                    </div>
                    """, unsafe_allow_html=True)
            else:
                st.info("No hackathons yet. Go register for one!")
        
        with col2:
            st.markdown('<div class="section-title">🎯 Your Skills</div>', unsafe_allow_html=True)
            skills_list = user.get("skills", "").split(",")
            for skill in skills_list:
                if skill.strip():
                    st.markdown(f"""
                    <div style="background:rgba(0,212,255,0.08); border:1px solid rgba(0,212,255,0.15); 
                         border-radius:8px; padding:6px 12px; margin:4px 0; color:#00d4ff; font-size:0.85rem;">
                        ✦ {skill.strip()}
                    </div>
                    """, unsafe_allow_html=True)
            
            st.markdown('<div class="section-title" style="margin-top:1rem;">💜 Interests</div>', unsafe_allow_html=True)
            interests_list = user.get("interests", "").split(",")
            for interest in interests_list:
                if interest.strip():
                    st.markdown(f"""
                    <div style="background:rgba(124,58,237,0.08); border:1px solid rgba(124,58,237,0.15); 
                         border-radius:8px; padding:6px 12px; margin:4px 0; color:#a78bfa; font-size:0.85rem;">
                        ◈ {interest.strip()}
                    </div>
                    """, unsafe_allow_html=True)

            # ── Edit Profile ──────────────────────────────────────────────
            st.markdown("<br>", unsafe_allow_html=True)
            with st.expander("✏️ Edit My Profile"):
                SKILLS_LIST_P = ["Python", "Java", "C++", "JavaScript", "React", "Node.js", "Flutter",
                                 "Machine Learning", "Deep Learning", "Data Science", "IoT", "Blockchain",
                                 "Cybersecurity", "Cloud (AWS/GCP)", "SQL", "MongoDB", "Embedded Systems",
                                 "Computer Vision", "NLP", "Web Development", "Mobile Development"]
                INTERESTS_LIST_P = ["AI / Machine Learning", "Web Development", "Mobile Apps", "IoT / Hardware",
                                    "Cybersecurity", "Blockchain / Web3", "Data Analytics", "Healthcare Tech",
                                    "FinTech", "EdTech", "Smart Cities", "Agriculture Tech",
                                    "Gaming", "Sustainability / ClimaTech", "Robotics"]
                YEARS_P = ["1st Year", "2nd Year", "3rd Year", "4th Year"]
                cur_skills = [s.strip() for s in user.get("skills","").split(",") if s.strip()]
                cur_interests = [i.strip() for i in user.get("interests","").split(",") if i.strip()]
                new_skills     = st.multiselect("Update Skills", SKILLS_LIST_P, default=[s for s in cur_skills if s in SKILLS_LIST_P], key="edit_skills")
                new_interests  = st.multiselect("Update Interests", INTERESTS_LIST_P, default=[i for i in cur_interests if i in INTERESTS_LIST_P], key="edit_interests")
                new_year       = st.selectbox("Year", YEARS_P, index=YEARS_P.index(user.get("year","2nd Year")) if user.get("year","2nd Year") in YEARS_P else 1, key="edit_year")
                new_email      = st.text_input("Email", value=user.get("email",""), key="edit_email")
                if st.button("💾 Save Profile", key="save_profile"):
                    update_student_profile(user["student_id"], ", ".join(new_skills), ", ".join(new_interests), new_year, new_email)
                    st.session_state.user_data["skills"]    = ", ".join(new_skills)
                    st.session_state.user_data["interests"] = ", ".join(new_interests)
                    st.session_state.user_data["year"]      = new_year
                    st.session_state.user_data["email"]     = new_email
                    st.success("✅ Profile updated!")
                    st.rerun()

    # ── HACKATHONS ─────────────────────────────────────────────────────────────
    elif nav == "🏆 Hackathons":
        st.markdown('<div class="hero-title" style="font-size:1.8rem; margin-bottom:1.5rem;">🏆 Hackathons</div>', unsafe_allow_html=True)
        
        tab1, tab2 = st.tabs(["🌐 Discover", "📋 My Registrations"])
        
        with tab1:
            # Filter
            col1, col2 = st.columns([3, 1])
            with col2:
                domain_filter = st.selectbox("Filter by Domain", ["All"] + list(set(h.get("domain","") for h in hackathons)))
            
            filtered = hackathons if domain_filter == "All" else [h for h in hackathons if h.get("domain") == domain_filter]
            
            registered_ids = {p["hackathon_id"] for p in participations}
            
            for h in filtered:
                with st.container():
                    render_hackathon_card(h, student_id=user["student_id"])
                    
                    if h["hackathon_id"] not in registered_ids:
                        with st.expander("🚀 Register for this hackathon"):
                            col1, col2 = st.columns(2)
                            with col1:
                                team_name = st.text_input("Team Name", key=f"team_{h['hackathon_id']}", placeholder="e.g. InnovatorsAI")
                            with col2:
                                role = st.selectbox("Your Role", ["Team Lead", "Backend Developer", "ML Engineer", "Frontend Developer", "Data Analyst", "Full Stack Developer"], key=f"role_{h['hackathon_id']}")
                            
                            if st.button(f"Register Now", key=f"reg_{h['hackathon_id']}"):
                                if team_name:
                                    success, msg = register_hackathon(user["student_id"], h["hackathon_id"], team_name, role)
                                    if success:
                                        st.success(f"✅ {msg}")
                                        st.rerun()
                                    else:
                                        st.warning(msg)
                                else:
                                    st.error("Enter a team name!")
                    else:
                        st.markdown('<span class="status-badge status-registered">✓ REGISTERED</span>', unsafe_allow_html=True)
        
        with tab2:
            if not participations:
                st.info("You haven't registered for any hackathons yet.")
            else:
                for p in participations:
                    sc = get_status_class(p["status"])
                    col1, col2, col3 = st.columns([3, 2, 1])
                    with col1:
                        st.markdown(f"""
                        <div style="padding:0.5rem 0;">
                            <div style="font-weight:700; color:#e2e8f0;">{p['hackathon_name']}</div>
                            <div style="font-size:0.82rem; color:#64748b;">Team: {p['team_name']} · Role: {p['role']}</div>
                            <div style="font-size:0.78rem; color:#64748b;">Prize: {p.get('prize','')} · Domain: {p.get('domain','')}</div>
                        </div>
                        """, unsafe_allow_html=True)
                    with col2:
                        new_status = st.selectbox("", ["Registered", "In Progress", "Submitted", "Won", "Lost"], 
                                                   index=["Registered", "In Progress", "Submitted", "Won", "Lost"].index(p["status"]) if p["status"] in ["Registered", "In Progress", "Submitted", "Won", "Lost"] else 0,
                                                   key=f"status_{p['participation_id']}")
                    with col3:
                        if st.button("Update", key=f"upd_{p['participation_id']}"):
                            result_map = {"Won": "Winner", "Lost": "Participant"}
                            update_participation_status(p["participation_id"], new_status, result_map.get(new_status))
                            st.success("Updated!")
                            st.rerun()
                    st.divider()

    # ── IDEA GENERATION ────────────────────────────────────────────────────────
    elif nav == "💡 Idea Generation":
        st.markdown('<div class="hero-title" style="font-size:1.8rem; margin-bottom:0.5rem;">💡 AI Idea Generator</div>', unsafe_allow_html=True)
        st.markdown('<p style="color:#64748b;">Generate 5 innovative, hackathon-winning project ideas tailored to your profile.</p>', unsafe_allow_html=True)
        
        col1, col2 = st.columns([2, 1])
        with col1:
            domain = st.text_input("Enter Domain", placeholder="e.g. Healthcare AI, Smart Cities, FinTech, EdTech...", value="Healthcare AI")
        with col2:
            custom_skills = st.text_input("Override Skills (optional)", placeholder=user.get("skills",""), value=user.get("skills",""))
        
        if st.button("⚡ Generate 5 Ideas", use_container_width=True):
            with st.spinner("🤖 AI is generating innovative ideas..."):
                ideas = idea_generation_agent(domain, custom_skills or user.get("skills", ""))
                st.session_state["generated_ideas"] = ideas
                st.session_state["ideas_domain"] = domain
        
        if "generated_ideas" in st.session_state:
            st.markdown('<div class="ai-output">', unsafe_allow_html=True)
            st.markdown(st.session_state["generated_ideas"])
            st.markdown('</div>', unsafe_allow_html=True)
            
            col1, col2 = st.columns(2)
            with col1:
                if st.button("💾 Save These Ideas"):
                    save_idea(user["student_id"], st.session_state.get("ideas_domain",""), st.session_state["generated_ideas"])
                    st.success("✅ Ideas saved to your library!")
            with col2:
                if st.button("🔄 Generate New Ideas"):
                    del st.session_state["generated_ideas"]
                    st.rerun()

    # ── TEAM FORMATION ─────────────────────────────────────────────────────────
    elif nav == "👥 Team Formation":
        st.markdown('<div class="hero-title" style="font-size:1.8rem; margin-bottom:0.5rem;">👥 AI Team Formation</div>', unsafe_allow_html=True)
        st.markdown('<p style="color:#64748b;">Let AI analyze skills and form your optimal hackathon team.</p>', unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        with col1:
            st.markdown(f"**Your Skills:** `{user.get('skills','')}`")
            st.markdown(f"**Your Interests:** `{user.get('interests','')}`")
        with col2:
            hackathon_focus = st.text_input("Hackathon Focus (optional)", placeholder="e.g. Healthcare AI, Smart Cities...")
        
        if st.button("🤝 Form Optimal Team", use_container_width=True):
            with st.spinner("🤖 Analyzing skills and forming team..."):
                all_students = get_all_students()
                other_students = [s for s in all_students if s["student_id"] != user["student_id"]]
                team = team_formation_agent(user.get("skills",""), user.get("interests",""), other_students)
                st.session_state["team_result"] = team
        
        if "team_result" in st.session_state:
            st.markdown('<div class="ai-output">', unsafe_allow_html=True)
            st.markdown(st.session_state["team_result"])
            st.markdown('</div>', unsafe_allow_html=True)

    # ── ROADMAP ────────────────────────────────────────────────────────────────
    elif nav == "🗺️ Roadmap":
        st.markdown('<div class="hero-title" style="font-size:1.8rem; margin-bottom:0.5rem;">🗺️ Preparation Roadmap</div>', unsafe_allow_html=True)
        st.markdown('<p style="color:#64748b;">Get a personalized week-by-week preparation plan for your hackathon.</p>', unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns(3)
        with col1:
            hack_name = st.text_input("Hackathon Name", placeholder="e.g. Smart India Hackathon")
        with col2:
            hack_domain = st.text_input("Domain", placeholder="e.g. Healthcare AI")
        with col3:
            weeks = st.selectbox("Duration", [2, 3, 4, 6], index=2)
        
        if st.button("📅 Generate Roadmap", use_container_width=True):
            if hack_name:
                with st.spinner("🤖 Creating your personalized roadmap..."):
                    roadmap = roadmap_agent(hack_name, hack_domain, user.get("skills",""), weeks)
                    st.session_state["roadmap_result"] = roadmap
            else:
                st.error("Please enter a hackathon name!")
        
        if "roadmap_result" in st.session_state:
            st.markdown('<div class="ai-output">', unsafe_allow_html=True)
            st.markdown(st.session_state["roadmap_result"])
            st.markdown('</div>', unsafe_allow_html=True)
            
            if st.button("💾 Save Roadmap"):
                save_idea(user["student_id"], f"Roadmap-{hack_name}", st.session_state["roadmap_result"])
                st.success("✅ Roadmap saved!")

    # ── PROGRESS ───────────────────────────────────────────────────────────────
    elif nav == "📊 Progress":
        st.markdown('<div class="hero-title" style="font-size:1.8rem; margin-bottom:1.5rem;">📊 Progress Tracker</div>', unsafe_allow_html=True)
        
        if not participations:
            st.info("No hackathon participations yet. Register for hackathons to track progress!")
        else:
            c1, c2, c3, c4 = st.columns(4)
            with c1: st.metric("Total", stats["total"])
            with c2: st.metric("Wins/Podiums", stats["wins"])
            with c3: st.metric("Success Rate", f"{stats['success_rate']}%")
            with c4: st.metric("In Progress", stats["in_progress"])
            
            col1, col2 = st.columns(2)
            with col1:
                # Status distribution
                status_counts = {}
                for p in participations:
                    s = p["status"]
                    status_counts[s] = status_counts.get(s, 0) + 1
                
                fig = go.Figure(data=[go.Pie(
                    labels=list(status_counts.keys()),
                    values=list(status_counts.values()),
                    hole=0.6,
                    marker_colors=["#10b981", "#00d4ff", "#f59e0b", "#7c3aed", "#ef4444"]
                )])
                fig.update_layout(
                    title="Participation Status",
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(0,0,0,0)",
                    font_color="#e2e8f0",
                    showlegend=True,
                    height=300
                )
                st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                # Result breakdown
                result_counts = {}
                for p in participations:
                    r = p.get("result", "Pending")
                    result_counts[r] = result_counts.get(r, 0) + 1
                
                fig2 = go.Figure(data=[go.Bar(
                    x=list(result_counts.keys()),
                    y=list(result_counts.values()),
                    marker_color=["#10b981" if k in ["Winner","Won"] else "#00d4ff" if k=="Runner-up" else "#f59e0b" if k=="Top 10" else "#64748b" for k in result_counts.keys()],
                    text=list(result_counts.values()),
                    textposition="outside"
                )])
                fig2.update_layout(
                    title="Results Breakdown",
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(0,0,0,0)",
                    font_color="#e2e8f0",
                    height=300,
                    yaxis=dict(gridcolor="#1e293b")
                )
                st.plotly_chart(fig2, use_container_width=True)
            
            # Timeline
            st.markdown('<div class="section-title">📅 Participation Timeline</div>', unsafe_allow_html=True)
            for p in participations:
                status_icons = {"Registered": "🔵", "In Progress": "🟡", "Submitted": "🟠", "Won": "🏆", "Lost": "❌"}
                icon = status_icons.get(p["status"], "⚪")
                
                sc = get_status_class(p["status"])
                st.markdown(f"""
                <div class="hacktrack-card" style="padding:1rem; display:flex; align-items:center; gap:1rem;">
                    <div style="font-size:1.5rem;">{icon}</div>
                    <div style="flex:1;">
                        <div style="font-weight:700; color:#e2e8f0;">{p['hackathon_name']}</div>
                        <div style="font-size:0.82rem; color:#64748b;">Team: {p['team_name']} · {p['role']}</div>
                    </div>
                    <div style="text-align:right;">
                        <span class="status-badge status-{sc}">{p['status']}</span>
                        <div style="font-size:0.78rem; color:#64748b; margin-top:4px;">{p.get('result','Pending')}</div>
                    </div>
                </div>
                """, unsafe_allow_html=True)

    # ── SAVED IDEAS ────────────────────────────────────────────────────────────
    elif nav == "💾 Saved Ideas":
        st.markdown('<div class="hero-title" style="font-size:1.8rem; margin-bottom:1.5rem;">💾 Saved Ideas & Roadmaps</div>', unsafe_allow_html=True)
        
        ideas = get_student_ideas(user["student_id"])
        
        if not ideas:
            st.info("No saved ideas yet. Generate some in the Idea Generation section!")
        else:
            st.markdown(f"**{len(ideas)} saved items**")
            for i, idea in enumerate(ideas):
                with st.expander(f"📌 {idea.get('domain','Idea')} · {idea['created_at']}", expanded=(i==0)):
                    st.markdown(idea["idea_text"])

    # ── AI CHAT ────────────────────────────────────────────────────────────────
    elif nav == "🤖 AI Chat":
        st.markdown('<div class="hero-title" style="font-size:1.8rem; margin-bottom:0.5rem;">🤖 AI Mentor Chat</div>', unsafe_allow_html=True)
        st.markdown('<p style="color:#64748b;">Ask anything about hackathons, ideas, teams, or career advice.</p>', unsafe_allow_html=True)
        
        # Chat history display
        chat_container = st.container()
        with chat_container:
            if not st.session_state.chat_history:
                st.markdown("""
                <div class="ai-output">
                    <strong>👋 Hi! I'm your HackTrack AI Mentor.</strong><br><br>
                    I can help you with:<br>
                    • 💡 Project ideas for any domain<br>
                    • 👥 Team formation advice<br>
                    • 🗺️ Preparation roadmaps<br>
                    • 🏆 Hackathon recommendations<br>
                    • 📊 Performance insights<br><br>
                    What would you like help with today?
                </div>
                """, unsafe_allow_html=True)
            
            for msg in st.session_state.chat_history:
                if msg["role"] == "user":
                    st.markdown(f'<div class="chat-msg-user">👤 {msg["content"]}</div>', unsafe_allow_html=True)
                else:
                    st.markdown(f'<div class="chat-msg-ai">🤖 {msg["content"]}</div>', unsafe_allow_html=True)
        
        # Input
        col1, col2 = st.columns([5, 1])
        with col1:
            user_msg = st.text_input("", placeholder="Ask me anything... e.g. 'Give me 3 ideas for a healthcare hackathon'", key="chat_input", label_visibility="collapsed")
        with col2:
            send = st.button("Send ➤", use_container_width=True)
        
        if send and user_msg:
            st.session_state.chat_history.append({"role": "user", "content": user_msg})
            
            with st.spinner("🤖 Thinking..."):
                response = chat_agent(user_msg, user, st.session_state.chat_history)
            
            st.session_state.chat_history.append({"role": "assistant", "content": response})
            st.rerun()
        
        if st.button("🗑️ Clear Chat"):
            st.session_state.chat_history = []
            st.rerun()
        
        # Quick prompts
        st.markdown('<div class="section-title" style="margin-top:1rem;">⚡ Quick Prompts</div>', unsafe_allow_html=True)
        qp_cols = st.columns(3)
        quick_prompts = [
            "Give me 3 AI project ideas for healthcare",
            "How do I form a winning hackathon team?",
            "Create a 4-week prep roadmap for SIH",
        ]
        for i, qp in enumerate(quick_prompts):
            with qp_cols[i]:
                if st.button(qp, key=f"qp_{i}"):
                    st.session_state.chat_history.append({"role": "user", "content": qp})
                    with st.spinner("🤖 Generating..."):
                        resp = chat_agent(qp, user, st.session_state.chat_history)
                    st.session_state.chat_history.append({"role": "assistant", "content": resp})
                    st.rerun()

# ═══════════════════════════════════════════════════════════════════════════════
# FACULTY DASHBOARD
# ═══════════════════════════════════════════════════════════════════════════════
def show_faculty_dashboard():
    user = st.session_state.user_data
    all_participations = get_all_participations()
    dept_participations = [p for p in all_participations if p.get("department") == user["department"]]
    all_students = get_all_students()
    dept_students = [s for s in all_students if s["department"] == user["department"]]

    with st.sidebar:
        st.markdown(f"""
        <div style="padding:1rem 0.5rem; border-bottom:1px solid #1e293b; margin-bottom:1rem;">
            <div style="font-size:0.75rem; color:#64748b; text-transform:uppercase; letter-spacing:0.1em;">Faculty</div>
            <div style="font-size:1.1rem; font-weight:700; color:#e2e8f0;">{user['name']}</div>
            <div style="font-size:0.82rem; color:#f59e0b;">{user['department']} Department</div>
        </div>
        """, unsafe_allow_html=True)
        
        nav = st.radio("Navigation", ["📊 Overview", "👨‍🎓 Students", "🏆 Hackathons", "📈 Analytics", "➕ Add Student"], key="faculty_nav")
        
        st.markdown("---")
        if st.button("← Logout", use_container_width=True):
            st.session_state.logged_in = False
            st.session_state.user_data = None
            st.rerun()

    if nav == "📊 Overview":
        st.markdown(f"""
        <div class="hero-header">
            <div class="hero-title">📊 Faculty Dashboard</div>
            <div class="hero-sub">{user['name']} · {user['department']} Department · Class Analytics</div>
        </div>
        """, unsafe_allow_html=True)
        
        total_students = len(dept_students)
        total_participation = len(dept_participations)
        wins = sum(1 for p in dept_participations if p.get("result", "").lower() in ["winner", "runner-up", "top 10"])
        success_rate = round((wins / total_participation * 100) if total_participation > 0 else 0, 1)
        
        c1, c2, c3, c4 = st.columns(4)
        with c1: st.metric("Students", total_students)
        with c2: st.metric("Participations", total_participation)
        with c3: st.metric("Wins", wins)
        with c4: st.metric("Success Rate", f"{success_rate}%")
        
        if dept_participations:
            df = pd.DataFrame(dept_participations)
            
            col1, col2 = st.columns(2)
            with col1:
                if "result" in df.columns:
                    result_counts = df["result"].value_counts()
                    fig = px.pie(values=result_counts.values, names=result_counts.index, title="Results Distribution",
                                color_discrete_sequence=px.colors.sequential.Teal)
                    fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", font_color="#e2e8f0", height=300)
                    st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                if "status" in df.columns:
                    status_counts = df["status"].value_counts()
                    fig2 = px.bar(x=status_counts.index, y=status_counts.values, title="Participation Status",
                                 color_discrete_sequence=["#00d4ff"])
                    fig2.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                                      font_color="#e2e8f0", height=300, yaxis=dict(gridcolor="#1e293b"))
                    st.plotly_chart(fig2, use_container_width=True)

    elif nav == "👨‍🎓 Students":
        st.markdown('<div class="hero-title" style="font-size:1.8rem; margin-bottom:1.5rem;">👨‍🎓 Student Performance</div>', unsafe_allow_html=True)
        
        if dept_students:
            for student in dept_students:
                s_parts = [p for p in dept_participations if p.get("student_id") == student["student_id"]]
                s_wins = sum(1 for p in s_parts if p.get("result","").lower() in ["winner","runner-up","top 10"])
                
                st.markdown(f"""
                <div class="hacktrack-card">
                    <div style="display:flex; justify-content:space-between; align-items:center;">
                        <div>
                            <div style="font-weight:700; color:#e2e8f0; font-size:1.05rem;">{student['name']}</div>
                            <div style="font-size:0.82rem; color:#64748b;">{student['student_id']} · {student.get('year','')} · {student.get('skills','')[:60]}</div>
                        </div>
                        <div style="text-align:right;">
                            <div style="color:#10b981; font-weight:700;">{s_wins} Wins</div>
                            <div style="color:#64748b; font-size:0.82rem;">{len(s_parts)} Hackathons</div>
                        </div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.info("No students found in your department.")

    elif nav == "🏆 Hackathons":
        st.markdown('<div class="hero-title" style="font-size:1.8rem; margin-bottom:1.5rem;">🏆 Department Hackathons</div>', unsafe_allow_html=True)
        
        if dept_participations:
            df = pd.DataFrame(dept_participations)
            cols_show = ["student_name", "hackathon_name", "team_name", "role", "status", "result"]
            available_cols = [c for c in cols_show if c in df.columns]
            st.dataframe(df[available_cols], use_container_width=True, hide_index=True)
        else:
            st.info("No participations found for your department.")

    elif nav == "📈 Analytics":
        st.markdown('<div class="hero-title" style="font-size:1.8rem; margin-bottom:1.5rem;">📈 Analytics</div>', unsafe_allow_html=True)
        
        if dept_participations:
            df = pd.DataFrame(dept_participations)
            
            # Student performance comparison
            if "student_name" in df.columns:
                student_wins = df[df["result"].isin(["Winner","Runner-up","Top 10"])].groupby("student_name").size().reset_index(name="wins")
                student_total = df.groupby("student_name").size().reset_index(name="total")
                merged = student_total.merge(student_wins, on="student_name", how="left").fillna(0)
                
                fig = px.bar(merged, x="student_name", y=["total", "wins"],
                            title="Student Participation vs Wins",
                            color_discrete_sequence=["#1e293b", "#10b981"],
                            barmode="overlay")
                fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                                  font_color="#e2e8f0", height=400, yaxis=dict(gridcolor="#1e293b"))
                st.plotly_chart(fig, use_container_width=True)

    elif nav == "➕ Add Student":
        st.markdown('<div class="hero-title" style="font-size:1.8rem; margin-bottom:0.5rem;">➕ Add New Student</div>', unsafe_allow_html=True)
        st.markdown('<p style="color:#64748b;">Manually register a student into the system.</p>', unsafe_allow_html=True)

        DEPARTMENTS   = ["CSE", "ECE", "IT", "Mechanical", "Civil", "EEE", "AIDS", "AIML"]
        YEARS         = ["1st Year", "2nd Year", "3rd Year", "4th Year"]
        SKILLS_LIST   = ["Python", "Java", "C++", "JavaScript", "React", "Node.js", "Flutter",
                         "Machine Learning", "Deep Learning", "Data Science", "IoT", "Blockchain",
                         "Cybersecurity", "Cloud (AWS/GCP)", "SQL", "MongoDB", "Embedded Systems",
                         "Computer Vision", "NLP", "Web Development", "Mobile Development"]
        INTERESTS_LIST = ["AI / Machine Learning", "Web Development", "Mobile Apps", "IoT / Hardware",
                          "Cybersecurity", "Blockchain / Web3", "Data Analytics", "Healthcare Tech",
                          "FinTech", "EdTech", "Smart Cities", "Agriculture Tech",
                          "Gaming", "Sustainability / ClimaTech", "Robotics"]

        next_id = generate_student_id()
        st.markdown(f'<div style="background:rgba(0,212,255,0.07); border:1px solid rgba(0,212,255,0.2); border-radius:10px; padding:10px 16px; color:#00d4ff; font-size:0.88rem; margin-bottom:1rem;">🤖 Auto-generated Student ID: <strong>{next_id}</strong></div>', unsafe_allow_html=True)

        with st.form("faculty_add_student_form"):
            fc1, fc2 = st.columns(2)
            with fc1:
                fa_name  = st.text_input("Full Name *")
                fa_email = st.text_input("Email")
                fa_dept  = st.selectbox("Department *", DEPARTMENTS)
            with fc2:
                fa_year  = st.selectbox("Year *", YEARS, index=1)
                fa_pw    = st.text_input("Temporary Password *", type="password", placeholder="Student can change later")
                fa_pw2   = st.text_input("Confirm Password *", type="password")

            fa_skills    = st.multiselect("Skills", SKILLS_LIST)
            fa_interests = st.multiselect("Interests", INTERESTS_LIST)

            submitted = st.form_submit_button("✅ Add Student", use_container_width=True)
            if submitted:
                errs = []
                if not fa_name.strip(): errs.append("Name required.")
                if not fa_pw: errs.append("Password required.")
                elif len(fa_pw) < 6: errs.append("Password must be 6+ chars.")
                elif fa_pw != fa_pw2: errs.append("Passwords don't match.")
                if errs:
                    for e in errs: st.error(e)
                else:
                    ok, result = faculty_add_student(
                        fa_name, fa_dept, fa_year, fa_email,
                        ", ".join(fa_skills), ", ".join(fa_interests), fa_pw
                    )
                    if ok:
                        st.success(f"🎉 Student added! ID: **{result}** · Share this ID and password with the student.")
                        st.balloons()
                    else:
                        st.error(f"Failed: {result}")

        st.markdown("---")
        st.markdown('<div class="section-title">📋 All Students in Your Department</div>', unsafe_allow_html=True)
        dept_list = get_students_by_department(user["department"])
        for s in dept_list:
            col1, col2, col3 = st.columns([3, 2, 1])
            with col1:
                st.markdown(f'<div style="padding:4px 0;"><strong style="color:#e2e8f0;">{s["name"]}</strong> <span style="color:#64748b;font-size:0.8rem;">· {s["student_id"]} · {s.get("year","")}</span></div>', unsafe_allow_html=True)
            with col2:
                st.markdown(f'<div style="color:#64748b; font-size:0.82rem; padding-top:6px;">{s.get("skills","")[:50]}</div>', unsafe_allow_html=True)
            with col3:
                if st.button("🗑️ Remove", key=f"del_s_{s['student_id']}"):
                    delete_student(s["student_id"])
                    st.success(f"Removed {s['name']}")
                    st.rerun()

# ═══════════════════════════════════════════════════════════════════════════════
# HOD DASHBOARD
# ═══════════════════════════════════════════════════════════════════════════════
def show_hod_dashboard():
    user = st.session_state.user_data
    all_participations = get_all_participations()
    all_students = get_all_students()
    all_hackathons = get_all_hackathons()

    with st.sidebar:
        st.markdown(f"""
        <div style="padding:1rem 0.5rem; border-bottom:1px solid #1e293b; margin-bottom:1rem;">
            <div style="font-size:0.75rem; color:#64748b; text-transform:uppercase; letter-spacing:0.1em;">Head of Department</div>
            <div style="font-size:1.1rem; font-weight:700; color:#e2e8f0;">{user['name']}</div>
            <div style="font-size:0.82rem; color:#ef4444;">{user['department']} Department</div>
        </div>
        """, unsafe_allow_html=True)
        
        nav = st.radio("Navigation", ["📊 Overview", "🏆 Performance", "📈 Analytics", "🎓 Students", "➕ Add Student"], key="hod_nav")
        
        st.markdown("---")
        if st.button("← Logout", use_container_width=True):
            st.session_state.logged_in = False
            st.session_state.user_data = None
            st.rerun()

    dept_p = [p for p in all_participations if p.get("department") == user["department"]]
    dept_s = [s for s in all_students if s["department"] == user["department"]]

    total_p = len(all_participations)
    dept_total_p = len(dept_p)
    wins = sum(1 for p in dept_p if p.get("result","").lower() in ["winner","runner-up","top 10"])
    success_rate = round((wins / dept_total_p * 100) if dept_total_p > 0 else 0, 1)
    
    # Innovation score (composite)
    innovation_score = min(100, int(
        (dept_total_p * 5) + (wins * 15) + (len(dept_s) * 2)
    ))

    if nav == "📊 Overview":
        st.markdown(f"""
        <div class="hero-header">
            <div class="hero-title">🎯 HOD Dashboard</div>
            <div class="hero-sub">{user['name']} · {user['department']} · Department Innovation Analytics</div>
        </div>
        """, unsafe_allow_html=True)
        
        c1, c2, c3, c4, c5 = st.columns(5)
        with c1: st.metric("Innovation Score", f"{innovation_score}/100")
        with c2: st.metric("Students", len(dept_s))
        with c3: st.metric("Hackathons", dept_total_p)
        with c4: st.metric("Wins", wins)
        with c5: st.metric("Success Rate", f"{success_rate}%")
        
        # Innovation score gauge
        col1, col2 = st.columns(2)
        with col1:
            fig = go.Figure(go.Indicator(
                mode="gauge+number+delta",
                value=innovation_score,
                delta={"reference": 50},
                gauge={
                    "axis": {"range": [0, 100], "tickcolor": "#64748b"},
                    "bar": {"color": "#00d4ff"},
                    "bgcolor": "#1a2236",
                    "bordercolor": "#1e293b",
                    "steps": [
                        {"range": [0, 40], "color": "#1e293b"},
                        {"range": [40, 70], "color": "#1a2236"},
                        {"range": [70, 100], "color": "#111827"}
                    ],
                    "threshold": {
                        "line": {"color": "#10b981", "width": 4},
                        "thickness": 0.75,
                        "value": 75
                    }
                },
                title={"text": "Department Innovation Score", "font": {"color": "#e2e8f0"}}
            ))
            fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", font_color="#e2e8f0", height=320)
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Department comparison
            dept_stats = {}
            for p in all_participations:
                dept = p.get("department", "Unknown")
                if dept not in dept_stats:
                    dept_stats[dept] = {"total": 0, "wins": 0}
                dept_stats[dept]["total"] += 1
                if p.get("result","").lower() in ["winner","runner-up","top 10"]:
                    dept_stats[dept]["wins"] += 1
            
            if dept_stats:
                depts = list(dept_stats.keys())
                totals = [dept_stats[d]["total"] for d in depts]
                wins_list = [dept_stats[d]["wins"] for d in depts]
                
                fig2 = go.Figure()
                fig2.add_trace(go.Bar(name="Total", x=depts, y=totals, marker_color="#1e40af"))
                fig2.add_trace(go.Bar(name="Wins", x=depts, y=wins_list, marker_color="#10b981"))
                fig2.update_layout(
                    title="Department Comparison",
                    paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                    font_color="#e2e8f0", height=320, barmode="group",
                    yaxis=dict(gridcolor="#1e293b"), legend=dict(bgcolor="rgba(0,0,0,0)")
                )
                st.plotly_chart(fig2, use_container_width=True)

    elif nav == "🏆 Performance":
        st.markdown('<div class="hero-title" style="font-size:1.8rem; margin-bottom:1.5rem;">🏆 Performance Analytics</div>', unsafe_allow_html=True)
        
        if dept_p:
            # Top students
            student_wins = {}
            for p in dept_p:
                sid = p.get("student_id")
                sname = p.get("student_name", sid)
                if sid not in student_wins:
                    student_wins[sid] = {"name": sname, "wins": 0, "total": 0}
                student_wins[sid]["total"] += 1
                if p.get("result","").lower() in ["winner","runner-up","top 10"]:
                    student_wins[sid]["wins"] += 1
            
            sorted_students = sorted(student_wins.values(), key=lambda x: x["wins"], reverse=True)
            
            st.markdown('<div class="section-title">🏅 Top Performers</div>', unsafe_allow_html=True)
            for i, s in enumerate(sorted_students[:5], 1):
                rate = round(s["wins"]/s["total"]*100, 0) if s["total"] > 0 else 0
                medal = ["🥇", "🥈", "🥉", "4️⃣", "5️⃣"][i-1]
                st.markdown(f"""
                <div class="hacktrack-card" style="display:flex; align-items:center; gap:1rem; padding:1rem;">
                    <div style="font-size:1.5rem; min-width:40px; text-align:center;">{medal}</div>
                    <div style="flex:1;">
                        <div style="font-weight:700; color:#e2e8f0;">{s['name']}</div>
                        <div class="progress-bar-container">
                            <div class="progress-bar-fill" style="width:{rate}%;"></div>
                        </div>
                    </div>
                    <div style="text-align:right;">
                        <div style="color:#10b981; font-weight:700;">{s['wins']} wins</div>
                        <div style="color:#64748b; font-size:0.8rem;">{s['total']} total · {rate}%</div>
                    </div>
                </div>
                """, unsafe_allow_html=True)

    elif nav == "📈 Analytics":
        st.markdown('<div class="hero-title" style="font-size:1.8rem; margin-bottom:1.5rem;">📈 Innovation Analytics</div>', unsafe_allow_html=True)
        
        if all_participations:
            df = pd.DataFrame(all_participations)
            
            col1, col2 = st.columns(2)
            with col1:
                if "domain" in df.columns:
                    domain_counts = df["domain"].value_counts()
                    fig = px.pie(values=domain_counts.values, names=domain_counts.index,
                                title="Hackathon Domains", hole=0.5,
                                color_discrete_sequence=px.colors.sequential.Plasma)
                    fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", font_color="#e2e8f0", height=350)
                    st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                dept_counts = df["department"].value_counts() if "department" in df.columns else pd.Series()
                if not dept_counts.empty:
                    fig2 = px.bar(x=dept_counts.index, y=dept_counts.values,
                                 title="Participations by Department",
                                 color_discrete_sequence=["#7c3aed"])
                    fig2.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                                      font_color="#e2e8f0", height=350, yaxis=dict(gridcolor="#1e293b"))
                    st.plotly_chart(fig2, use_container_width=True)

    elif nav == "🎓 Students":
        st.markdown('<div class="hero-title" style="font-size:1.8rem; margin-bottom:1.5rem;">🎓 Student Registry</div>', unsafe_allow_html=True)
        
        if dept_s:
            df_students = pd.DataFrame(dept_s)
            display_cols = ["student_id","name","year","skills","interests"]
            available = [c for c in display_cols if c in df_students.columns]
            st.dataframe(df_students[available], use_container_width=True, hide_index=True)
        else:
            st.info("No students found in this department.")

    elif nav == "➕ Add Student":
        st.markdown('<div class="hero-title" style="font-size:1.8rem; margin-bottom:0.5rem;">➕ Add New Student</div>', unsafe_allow_html=True)
        st.markdown('<p style="color:#64748b;">As HOD, you can directly enroll students into the department.</p>', unsafe_allow_html=True)

        DEPARTMENTS   = ["CSE", "ECE", "IT", "Mechanical", "Civil", "EEE", "AIDS", "AIML"]
        YEARS         = ["1st Year", "2nd Year", "3rd Year", "4th Year"]
        SKILLS_LIST   = ["Python", "Java", "C++", "JavaScript", "React", "Node.js", "Flutter",
                         "Machine Learning", "Deep Learning", "Data Science", "IoT", "Blockchain",
                         "Cybersecurity", "Cloud (AWS/GCP)", "SQL", "MongoDB", "Embedded Systems",
                         "Computer Vision", "NLP", "Web Development", "Mobile Development"]
        INTERESTS_LIST = ["AI / Machine Learning", "Web Development", "Mobile Apps", "IoT / Hardware",
                          "Cybersecurity", "Blockchain / Web3", "Data Analytics", "Healthcare Tech",
                          "FinTech", "EdTech", "Smart Cities", "Agriculture Tech",
                          "Gaming", "Sustainability / ClimaTech", "Robotics"]

        next_id = generate_student_id()
        st.markdown(f'<div style="background:rgba(16,185,129,0.07); border:1px solid rgba(16,185,129,0.2); border-radius:10px; padding:10px 16px; color:#10b981; font-size:0.88rem; margin-bottom:1rem;">🤖 Next Auto-generated Student ID: <strong>{next_id}</strong></div>', unsafe_allow_html=True)

        with st.form("hod_add_student_form"):
            hc1, hc2 = st.columns(2)
            with hc1:
                ha_name  = st.text_input("Full Name *")
                ha_email = st.text_input("Email")
                ha_dept  = st.selectbox("Department *", DEPARTMENTS, index=DEPARTMENTS.index(user["department"]) if user["department"] in DEPARTMENTS else 0)
            with hc2:
                ha_year  = st.selectbox("Year *", YEARS, index=1)
                ha_pw    = st.text_input("Temporary Password *", type="password")
                ha_pw2   = st.text_input("Confirm Password *", type="password")

            ha_skills    = st.multiselect("Skills", SKILLS_LIST)
            ha_interests = st.multiselect("Interests", INTERESTS_LIST)

            submitted = st.form_submit_button("✅ Enroll Student", use_container_width=True)
            if submitted:
                errs = []
                if not ha_name.strip(): errs.append("Name required.")
                if not ha_pw: errs.append("Password required.")
                elif len(ha_pw) < 6: errs.append("Password must be 6+ chars.")
                elif ha_pw != ha_pw2: errs.append("Passwords don't match.")
                if errs:
                    for e in errs: st.error(e)
                else:
                    ok, result = faculty_add_student(
                        ha_name, ha_dept, ha_year, ha_email,
                        ", ".join(ha_skills), ", ".join(ha_interests), ha_pw
                    )
                    if ok:
                        st.success(f"🎉 Student enrolled! ID: **{result}**")
                        st.balloons()
                    else:
                        st.error(f"Failed: {result}")

        st.markdown("---")
        st.markdown('<div class="section-title">📋 All Students — Your Department</div>', unsafe_allow_html=True)
        all_dept_students = get_students_by_department(user["department"])
        if all_dept_students:
            df_s = pd.DataFrame(all_dept_students)
            show_cols = ["student_id","name","year","email","skills"]
            available = [c for c in show_cols if c in df_s.columns]
            st.dataframe(df_s[available], use_container_width=True, hide_index=True)
        else:
            st.info("No students in this department yet.")

# ═══════════════════════════════════════════════════════════════════════════════
# MAIN ROUTER
# ═══════════════════════════════════════════════════════════════════════════════
def show_admin_dashboard():
    user = st.session_state.user_data

    DEPARTMENTS   = ["CSE", "ECE", "IT", "Mechanical", "Civil", "EEE", "AIDS", "AIML"]
    DESIGNATIONS_F = ["Assistant Professor", "Associate Professor", "Professor", "Lab Instructor", "HOD In-charge"]
    DESIGNATIONS_H = ["Head of Department", "Professor & Head", "Dean", "Associate Dean"]

    # ── Sidebar ───────────────────────────────────────────────────────────────
    with st.sidebar:
        st.markdown("""
        <div style="padding:1rem 0.5rem; border-bottom:1px solid #1e293b; margin-bottom:1rem;">
            <div style="font-size:0.72rem; color:#f59e0b; text-transform:uppercase; letter-spacing:0.12em; font-weight:700;">⚡ Super Admin</div>
            <div style="font-size:1.1rem; font-weight:700; color:#e2e8f0; margin-top:4px;">HackTrack Control</div>
            <div style="font-size:0.82rem; color:#64748b;">Full System Access</div>
        </div>
        """, unsafe_allow_html=True)

        nav = st.radio("Navigation", [
            "📊 Overview",
            "👩‍🏫 Manage Faculty",
            "🎓 Manage HOD",
            "👨‍🎓 All Students",
            "🏆 All Hackathons",
        ], key="admin_nav")

        st.markdown("---")
        if st.button("← Logout", use_container_width=True):
            st.session_state.logged_in = False
            st.session_state.user_data = None
            st.rerun()

    all_students   = get_all_students()
    all_faculty    = get_all_faculty()
    all_hods       = get_all_hods()
    all_hackathons = get_all_hackathons()
    all_parts      = get_all_participations()

    # ── OVERVIEW ──────────────────────────────────────────────────────────────
    if nav == "📊 Overview":
        st.markdown("""
        <div class="hero-header">
            <div class="hero-title">⚡ Super Admin Panel</div>
            <div class="hero-sub">Full system control · Manage Faculty, HOD, Students & Hackathons</div>
        </div>
        """, unsafe_allow_html=True)

        c1, c2, c3, c4 = st.columns(4)
        with c1: st.metric("👨‍🎓 Total Students", len(all_students))
        with c2: st.metric("👩‍🏫 Total Faculty", len(all_faculty))
        with c3: st.metric("🎓 Total HODs", len(all_hods))
        with c4: st.metric("🏆 Hackathons", len(all_hackathons))

        st.markdown("---")
        col1, col2 = st.columns(2)

        with col1:
            st.markdown('<div class="section-title">👩‍🏫 Faculty Accounts</div>', unsafe_allow_html=True)
            if all_faculty:
                for f in all_faculty:
                    st.markdown(f"""
                    <div class="hacktrack-card" style="padding:0.75rem 1rem; display:flex; justify-content:space-between;">
                        <div>
                            <div style="font-weight:700; color:#e2e8f0;">{f['name']}</div>
                            <div style="font-size:0.8rem; color:#64748b;">{f['faculty_id']} · {f['department']}</div>
                        </div>
                        <span class="stat-badge">{f.get('email','')}</span>
                    </div>
                    """, unsafe_allow_html=True)
            else:
                st.info("No faculty added yet.")

        with col2:
            st.markdown('<div class="section-title">🎓 HOD Accounts</div>', unsafe_allow_html=True)
            if all_hods:
                for h in all_hods:
                    st.markdown(f"""
                    <div class="hacktrack-card" style="padding:0.75rem 1rem; display:flex; justify-content:space-between;">
                        <div>
                            <div style="font-weight:700; color:#e2e8f0;">{h['name']}</div>
                            <div style="font-size:0.8rem; color:#64748b;">{h['hod_id']} · {h['department']}</div>
                        </div>
                        <span class="stat-badge">{h.get('email','')}</span>
                    </div>
                    """, unsafe_allow_html=True)
            else:
                st.info("No HODs added yet.")

    # ── MANAGE FACULTY ────────────────────────────────────────────────────────
    elif nav == "👩‍🏫 Manage Faculty":
        st.markdown('<div class="hero-title" style="font-size:1.8rem; margin-bottom:0.5rem;">👩‍🏫 Manage Faculty</div>', unsafe_allow_html=True)
        st.markdown('<p style="color:#64748b;">Add or remove faculty accounts across all departments.</p>', unsafe_allow_html=True)

        next_fid = generate_faculty_id()
        st.markdown(f"""
        <div style="background:rgba(0,212,255,0.07); border:1px solid rgba(0,212,255,0.2);
             border-radius:10px; padding:10px 16px; color:#00d4ff; font-size:0.88rem; margin-bottom:1rem;">
            🤖 Auto-generated Faculty ID: <strong>{next_fid}</strong>
        </div>
        """, unsafe_allow_html=True)

        with st.form("add_faculty_form", clear_on_submit=True):
            st.markdown('<div class="section-title">➕ Add New Faculty</div>', unsafe_allow_html=True)
            fc1, fc2 = st.columns(2)
            with fc1:
                f_name  = st.text_input("Full Name *", placeholder="e.g. Dr. Ananya Krishnan")
                f_email = st.text_input("Email *", placeholder="ananya@college.edu")
                f_dept  = st.selectbox("Department *", DEPARTMENTS)
            with fc2:
                f_desig = st.selectbox("Designation *", DESIGNATIONS_F)
                f_pw    = st.text_input("Password *", type="password", placeholder="Min 6 characters")
                f_pw2   = st.text_input("Confirm Password *", type="password")

            submitted = st.form_submit_button("✅ Add Faculty Account", use_container_width=True)
            if submitted:
                errs = []
                if not f_name.strip(): errs.append("Name is required.")
                if not f_email.strip(): errs.append("Email is required.")
                if not f_pw: errs.append("Password is required.")
                elif len(f_pw) < 6: errs.append("Password must be at least 6 characters.")
                elif f_pw != f_pw2: errs.append("Passwords do not match.")
                if errs:
                    for e in errs: st.error(e)
                else:
                    ok, result = add_faculty(f_name, f_dept, f_email, f_desig, f_pw)
                    if ok:
                        st.success(f"🎉 Faculty added! **ID: {result}** · Share with the faculty member to login.")
                        st.balloons()
                    else:
                        st.error(f"Failed: {result}")

        st.markdown("---")
        st.markdown('<div class="section-title">📋 All Faculty Members</div>', unsafe_allow_html=True)

        if all_faculty:
            for f in all_faculty:
                col1, col2, col3, col4 = st.columns([2, 2, 2, 1])
                with col1:
                    st.markdown(f"""
                    <div style="padding:6px 0;">
                        <div style="font-weight:700; color:#e2e8f0;">{f['name']}</div>
                        <div style="font-size:0.8rem; color:#00d4ff;">{f['faculty_id']}</div>
                    </div>
                    """, unsafe_allow_html=True)
                with col2:
                    st.markdown(f'<div style="padding:6px 0; color:#a78bfa;">{f["department"]}</div>', unsafe_allow_html=True)
                with col3:
                    st.markdown(f'<div style="padding:6px 0; color:#64748b; font-size:0.85rem;">{f.get("email","")}</div>', unsafe_allow_html=True)
                with col4:
                    if st.button("🗑️ Remove", key=f"del_f_{f['faculty_id']}"):
                        delete_faculty(f['faculty_id'])
                        st.success(f"Removed {f['name']}")
                        st.rerun()
                st.divider()
        else:
            st.info("No faculty accounts yet. Add one above!")

    # ── MANAGE HOD ────────────────────────────────────────────────────────────
    elif nav == "🎓 Manage HOD":
        st.markdown('<div class="hero-title" style="font-size:1.8rem; margin-bottom:0.5rem;">🎓 Manage HOD</div>', unsafe_allow_html=True)
        st.markdown('<p style="color:#64748b;">Add or remove Head of Department accounts.</p>', unsafe_allow_html=True)

        next_hid = generate_hod_id()
        st.markdown(f"""
        <div style="background:rgba(16,185,129,0.07); border:1px solid rgba(16,185,129,0.2);
             border-radius:10px; padding:10px 16px; color:#10b981; font-size:0.88rem; margin-bottom:1rem;">
            🤖 Auto-generated HOD ID: <strong>{next_hid}</strong>
        </div>
        """, unsafe_allow_html=True)

        with st.form("add_hod_form", clear_on_submit=True):
            st.markdown('<div class="section-title">➕ Add New HOD</div>', unsafe_allow_html=True)
            hc1, hc2 = st.columns(2)
            with hc1:
                h_name  = st.text_input("Full Name *", placeholder="e.g. Dr. Vijay Prakash")
                h_email = st.text_input("Email *", placeholder="vijay.hod@college.edu")
                h_dept  = st.selectbox("Department *", DEPARTMENTS)
            with hc2:
                h_desig = st.selectbox("Designation *", DESIGNATIONS_H)
                h_pw    = st.text_input("Password *", type="password", placeholder="Min 6 characters")
                h_pw2   = st.text_input("Confirm Password *", type="password")

            submitted = st.form_submit_button("✅ Add HOD Account", use_container_width=True)
            if submitted:
                errs = []
                if not h_name.strip(): errs.append("Name is required.")
                if not h_email.strip(): errs.append("Email is required.")
                if not h_pw: errs.append("Password is required.")
                elif len(h_pw) < 6: errs.append("Password must be at least 6 characters.")
                elif h_pw != h_pw2: errs.append("Passwords do not match.")
                if errs:
                    for e in errs: st.error(e)
                else:
                    ok, result = add_hod(h_name, h_dept, h_email, h_desig, h_pw)
                    if ok:
                        st.success(f"🎉 HOD added! **ID: {result}** · Share with the HOD to login.")
                        st.balloons()
                    else:
                        st.error(f"Failed: {result}")

        st.markdown("---")
        st.markdown('<div class="section-title">📋 All HOD Members</div>', unsafe_allow_html=True)

        if all_hods:
            for h in all_hods:
                col1, col2, col3, col4 = st.columns([2, 2, 2, 1])
                with col1:
                    st.markdown(f"""
                    <div style="padding:6px 0;">
                        <div style="font-weight:700; color:#e2e8f0;">{h['name']}</div>
                        <div style="font-size:0.8rem; color:#10b981;">{h['hod_id']}</div>
                    </div>
                    """, unsafe_allow_html=True)
                with col2:
                    st.markdown(f'<div style="padding:6px 0; color:#a78bfa;">{h["department"]}</div>', unsafe_allow_html=True)
                with col3:
                    st.markdown(f'<div style="padding:6px 0; color:#64748b; font-size:0.85rem;">{h.get("email","")}</div>', unsafe_allow_html=True)
                with col4:
                    if st.button("🗑️ Remove", key=f"del_h_{h['hod_id']}"):
                        delete_hod(h['hod_id'])
                        st.success(f"Removed {h['name']}")
                        st.rerun()
                st.divider()
        else:
            st.info("No HOD accounts yet. Add one above!")

    # ── ALL STUDENTS ──────────────────────────────────────────────────────────
    elif nav == "👨‍🎓 All Students":
        st.markdown('<div class="hero-title" style="font-size:1.8rem; margin-bottom:1.5rem;">👨‍🎓 All Students</div>', unsafe_allow_html=True)
        if all_students:
            df = pd.DataFrame(all_students)
            show_cols = ["student_id", "name", "department", "year", "email", "skills"]
            available = [c for c in show_cols if c in df.columns]
            st.dataframe(df[available], use_container_width=True, hide_index=True)
            st.caption(f"Total: {len(all_students)} students")
        else:
            st.info("No students registered yet.")

    # ── ALL HACKATHONS ────────────────────────────────────────────────────────
    elif nav == "🏆 All Hackathons":
        st.markdown('<div class="hero-title" style="font-size:1.8rem; margin-bottom:1.5rem;">🏆 All Hackathons</div>', unsafe_allow_html=True)
        for h in all_hackathons:
            render_hackathon_card(h)
        st.caption(f"Total: {len(all_hackathons)} hackathons · {len(all_parts)} total registrations")

# ═══════════════════════════════════════════════════════════════════════════════
if not st.session_state.logged_in:
    show_login()
else:
    user_type = st.session_state.user_type
    if user_type == "Student":
        show_student_dashboard()
    elif user_type == "Faculty":
        show_faculty_dashboard()
    elif user_type == "HOD":
        show_hod_dashboard()
    elif user_type == "Super Admin":
        show_admin_dashboard()
