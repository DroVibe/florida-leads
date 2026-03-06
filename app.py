# Florida Small Business Lead Capture
import streamlit as st
import sqlite3
import os
from datetime import datetime

# Database
DB_PATH = "leads.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS leads (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            business_type TEXT,
            city TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def save_lead(name, email, business_type, city):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("INSERT INTO leads (name, email, business_type, city) VALUES (?, ?, ?, ?)",
              (name, email, business_type, city))
    conn.commit()
    conn.close()

# Initialize
init_db()

# Page config
st.set_page_config(
    page_title="Florida Small Business Directory",
    page_icon="🌴",
    layout="centered"
)

# Custom CSS
st.markdown("""
<style>
    .main { background: linear-gradient(135deg, #1e3a5f 0%, #0d1b2a 100%); min-height: 100vh; }
    .stApp { background: transparent; }
    .hero-text { text-align: center; color: #ffffff; padding: 2rem 0; }
    .hero-text h1 { font-size: 2.5rem; font-weight: 700; margin-bottom: 0.5rem; }
    .hero-text p { font-size: 1.1rem; color: #94a3b8; }
    .form-card {
        background: rgba(255,255,255,0.95);
        border-radius: 20px;
        padding: 2rem;
        max-width: 500px;
        margin: 0 auto;
    }
    .success-msg {
        background: #10b981;
        color: white;
        padding: 1rem;
        border-radius: 10px;
        text-align: center;
        margin-top: 1rem;
    }
</style>
""", unsafe_allow_html=True)

# Hero
st.markdown("""
<div class="hero-text">
    <h1>🌴 Florida Small Business Directory</h1>
    <p>Join thousands of Florida businesses getting discovered</p>
</div>
""", unsafe_allow_html=True)

# Form
st.markdown('<div class="form-card">', unsafe_allow_html=True)

with st.form("lead_form"):
    st.markdown("### 📝 Get Listed Free")
    
    name = st.text_input("Full Name", placeholder="John Smith")
    email = st.text_input("Email", placeholder="john@business.com")
    business_type = st.selectbox("Business Type", [
        "Auto Repair", "Restaurant", "Retail", "Professional Services",
        "Healthcare", "Construction", "Real Estate", "Other"
    ])
    city = st.text_input("City", placeholder="Miami, Tampa, Orlando...")
    
    submitted = st.form_submit_button("Join Directory", type="primary", use_container_width=True)
    
    if submitted:
        if name and email and city:
            save_lead(name, email, business_type, city)
            st.markdown("""
            <div class="success-msg">
                ✅ You're in! Check your email for confirmation.
            </div>
            """, unsafe_allow_html=True)
        else:
            st.error("Please fill in all required fields.")

st.markdown("</div>", unsafe_allow_html=True)

# Stats
st.markdown("---")
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Businesses", "2,450+")
with col2:
    st.metric("Cities", "150+")
with col3:
    st.metric("Monthly Views", "15K+")

# Footer
st.markdown("""
<div style="text-align:center; color: #64748b; font-size: 0.8rem; margin-top: 2rem;">
    © 2026 Florida Small Business Directory · Privacy Policy · Contact
</div>
""", unsafe_allow_html=True)