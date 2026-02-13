import math


# Weight configuration
WEIGHTS = {
    "experience": 0.4,
    "tech_stack": 0.6
}

# High-demand / advanced technologies (bonus weight)
ADVANCED_TECH = {
    "kubernetes", "docker", "aws", "gcp", "azure",
    "microservices", "system design", "distributed systems",
    "machine learning", "deep learning", "llm",
    "react", "nextjs", "django", "fastapi",
    "postgresql", "mongodb"
}


def score_experience(years):
    """
    Score experience out of 40.
    Max score achieved at 10+ years.
    """
    try:
        years = float(years)
    except:
        return 0

    capped_years = min(years, 10)
    return (capped_years / 10) * 40


def score_tech_stack(tech_stack):
    """
    Score tech stack depth out of 60.
    More technologies = higher score.
    Bonus for advanced technologies.
    """

    if not tech_stack:
        return 0

    tech_list = [tech.strip().lower() for tech in tech_stack.split(",")]

    base_score = min(len(tech_list) * 6, 36)  # 6 points per tech, max 36

    advanced_bonus = sum(
        4 for tech in tech_list if tech in ADVANCED_TECH
    )

    total = base_score + advanced_bonus
    return min(total, 60)


def calculate_total_score(candidate_data):
    """
    Calculate final score out of 100.
    """

    exp_score = score_experience(candidate_data.get("experience", 0))
    tech_score = score_tech_stack(candidate_data.get("tech_stack", ""))

    total_score = exp_score + tech_score
    return round(min(total_score, 100), 2)


def generate_evaluation(candidate_data):
    """
    Generate structured recruiter evaluation.
    """

    score = calculate_total_score(candidate_data)

    if score >= 80:
        recommendation = "Strong Hire"
    elif score >= 65:
        recommendation = "Hire"
    elif score >= 50:
        recommendation = "Consider"
    else:
        recommendation = "Not Recommended"

    return {
        "score": score,
        "recommendation": recommendation,
        "experience_score": score_experience(candidate_data.get("experience", 0)),
        "tech_score": score_tech_stack(candidate_data.get("tech_stack", ""))
    }
