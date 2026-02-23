from rules.role_requirements import ROLE_REQUIREMENTS

def recommend_roles(scores):
    recommended = []
    rejected = []
    
    for role, requirements in ROLE_REQUIREMENTS.items():
        gaps = {}
        qualifies = True
        
        for skill, min_score in requirements.items():
            if scores.get(skill, 0) < min_score:
                gaps[skill] = min_score - scores.get(skill, 0)
                qualifies = False
        
        if qualifies:
            recommended.append({'role': role, 'match_score': calculate_match(scores, requirements)})
        else:
            rejected.append({'role': role, 'gaps': gaps})
    
    recommended.sort(key=lambda x: x['match_score'], reverse=True)
    
    return recommended, rejected

def calculate_match(scores, requirements):
    total = sum((scores.get(skill, 0) / req) * 100 for skill, req in requirements.items())
    return round(total / len(requirements), 2)
