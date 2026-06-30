import re
from collections import Counter


SECTION_WEIGHTS = {
    "skills": 20,
    "education": 15,
    "experience": 20,
    "projects": 15,
    "certifications": 10,
    "career_objective": 10,
    "languages": 10,
}

SECTION_LABELS = {
    "skills": "Skills",
    "education": "Education",
    "experience": "Experience",
    "projects": "Projects",
    "certifications": "Certifications",
    "career_objective": "Career Objective",
    "languages": "Languages",
}

TECH_KEYWORDS = {
    "programming": [
        "python",
        "java",
        "c",
        "c++",
        "javascript",
        "php",
        "sql",
        "html",
        "css",
    ],
    "web": [
        "flask",
        "django",
        "react",
        "bootstrap",
        "api",
        "rest",
        "frontend",
        "backend",
    ],
    "database": ["mysql", "postgresql", "mongodb", "sqlite", "oracle", "database"],
    "tools": ["git", "github", "vscode", "excel", "linux", "docker"],
    "soft_skills": [
        "communication",
        "leadership",
        "teamwork",
        "problem solving",
        "time management",
    ],
}

ACTION_VERBS = [
    "built",
    "created",
    "developed",
    "designed",
    "implemented",
    "managed",
    "improved",
    "optimized",
    "analyzed",
    "automated",
    "deployed",
    "tested",
]


def split_items(text):
    if not text:
        return []
    items = re.split(r"[\n,;|]+", text)
    return [item.strip(" -\t") for item in items if item.strip(" -\t")]


def word_count(text):
    return len(re.findall(r"[A-Za-z0-9+#.]+", text or ""))


