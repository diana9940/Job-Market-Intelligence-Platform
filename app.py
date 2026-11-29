
import streamlit as st

st.set_page_config(
    page_title="JobScope AI",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- STYLE ----------
st.markdown("""
<style>
.stApp {
    background-color: #0b1120;
    color: #f1f5f9;
}
[data-testid="stSidebar"] {
    background-color: #111827;
}
h1, h2, h3 {
    color: #f8fafc !important;
}
.metric-card {
    background: #172033;
    padding: 22px;
    border-radius: 14px;
    border: 1px solid #263449;
}
.metric-value {
    font-size: 30px;
    font-weight: bold;
    color: #60a5fa;
}
.metric-label {
    color: #94a3b8;
    font-size: 14px;
}
.job-card {
    background: #172033;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #263449;
    margin-bottom: 12px;
}
</style>
""", unsafe_allow_html=True)

# ---------- SIDEBAR ----------
st.sidebar.title("🎯 JobScope AI")
st.sidebar.caption("Intelligent Job Matching Platform")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Dashboard",
        "Job Search",
        "Candidate Analysis",
        "Market Insights"
    ]
)

st.sidebar.divider()
st.sidebar.caption("AI-powered Career Intelligence")

# ---------- DASHBOARD ----------
if page == "Dashboard":

    st.title("Welcome to JobScope AI 👋")
    st.write("Your intelligent platform for job discovery and career growth.")

    c1, c2, c3, c4 = st.columns(4)

    metrics = [
        ("10,352", "Total Jobs"),
        ("622", "Jobs with Skills"),
        ("109", "Skills Tracked"),
        ("5", "Career Fields")
    ]

    for col, (value, label) in zip([c1, c2, c3, c4], metrics):
        with col:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-value">{value}</div>
                <div class="metric-label">{label}</div>
            </div>
            """, unsafe_allow_html=True)

    st.divider()
    st.subheader("Explore JobScope AI")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 🔎 Smart Job Search")
        st.write("Discover relevant opportunities using AI-powered search.")

    with col2:
        st.markdown("### 👤 Candidate Analysis")
        st.write("Analyze your skills and identify career opportunities.")

    col3, col4 = st.columns(2)

    with col3:
        st.markdown("### 📊 Market Insights")
        st.write("Explore the most demanded skills across career fields.")

    with col4:
        st.markdown("### 🎓 Skill Gap Analysis")
        st.write("Discover missing skills and learning priorities.")

# ---------- JOB SEARCH ----------
elif page == "Job Search":

    st.title("🔎 Smart Job Search")
    st.write("Find opportunities that match your career goals.")

    query = st.text_input(
        "What job are you looking for?",
        placeholder="e.g. Python Data Engineer"
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        country = st.selectbox(
            "Country",
            ["All Countries", "Egypt", "Saudi Arabia", "UAE"]
        )

    with col2:
        city = st.text_input("City", placeholder="e.g. Cairo")

    with col3:
        seniority = st.selectbox(
            "Seniority",
            ["All Levels", "Junior", "Mid-Level", "Senior"]
        )

    if st.button("Search Jobs", type="primary", use_container_width=True):
        if query.strip():
            st.info("Job search engine will be connected in the next step.")
        else:
            st.warning("Please enter a job title or skill.")

# ---------- CANDIDATE ANALYSIS ----------
elif page == "Candidate Analysis":

    st.title("👤 Candidate Profile Analysis")
    st.write("Discover your job matches and identify missing skills.")

    candidate_skills = st.text_area(
        "Enter your skills",
        placeholder="Python, SQL, Excel, Power BI"
    )

    target_field = st.selectbox(
        "Choose your target career field",
        [
            "Data Analysis & BI",
            "Data Engineering",
            "Data Science & AI",
            "Software Development",
            "Other"
        ]
    )

    if st.button("Analyze My Profile", type="primary"):
        if candidate_skills.strip():
            st.info("Candidate analysis engine will be connected in the next step.")
        else:
            st.warning("Please enter your skills.")

# ---------- MARKET INSIGHTS ----------
elif page == "Market Insights":

    st.title("📊 Job Market Insights")
    st.write("Understand market demand and discover valuable skills.")

    target_field = st.selectbox(
        "Select Career Field",
        [
            "All Fields",
            "Data Analysis & BI",
            "Data Engineering",
            "Data Science & AI",
            "Software Development",
            "Other"
        ]
    )

    st.info("Market analytics and skill demand charts will be connected in the next step.")

# ---------- FOOTER ----------
st.sidebar.divider()
st.sidebar.caption("JobScope AI | Powered by AI")
