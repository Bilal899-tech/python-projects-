import os
import time
import random

# Create folder 
if os.path.exists("research_vault"):
    for f in os.listdir("research_vault"):
        os.remove(os.path.join("research_vault", f))
os.makedirs("research_vault", exist_ok=True) 

scientists = ["Dr. Arshad", "Prof. Bilal", "Dr. Zoya", "Scientist Faisal"] 
topics = ["Iron Oxidation", "Magnetic Properties of Iron", "Iron in Earth's Core"] 

def generate_docs(): 
    for i in range(1, 101): 
        # Create a raw filename 
        filename = f"raw_file_{i}.txt" 
        path = os.path.join("research_vault", filename) 
        
        # Content inside the file 
        scientist = random.choice(scientists) 
        topic = random.choice(topics) 
        
        with open(path, "w") as f: 
            f.write(f"Scientist Name: {scientist}\n") 
            f.write(f"Research Topic: {topic}\n") 
            f.write(f"Findings: Detailed analysis of {topic} conducted on 2026.") 
        
        print(f"Generated: {filename}") 
        # Tiny sleep to ensure unique timestamps for the 'index.py' logic 
        time.sleep(0.01) 

if __name__ == "__main__": 
    generate_docs() 
