from utils.skills import extract_skills


class ATS:

    @staticmethod
    def calculate_score(resume_text, jd_text):

        resume_skills = set(extract_skills(resume_text))
        jd_skills = set(extract_skills(jd_text))

        if not jd_skills:
            return {
                "score": 0,
                "matched": [],
                "missing": [],
                "resume_skills": sorted(resume_skills),
                "jd_skills": []
            }

        matched = resume_skills.intersection(jd_skills)

        missing = jd_skills.difference(resume_skills)

        score = round(
            (len(matched) / len(jd_skills)) * 100,
            2
        )

        return {
            "score": score,
            "matched": sorted(matched),
            "missing": sorted(missing),
            "resume_skills": sorted(resume_skills),
            "jd_skills": sorted(jd_skills)
        }

    @staticmethod
    def rank_candidates(candidates):

        return sorted(
            candidates,
            key=lambda x: x["ATS Score"],
            reverse=True
        )


# =====================================
# Wrapper Function
# =====================================

def calculate_ats_score(resume_text, jd_text=""):
    """
    Used by Upload_Resume.py
    Returns only ATS score.
    """
    result = ATS.calculate_score(
        resume_text,
        jd_text
    )
    return result["score"]