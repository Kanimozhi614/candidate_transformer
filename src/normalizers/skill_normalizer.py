SKILL_MAP = {

    "nodejs": "Node.js",
    "node js": "Node.js",
    "node.js": "Node.js",

    "javascript": "JavaScript",

    "java": "Java",

    "python": "Python",

    "sql": "SQL"
}


def normalize_skill(skill):

    skill = skill.lower().strip()

    return SKILL_MAP.get(skill, skill.title())