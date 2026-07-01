from src.normalizers.phone_normalizer import normalize_phone
from src.normalizers.skill_normalizer import normalize_skill


def normalize_resume_data(data):

    normalized_phones = []

    for phone in data.get("phones", []):

        normalized_phone = normalize_phone(phone)

        if normalized_phone:
            normalized_phones.append(normalized_phone)

    normalized_skills = []

    for skill in data.get("skills", []):

        normalized_skills.append(
            normalize_skill(skill)
        )

    data["phones"] = normalized_phones
    data["skills"] = normalized_skills

    return data