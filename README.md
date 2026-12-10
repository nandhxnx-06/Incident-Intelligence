# 🤖 IncidentIQ – AI-Powered Software Incident Intelligence Platform

IncidentIQ is an AI-powered software incident analysis platform that uses Google Gemini AI to analyze software issues, identify possible root causes, classify incident severity, and recommend technical solutions.

The platform helps developers understand software failures faster by transforming issue descriptions into structured AI-generated incident reports.

## 🚀 Project Overview

IncidentIQ simplifies software incident investigation by combining Large Language Models (LLMs), Python, REST APIs, and database management.

## ✨ Key Features

- **AI-Powered Incident Analysis:** Uses Gemini AI to analyze software errors and incidents.
- **Incident Classification:** Identifies technical categories such as Backend, API, and Database.
- **Severity Detection:** Classifies incidents into Critical, High, Medium, and Low.
- **Root Cause Analysis:** Generates possible technical explanations for software failures.
- **Smart Solution Recommendations:** Provides actionable troubleshooting suggestions.
- **Developer Response Generation:** Generates structured technical responses.
- **Incident History:** Stores and retrieves previously analyzed incidents.
- **Interactive Dashboard:** Displays incident statistics and recent incidents.
- **AI Insights:** Provides visual analytics of incident patterns.
- **REST API:** Supports incident analysis and history retrieval through FastAPI.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Google Gemini AI | LLM-based incident analysis |
| Streamlit | Interactive frontend |
| FastAPI | REST API backend |
| SQLite | Database management |
| Pandas | Data processing |
| Matplotlib | Data visualization |

## 🏗️ Project Structure

```text
Incident-Intelligence/
│
├── app.py
├── backend.py
├── ai_engine.py
├── database.py
├── requirements.txt
├── test_ai.py
├── test_database.py
├── .gitignore
│
└── data/
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd Incident-Intelligence
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Gemini API Key

Configure your Gemini API key using the environment variable expected by the application.

Example:

```env
GEMINI_API_KEY=your_api_key_here
```

Never upload API keys or secret credentials to GitHub.

### 7. Run the Streamlit application

```bash
streamlit run app.py
```
### 8. Run the FastAPI backend

```bash
uvicorn backend:app --reload
```
##  Example Incident Analysis

**Incident:** PDF Upload Failure

**Description:** The application crashes when users upload PDF files larger than 5 MB and returns an HTTP 500 Internal Server Error.

**AI-generated analysis includes:**

- Incident Category
- Severity Level
- Possible Root Cause
- Suggested Technical Solutions
- Technical Keywords
- Developer Response

## 📊 Application Modules

1. **Dashboard:** Displays total incidents, critical issues, high-priority incidents, and recent activity.
2. **Analyze Issue:** Accepts software issue descriptions and performs AI-powered analysis.
3. **Incident History:** Allows users to search and filter previously analyzed incidents.
4. **AI Insights:** Presents incident patterns and analytics.

## 🎯 Project Objective

To develop an intelligent incident analysis platform that reduces manual investigation effort and helps developers understand software failures through AI-powered root cause analysis and technical recommendations.

## 🔮 Future Enhancements

- Machine Learning-based incident classification.
- Automated incident prioritization.
- PDF incident report generation.
- GitHub Issues integration.
- Persistent cloud database.
- Automated incident monitoring.
## 🚀 Live Demo

Try the application here:

👉 https://incident-intelligence-asfjnzxmmejsrhpdwuptcm.streamlit.app/



## 👩‍💻 Developed By

**Nandhini S**

B.Tech – Artificial Intelligence and Data Science

**Project:** IncidentIQ – AI-Powered Software Incident Intelligence Platform

---

⭐ If you find this project interesting, consider giving the repository a star!
