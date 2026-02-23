from rules.scoring_rules import SKILL_WEIGHTS

def evaluate_readiness(scores, feedback_text):
    total_score = sum(scores[skill] * SKILL_WEIGHTS[skill] for skill in scores)
    
    if total_score >= 75:
        status = "Ready"
        message = "Candidate shows strong readiness across key skills."
    elif total_score >= 60:
        status = "Almost Ready"
        message = "Candidate is close to placement readiness with minor improvements needed."
    else:
        status = "Not Ready"
        message = "Significant skill development required before placement."
    
    weak_skills = [skill for skill, score in scores.items() if score < 60]
    
    return {
        'score': round(total_score, 2),
        'status': status,
        'message': message,
        'weak_skills': weak_skills
    }
