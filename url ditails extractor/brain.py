import json
import os

def analyze_leads():
    if not os.path.exists('leads_raw.json'):
        print("No raw leads found. Run scout.py first.")
        return []

    with open('leads_raw.json', 'r') as f:
        leads = json.load(f)

    scored_leads = []
    
    # Grading criteria
    GREEN_KEYWORDS = ["manual", "old website", "slow", "no automation", "customer support issues"]
    YELLOW_KEYWORDS = ["basic website", "wordpress", "outdated", "small business"]
    RED_KEYWORDS = ["enterprise", "advanced ai", "custom software", "modern stack"]

    for lead in leads:
        description = lead.get('description', '').lower()
        score = "Yellow" # Default
        reason = "Potential for upgrade."

        # Grading logic
        if any(kw in description for kw in GREEN_KEYWORDS):
            score = "Green"
            reason = "High value! Needs AI automation and modern tech."
        elif any(kw in description for kw in RED_KEYWORDS):
            score = "Red"
            reason = "Low value. Already has advanced systems or too large."
        elif any(kw in description for kw in YELLOW_KEYWORDS):
            score = "Yellow"
            reason = "Moderate potential. Needs website modernization."

        lead['score'] = score
        lead['reason'] = reason
        
        # Personalized pitch for Green leads
        if score == "Green":
            lead['pitch'] = generate_pitch(lead)
        else:
            lead['pitch'] = "N/A"
        
        scored_leads.append(lead)

    # Save processed leads
    with open('leads_scored.json', 'w') as f:
        json.dump(scored_leads, f, indent=4)

    print(f"Analyzed {len(scored_leads)} leads. Results saved to leads_scored.json")
    
    # Display Green leads
    print("\n--- TOP TARGETS (GREEN) ---")
    for lead in scored_leads:
        if lead['score'] == "Green":
            print(f"Name: {lead['name']}")
            print(f"Reason: {lead['reason']}")
            print(f"Pitch: {lead['pitch']}\n")
            
    return scored_leads

def generate_pitch(lead):
    name = lead.get('name', 'there')
    return f"Hi {name},\n\nI noticed your business might be struggling with manual processes. At Nexagaze, we specialize in AI automation that can handle your heavy lifting while you sleep. Would you be open to a quick chat about how we can level up your operations?\n\nBest,\nSupreme Leader, Nexagaze"

if __name__ == "__main__":
    analyze_leads()
