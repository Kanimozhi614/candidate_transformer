

import re


def parse_resume(file_path):

    with open(file_path, "r", encoding="utf-8") as file:
        text = file.read()

    emails = re.findall(
        r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}',
        text
    )

    phones = re.findall(
        r'(\+?\d[\d\s-]{8,}\d)',
        text
    )

    lines = text.splitlines()

    full_name = lines[0].strip()

    skills = []

    skill_list = [
        "Java",
        "Python",
        "Node.js",
        "SQL",
        "JavaScript",
        "C++"
    ]

    for skill in skill_list:
        if skill.lower() in text.lower():
            skills.append(skill)

    return {
        "full_name": full_name,
        "emails": emails,
        "phones": phones,
        "skills": skills,
        "source": "resume"
    }