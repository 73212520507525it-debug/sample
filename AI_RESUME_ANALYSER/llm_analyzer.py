import re

def analyze_resume(resume_text):
    text = resume_text.lower()

    skills = [
        "python", "java", "sql", "machine learning",
        "artificial intelligence", "html", "css",
        "javascript", "react", "mongodb", "cloud"
    ]

    found_skills = [
        skill for skill in skills if skill in text
    ]

    word_count = len(resume_text.split())

    result = {
        "word_count": word_count,
        "skills": found_skills,
        "total_skills": len(found_skills),
        "email": re.findall(
            r'[\w.+-]+@[\w-]+\.[\w.-]+', resume_text
        )
    }

    return result
