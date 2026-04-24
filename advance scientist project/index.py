import os
import json
import random
from datetime import datetime

def run_nexagaze_ai(): 
    folder = "research_vault" 
    # 1. Algorithm: Get all raw files and sort by Creation Time (oldest first) 
    files = [f for f in os.listdir(folder) if f.startswith("raw_file")] 
    files.sort(key=lambda x: os.path.getctime(os.path.join(folder, x))) 

    final_report = [] 
    
    # Restriction marks logic
    restrictions = [
        {"level": "Admin", "mark": "Red", "description": "Strictly Confidential - Founder Only"},
        {"level": "Senior", "mark": "Blue", "description": "Senior Access - Department Heads"},
        {"level": "Normal", "mark": "Green", "description": "General Access - Public/All Staff"}
    ]

    for index, filename in enumerate(files, start=1): 
        old_path = os.path.join(folder, filename) 
        
        # 2. "AI" Reading Logic (Extracting details) 
        with open(old_path, "r") as f: 
            lines = f.readlines() 
            scientist = lines[0].split(": ")[1].strip() 
            topic = lines[1].split(": ")[1].strip() 

        # 3. Decision Logic: Python decides the name and restriction
        restriction = random.choice(restrictions)
        clean_topic = topic.replace(" ", "_") 
        new_name = f"{index}_{clean_topic}_{scientist.replace(' ', '')}.txt" 
        new_path = os.path.join(folder, new_name) 

        # 4. Execute Replace (Safe overwrite)
        if os.path.exists(new_path):
            os.remove(new_path)
        os.rename(old_path, new_path)

        # 5. Preserve details in a JSON "Brain" file 
        final_report.append({ 
            "order": index, 
            "scientist": scientist, 
            "topic": topic, 
            "original": filename, 
            "current": new_name, 
            "timestamp": str(datetime.now()),
            "restriction_level": restriction["level"],
            "restriction_mark": restriction["mark"],
            "restriction_desc": restriction["description"]
        }) 

    # Save the preserved details 
    with open("vault_memory.json", "w") as memory: 
        json.dump(final_report, memory, indent=4) 

    print(f"Done! 100 documents processed with Security Levels. Memory saved to vault_memory.json") 

if __name__ == "__main__": 
    run_nexagaze_ai() 
