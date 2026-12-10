
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import json

from ai_engine import analyze_issue
from database import create_table, save_incident, get_all_incidents

# ----------------------------------
# PAGE CONFIGURATION
# ----------------------------------

st.set_page_config(
    page_title="IncidentIQ | AI Intelligence",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

create_table()

# ----------------------------------
# CUSTOM CSS
# ----------------------------------

st.markdown("""
<style>
.stApp {
    background: #0b1020;
    color: #f1f5f9;
}

[data-testid="stSidebar"] {
    background: #111a30;
    border-right: 1px solid #263653;
}

[data-testid="stSidebar"] h1 {
    color: #8b9cff;
}

.main .block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1250px;
}

.hero {
    background: linear-gradient(120deg, #172554, #312e81, #172554);
    border: 1px solid #4545a0;
    border-radius: 18px;
    padding: 28px;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 34px;
    margin-bottom: 8px;
}

.hero p {
    color: #c7d2fe;
    margin-bottom: 0;
}

.metric-card {
    background: linear-gradient(145deg, #17233e, #111a30);
    border: 1px solid #2c3d60;
    border-radius: 14px;
    padding: 20px;
    min-height: 115px;
}

.metric-label {
    color: #a5b4cc;
    font-size: 14px;
}

.metric-value {
    color: #ffffff;
    font-size: 32px;
    font-weight: 700;
    margin-top: 8px;
}

.section-title {
    color: #e0e7ff;
    font-size: 22px;
    font-weight: 650;
    margin-top: 25px;
    margin-bottom: 15px;
}

.result-card {
    background: #151f35;
    border: 1px solid #35486a;
    border-radius: 14px;
    padding: 20px;
    margin: 10px 0;
}

div.stButton > button {
    background: linear-gradient(90deg, #6366f1, #8b5cf6);
    color: white;
    border: none;
    border-radius: 9px;
    font-weight: 600;
    padding: 10px 20px;
}

div.stButton > button:hover {
    background: linear-gradient(90deg, #4f46e5, #7c3aed);
    color: white;
    border: none;
}

.stTextInput input, .stTextArea textarea {
    background: #151f35;
    color: white;
    border: 1px solid #35486a;
    border-radius: 9px;
}

div[data-testid="stMetric"] {
    background: #151f35;
    border: 1px solid #35486a;
    padding: 16px;
    border-radius: 12px;
}

footer {
    visibility: hidden;
}

/* ===== PROFESSIONAL SIDEBAR NAVIGATION ===== */

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #101a32 0%, #111827 100%);
    border-right: 1px solid #293957;
}

[data-testid="stSidebar"] > div:first-child {
    padding: 1.5rem 1rem;
}

/* Sidebar brand */
[data-testid="stSidebar"] h1 {
    font-size: 29px !important;
    font-weight: 800 !important;
    letter-spacing: 0.5px;
    color: #a5b4fc !important;
}

/* Sidebar description */
[data-testid="stSidebar"] [data-testid="stCaptionContainer"] {
    font-size: 14px !important;
    color: #94a3b8 !important;
}

/* Main menu heading */
[data-testid="stSidebar"] [data-testid="stWidgetLabel"] p {
    font-size: 16px !important;
    font-weight: 800 !important;
    color: #c7d2fe !important;
    letter-spacing: 1.5px;
    text-transform: uppercase;
}

/* Navigation options */
[data-testid="stSidebar"] [data-testid="stRadio"] label {
    padding: 12px 14px !important;
    border-radius: 10px !important;
    margin: 5px 0 !important;
    transition: all 0.2s ease;
}

/* Navigation text */
[data-testid="stSidebar"] [data-testid="stRadio"] label p {
    font-size: 17px !important;
    font-weight: 600 !important;
    color: #cbd5e1 !important;
}

/* Hover effect */
[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background: #263858 !important;
}

/* Selected navigation item */
[data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) {
    background: linear-gradient(90deg, #3730a3, #4f46e5) !important;
    border: 1px solid #818cf8 !important;
    box-shadow: 0 3px 12px rgba(79, 70, 229, 0.25);
}

/* Selected navigation text */
[data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) p {
    color: #ffffff !important;
    font-weight: 750 !important;
}

/* System status section */
[data-testid="stSidebar"] h3 {
    font-size: 18px !important;
    color: #e0e7ff !important;
    font-weight: 750 !important;
}

/* Sidebar dividers */
[data-testid="stSidebar"] hr {
    border-color: #334155 !important;
    margin: 22px 0 !important;
}

</style>
""", unsafe_allow_html=True)


# ----------------------------------
# HELPER FUNCTIONS
# ----------------------------------

def metric_card(label, value, icon):
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">{icon} &nbsp; {label}</div>
        <div class="metric-value">{value}</div>
    </div>
    """, unsafe_allow_html=True)


def get_dataframe(records):
    return pd.DataFrame(records, columns=[
        "ID", "Title", "Description", "Category",
        "Severity", "Root Cause", "Solutions",
        "Developer Response"
    ])


# ----------------------------------
# LOAD DATA
# ----------------------------------

records = get_all_incidents()
df = get_dataframe(records)

# ----------------------------------
# SIDEBAR
# ----------------------------------


with st.sidebar:

    st.markdown("# 🤖 IncidentIQ")
    st.caption("AI Incident Intelligence Platform")

    st.divider()

    st.markdown("### MAIN MENU")

    page = st.radio(
        "Navigation",
        [
            "📊  Dashboard",
            "🔍  Analyze Issue",
            "📁  Incident History",
            "📈  AI Insights"
        ],
        label_visibility="collapsed"
    )

    # Remove emoji when checking page names
    page = page.split("  ", 1)[-1]

    st.divider()

    st.markdown("### SYSTEM STATUS")
    st.success("● AI Engine Ready")
    st.success("● Database Connected")
    st.success("● Application Online")

    st.divider()

    st.caption("Powered by Gemini AI")
    st.caption("Python | FastAPI | Streamlit")


# ----------------------------------
# HEADER
# ----------------------------------

st.markdown("""
<div class="hero">
    <h1>Incident Intelligence</h1>
    <p>Intelligent software incident detection, analysis
    and troubleshooting powered by Generative AI.</p>
</div>
""", unsafe_allow_html=True)


# ----------------------------------
# DASHBOARD
# ----------------------------------

if page == "Dashboard":

    st.markdown("## Dashboard Overview")
    st.caption("Monitor and manage your software incidents.")

    total = len(records)

    critical = sum(1 for r in records if r[4] == "Critical")
    high = sum(1 for r in records if r[4] == "High")
    medium = sum(1 for r in records if r[4] == "Medium")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        metric_card("Total Incidents", total, "📊")

    with c2:
        metric_card("Critical Issues", critical, "🔴")

    with c3:
        metric_card("High Priority", high, "🟠")

    with c4:
        metric_card("Medium Priority", medium, "🟡")

    st.markdown('<div class="section-title">Recent Incidents</div>',
                unsafe_allow_html=True)

    if not df.empty:

        recent = df[["ID", "Title", "Category", "Severity"]].head(5)

        st.dataframe(
            recent,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("No incidents found. Start by analyzing your first issue.")

    st.markdown('<div class="section-title">Incident Distribution</div>',
                unsafe_allow_html=True)

    if not df.empty:

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("**Severity Overview**")
            st.bar_chart(df["Severity"].value_counts())

        with col2:
            st.markdown("**Category Overview**")
            st.bar_chart(df["Category"].value_counts())


# ----------------------------------
# ANALYZE ISSUE
# ----------------------------------

elif page == "Analyze Issue":

    st.markdown("## AI-Powered Issue Analyzer")
    st.caption("Describe a software incident and let Gemini AI investigate it.")

    st.markdown("### Incident Information")

    with st.form("incident_form"):

        title = st.text_input(
            "Issue Title",
            placeholder="e.g. Database Connection Failure"
        )

        description = st.text_area(
            "Issue Description",
            placeholder="Describe the error, affected functionality and symptoms...",
            height=170
        )

        submitted = st.form_submit_button(
            "Analyze with Gemini AI",
            use_container_width=True
        )

    if submitted:

        if not title.strip() or not description.strip():
            st.warning("Please enter both the title and description.")

        else:

            with st.spinner("Gemini AI is investigating your incident..."):

                result = analyze_issue(title, description)

                if "error" in result:
                    st.error(result["error"])

                else:

                    save_incident(title, description, result)

                    st.session_state["latest_result"] = result
                    st.session_state["latest_title"] = title

                    st.success("Incident successfully analyzed and saved!")

    result = st.session_state.get("latest_result")

    if result:

        st.divider()

        st.markdown("### AI Analysis Results")

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("**Issue Category**")
            st.info(result.get("category", "N/A"))

        with col2:
            st.markdown("**Severity Level**")

            severity = result.get("severity", "N/A")

            if severity == "Critical":
                st.error("🔴 " + severity)
            elif severity == "High":
                st.warning("🟠 " + severity)
            elif severity == "Medium":
                st.info("🟡 " + severity)
            else:
                st.success("🟢 " + severity)

        st.markdown("### 🔍 Possible Root Cause")
        st.markdown(
            f'<div class="result-card">{result.get("root_cause", "Not available")}</div>',
            unsafe_allow_html=True
        )

        st.caption("AI-generated hypothesis; verify against application logs and system evidence.")

        st.markdown("### 💡 Recommended Solutions")

        for i, solution in enumerate(
            result.get("suggested_solutions", []), 1
        ):
            st.markdown(f"**{i}.** {solution}")

        st.markdown("### 🏷️ Technical Keywords")

        keywords = result.get("keywords", [])

        st.write("  |  ".join(keywords))

        st.markdown("### 💬 Developer Response")

        st.markdown(
            f'<div class="result-card">{result.get("developer_response", "")}</div>',
            unsafe_allow_html=True
        )

        st.download_button(
            "⬇️ Download Analysis",
            data=json.dumps(result, indent=4),
            file_name="incident_analysis.json",
            mime="application/json"
        )


# ----------------------------------
# INCIDENT HISTORY
# ----------------------------------

elif page == "Incident History":

    st.markdown("## Incident Management")
    st.caption("Explore previously analyzed software incidents.")

    if not df.empty:

        search = st.text_input(
            "🔍 Search by incident title",
            placeholder="Search incidents..."
        )

        severity_filter = st.selectbox(
            "Filter by Severity",
            ["All", "Critical", "High", "Medium", "Low"]
        )

        filtered = df.copy()

        if search:
            filtered = filtered[
                filtered["Title"].str.contains(
                    search, case=False, na=False
                )
            ]

        if severity_filter != "All":
            filtered = filtered[
                filtered["Severity"] == severity_filter
            ]

        st.write(f"**{len(filtered)} incidents found**")

        st.dataframe(
            filtered[[
                "ID", "Title", "Category", "Severity", "Root Cause"
            ]],
            use_container_width=True,
            hide_index=True
        )

        st.markdown("### Incident Details")

        for _, row in filtered.iterrows():

            with st.expander(f"#{row['ID']} - {row['Title']}"):

                st.write("**Description:**", row["Description"])
                st.write("**Category:**", row["Category"])
                st.write("**Severity:**", row["Severity"])
                st.write("**Root Cause:**", row["Root Cause"])

    else:
        st.info("Your incident history is currently empty.")


# ----------------------------------
# AI INSIGHTS
# ----------------------------------

elif page == "AI Insights":

    st.markdown("## AI Incident Analytics")
    st.caption("Understand incident patterns through visual analytics.")

    if not df.empty:

        col1, col2 = st.columns(2)

        with col1:

            st.markdown("### Severity Distribution")

            severity_counts = df["Severity"].value_counts()

            fig, ax = plt.subplots(figsize=(6, 4))
            severity_counts.plot(
                kind="bar",
                ax=ax
            )

            ax.set_xlabel("Severity")
            ax.set_ylabel("Number of Incidents")
            ax.set_title("Incidents by Severity")
            fig.tight_layout()

            st.pyplot(fig)
            plt.close(fig)

        with col2:

            st.markdown("### Category Distribution")

            category_counts = df["Category"].value_counts()

            fig, ax = plt.subplots(figsize=(6, 4))
            category_counts.plot(
                kind="bar",
                ax=ax
            )

            ax.set_xlabel("Category")
            ax.set_ylabel("Number of Incidents")
            ax.set_title("Incidents by Category")
            fig.tight_layout()

            st.pyplot(fig)
            plt.close(fig)

        st.markdown("### Incident Summary")

        st.dataframe(
            df[["Title", "Category", "Severity"]],
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("Analyze incidents to generate analytics and insights.")


# ----------------------------------
# FOOTER
# ----------------------------------

st.divider()

st.markdown("""
<center>
    <p style="color:#8290aa;">
        IncidentIQ | Intelligent Incident Management
        <br>
        Built with Python • Gemini AI • FastAPI • Streamlit • SQLite
    </p>
</center>
""", unsafe_allow_html=True)
