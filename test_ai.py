
from ai_engine import analyze_issue

title = "PDF Upload Failure"

description = """
The application crashes whenever a user uploads
a PDF larger than 5 MB. The server returns
an internal server error.
"""

result = analyze_issue(title, description)

print("\nAI INCIDENT ANALYSIS")
print("=" * 40)

for key, value in result.items():
    print(f"\n{key.upper()}:")
    print(value)