def score_text(text, max_score, minimum_words):
    words = word_count(text)
    if words == 0:
        return 0
    if words < max(3, minimum_words // 2):
        return round(max_score * 0.5)
    if words < minimum_words:
        return round(max_score * 0.75)
    return max_score


def score_list(text, max_score, ideal_count):
    count = len(split_items(text))
    if count == 0:
        return 0
    if count == 1:
        return round(max_score * 0.45)
    if count < ideal_count * 0.6:
        return round(max_score * 0.65)
    if count < ideal_count:
        return round(max_score * 0.85)
    return max_score


def score_resume_sections(resume):
    return {
        "skills": score_list(resume.skills, SECTION_WEIGHTS["skills"], 8),
        "education": score_text(resume.education, SECTION_WEIGHTS["education"], 12),
        "experience": score_text(resume.experience, SECTION_WEIGHTS["experience"], 18),
        "projects": score_text(resume.projects, SECTION_WEIGHTS["projects"], 18),
        "certifications": score_list(
            resume.certifications, SECTION_WEIGHTS["certifications"], 2
        ),
        "career_objective": score_text(
            resume.career_objective, SECTION_WEIGHTS["career_objective"], 18
        ),
        "languages": score_list(resume.languages, SECTION_WEIGHTS["languages"], 2),
    }


def keyword_analysis(text):
    normalized = text.lower()
    detected = {}
    all_detected = []
    for category, keywords in TECH_KEYWORDS.items():
        found = [keyword for keyword in keywords if keyword in normalized]
        detected[category] = found
        all_detected.extend(found)

    action_found = [verb for verb in ACTION_VERBS if re.search(rf"\b{verb}\b", normalized)]
    words = max(word_count(text), 1)
    density = round((len(set(all_detected)) / words) * 100, 2)

    recommended = [
        "python",
        "sql",
        "database",
        "html",
        "css",
        "javascript",
        "teamwork",
        "problem solving",
        "project",
    ]
    missing = [keyword for keyword in recommended if keyword not in normalized]

    top_terms = Counter(re.findall(r"[a-zA-Z][a-zA-Z+#.]{2,}", normalized)).most_common(10)

    return {
        "categories": detected,
        "detected_keywords": sorted(set(all_detected)),
        "missing_recommended_keywords": missing,
        "action_verbs": action_found,
        "keyword_density": density,
        "top_terms": top_terms,
    }


def calculate_ats_score(resume, section_scores, keyword_report):
    contact_score = 0
    if resume.full_name:
        contact_score += 5
    if re.search(r"[^@\s]+@[^@\s]+\.[^@\s]+", resume.email or ""):
        contact_score += 5
    if re.search(r"\+?\d[\d\s-]{7,}", resume.phone or ""):
        contact_score += 5
    if resume.address:
        contact_score += 5

    present_sections = sum(1 for score in section_scores.values() if score > 0)
    section_score = round((present_sections / len(SECTION_WEIGHTS)) * 35)

    keyword_score = min(
        25,
        len(keyword_report["detected_keywords"]) * 2
        + len(keyword_report["action_verbs"]),
    )

    total_words = word_count(resume.combined_text())
    if 180 <= total_words <= 750:
        readability_score = 10
    elif 100 <= total_words < 180 or 750 < total_words <= 950:
        readability_score = 7
    else:
        readability_score = 4

    text = resume.combined_text()
    very_long_tokens = [token for token in text.split() if len(token) > 28]
    format_score = 10 if len(very_long_tokens) <= 2 else 6

    return min(100, contact_score + section_score + keyword_score + readability_score + format_score)


def build_suggestions(resume, section_scores):
    suggestions = []

    if section_scores["skills"] < 16:
        suggestions.append(
            "Add 8-12 relevant technical and soft skills, separated clearly with commas or new lines."
        )
    if section_scores["education"] < 12:
        suggestions.append(
            "Mention degree name, college/university, year, percentage/CGPA, and relevant coursework."
        )
    if section_scores["experience"] == 0:
        suggestions.append(
            "Add internship, training, freelancing, volunteering, or academic responsibility if you do not have job experience."
        )
    elif section_scores["experience"] < 16:
        suggestions.append(
            "Improve experience points with action verbs, responsibilities, tools used, and measurable outcomes."
        )
    if section_scores["projects"] < 12:
        suggestions.append(
            "Add 2-3 projects with problem statement, technology stack, features, and your contribution."
        )
    if section_scores["certifications"] < 8:
        suggestions.append(
            "Include certifications, online courses, workshops, or training programs related to your target role."
        )
    if section_scores["career_objective"] < 8:
        suggestions.append(
            "Write a focused career objective that includes target role, key skills, and career goal."
        )
    if section_scores["languages"] < 8:
        suggestions.append("Mention at least two languages with proficiency level.")
    if not resume.achievements:
        suggestions.append(
            "Add achievements such as competitions, academic awards, leadership roles, or measurable accomplishments."
        )

    return suggestions


def analyze_resume(resume):
    section_scores = score_resume_sections(resume)
    total_score = sum(section_scores.values())
    keyword_report = keyword_analysis(resume.combined_text())
    ats_score = calculate_ats_score(resume, section_scores, keyword_report)

    missing_sections = [
        SECTION_LABELS[key] for key, score in section_scores.items() if score == 0
    ]

    strengths = []
    weaknesses = []
    for key, max_score in SECTION_WEIGHTS.items():
        score = section_scores[key]
        label = SECTION_LABELS[key]
        percentage = (score / max_score) * 100
        if percentage >= 80:
            strengths.append(f"{label} section is strong and gives good resume value.")
        elif percentage <= 50:
            weaknesses.append(f"{label} section needs more detail.")

    if keyword_report["detected_keywords"]:
        strengths.append(
            "Resume includes relevant keywords such as "
            + ", ".join(keyword_report["detected_keywords"][:6])
            + "."
        )
    else:
        weaknesses.append("Resume has very few ATS-friendly technical keywords.")

    suggestions = build_suggestions(resume, section_scores)

    if total_score >= 85:
        quality = "Excellent"
    elif total_score >= 70:
        quality = "Good"
    elif total_score >= 50:
        quality = "Average"
    else:
        quality = "Needs Improvement"

    return {
        "total_score": total_score,
        "ats_score": ats_score,
        "quality": quality,
        "section_scores": section_scores,
        "section_weights": SECTION_WEIGHTS,
        "missing_sections": missing_sections,
        "strengths": strengths,
        "weaknesses": weaknesses,
        "suggestions": suggestions,
        "keyword_analysis": keyword_report,
    }
