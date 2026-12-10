
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from ai_engine import analyze_issue
from database import create_table, save_incident, get_all_incidents

# Initialize FastAPI
app = FastAPI(
    title="Incident Intelligence API",
    description="AI-powered software incident analysis",
    version="1.0"
)

# Create database table
create_table()


class IssueRequest(BaseModel):
    title: str
    description: str


@app.get("/")
def home():
    return {
        "message": "Incident Intelligence API is running!"
    }


@app.post("/analyze")
def analyze(request: IssueRequest):

    if not request.title.strip() or not request.description.strip():
        raise HTTPException(
            status_code=400,
            detail="Title and description cannot be empty"
        )

    result = analyze_issue(
        request.title,
        request.description
    )

    if "error" in result:
        raise HTTPException(
            status_code=502,
            detail=result["error"]
        )

    save_incident(
        request.title,
        request.description,
        result
    )

    return {
        "issue_title": request.title,
        "analysis": result
    }


@app.get("/incidents")
def incidents():
    records = get_all_incidents()

    return {
        "total_incidents": len(records),
        "incidents": records
    }
