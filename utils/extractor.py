import re


def extract_name(text):
    lines = text.split("\n")

    for line in lines[:5]:
        line = line.strip()

        if (
            len(line.split()) <= 4
            and "@" not in line
            and len(line) > 3
            and not any(char.isdigit() for char in line)
        ):
            return line

    return "Not Found"


def extract_email(text):
    match = re.search(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        text
    )

    return match.group() if match else "Not Found"


def extract_phone(text):
    match = re.search(
        r"(\+91[- ]?)?[6-9]\d{9}",
        text
    )

    return match.group() if match else "Not Found"


def extract_github(text):
    match = re.search(
        r"(https?://)?(www\.)?github\.com/\S+",
        text
    )

    return match.group() if match else "Not Found"


def extract_linkedin(text):
    match = re.search(
        r"(https?://)?(www\.)?linkedin\.com/\S+",
        text
    )

    return match.group() if match else "Not Found"