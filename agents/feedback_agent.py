def analyze_feedback(feedback_text):
    feedback_lower = feedback_text.lower()
    
    strengths = []
    if 'good' in feedback_lower or 'strong' in feedback_lower:
        strengths.append("Positive interview performance noted")
    if 'technical' in feedback_lower:
        strengths.append("Technical knowledge demonstrated")
    
    gaps = []
    if 'improve' in feedback_lower or 'weak' in feedback_lower:
        gaps.append("Areas for improvement identified")
    if 'communication' in feedback_lower:
        gaps.append("Communication skills need attention")
    
    plan = [
        "Day 1-2: Review feedback and identify focus areas",
        "Day 3-4: Practice technical concepts",
        "Day 5-6: Mock interview preparation",
        "Day 7: Final review and confidence building"
    ]
    
    return strengths, gaps, plan
