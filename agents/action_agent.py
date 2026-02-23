def generate_next_actions(readiness, recommended_roles):
    actions = []
    
    if readiness['status'] == 'Ready':
        actions.append({
            'priority': 'High',
            'action': 'Schedule company interviews',
            'reasoning': 'Candidate meets placement criteria'
        })
    
    if readiness['weak_skills']:
        actions.append({
            'priority': 'Medium',
            'action': f"Skill development: {', '.join(readiness['weak_skills'])}",
            'reasoning': 'Address skill gaps for better opportunities'
        })
    
    if recommended_roles:
        actions.append({
            'priority': 'High',
            'action': f"Apply for {len(recommended_roles)} matching roles",
            'reasoning': 'Strong fit with available positions'
        })
    
    return actions
