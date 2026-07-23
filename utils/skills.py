import os


def load_skills():

    path = os.path.join("datasets", "skills.txt")

    with open(path, "r", encoding="utf-8") as f:
        skills = [skill.strip() for skill in f.readlines()]

    return skills


def extract_skills(text):

    text = text.lower()

    extracted = []

    for skill in load_skills():

        if skill.lower() in text:
            extracted.append(skill)

    return sorted(set(extracted))