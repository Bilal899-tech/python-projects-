import streamlit as st
import json
import os
import pandas as pd
from datetime import datetime

# Set page config
st.set_page_config(page_title="Nexagaze Supreme OS", page_icon="🚀", layout="wide")

# Custom CSS for restriction marks
st.markdown("""
    <style>
    .mark-red { color: #ff4b4b; font-weight: bold; border-left: 5px solid #ff4b4b; padding-left: 10px; }
    .mark-blue { color: #0068c9; font-weight: bold; border-left: 5px solid #0068c9; padding-left: 10px; }
    .mark-green { color: #09ab3b; font-weight: bold; border-left: 5px solid #09ab3b; padding-left: 10px; }
    .founder-card { background-color: #1e1e1e; padding: 20px; border-radius: 10px; border: 1px solid #ff4b4b; }
    </style>
""", unsafe_allow_html=True)

# Helper functions to load data
def load_vault():
    if os.path.exists("vault_memory.json"):
        with open("vault_memory.json", "r") as f:
            return json.load(f)
    return []

def load_users():
    if os.path.exists("users.json"):
        with open("users.json", "r") as f:
            return json.load(f)
    return []

def save_users(users):
    with open("users.json", "w") as f:
        json.dump(users, f, indent=4)

# Sidebar - Login/Founder Status
st.sidebar.title("Supreme Command")
user_role = st.sidebar.selectbox("Access Level", ["Supreme Leader", "Senior", "Normal Staff"])

if user_role == "Supreme Leader":
    st.sidebar.success("Welcome, Supreme Leader!")
else:
    st.sidebar.info(f"Logged in as: {user_role}")

# Main Interface
st.title("🚀 Nexagaze Smart Document Digital Twin")

tabs = st.tabs(["💬 AI Chat & Search", "📂 Research Vault", "👑 Founder Dashboard"])

# --- TAB 1: AI CHAT & SEARCH ---
with tabs[0]:
    st.subheader("Chat with Nexagaze Algorithm")
    query = st.text_input("Ask me about scientists, elements, or research details:")
    
    if query:
        vault = load_vault()
        results = [doc for doc in vault if query.lower() in doc['scientist'].lower() or 
                   query.lower() in doc['topic'].lower() or 
                   query.lower() in doc['current'].lower()]
        
        if results:
            st.write(f"AI: Found {len(results)} matching research documents in the vault.")
            for res in results[:5]:
                mark_class = f"mark-{res['restriction_mark'].lower()}"
                st.markdown(f"""
                    <div class="{mark_class}">
                        V{res['order']} | {res['topic']} | {res['scientist']} | {res['restriction_level']}
                    </div>
                """, unsafe_allow_html=True)
                st.caption(f"Processed at: {res['timestamp']}")
        else:
            st.warning("AI: No specific data found. Would you like me to auto-add this query to our tracking system?")
            if st.button("Auto-Add Information"):
                # Real persistent auto-add logic
                pending_path = "pending_vault.json"
                pending_data = []
                if os.path.exists(pending_path):
                    with open(pending_path, "r") as pf:
                        pending_data = json.load(pf)
                
                new_entry = {
                    "query": query,
                    "flagged_at": str(datetime.now()),
                    "status": "Awaiting Supreme Leader Review",
                    "auto_placed": True
                }
                pending_data.append(new_entry)
                
                with open(pending_path, "w") as pf:
                    json.dump(pending_data, pf, indent=4)
                    
                st.info(f"System: '{query}' has been saved to the pending vault. Next algorithm scan will process this element.")

# --- TAB 2: RESEARCH VAULT ---
with tabs[1]:
    st.subheader("Digital Twin Vault")
    vault = load_vault()
    
    if vault:
        df = pd.DataFrame(vault)
        
        # Filter based on access level
        if user_role == "Normal Staff":
            df = df[df['restriction_level'] == "Normal"]
        elif user_role == "Senior":
            df = df[df['restriction_level'].isin(["Normal", "Senior"])]
        
        # Display color-coded list
        for _, row in df.iterrows():
            mark_color = row['restriction_mark']
            st.markdown(f"""
                <div class="mark-{mark_color.lower()}">
                    <b>{row['current']}</b><br>
                    <small>Topic: {row['topic']} | Scientist: {row['scientist']} | {row['restriction_desc']}</small>
                </div>
            """, unsafe_allow_html=True)
            st.divider()
    else:
        st.error("Vault is empty. Please run index.py to populate.")

# --- TAB 3: FOUNDER DASHBOARD ---
with tabs[2]:
    if user_role != "Supreme Leader":
        st.warning("⛔ ACCESS DENIED: This section is for the Supreme Leader only.")
    else:
        st.subheader("👑 Supreme Leader Management")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown('<div class="founder-card">', unsafe_allow_html=True)
            st.write("### Add New Personnel")
            new_name = st.text_input("Name")
            new_pos = st.text_input("Position")
            new_sal = st.text_input("Salary (PKR)")
            new_access = st.selectbox("Access Level", ["Normal", "Senior", "Admin"])
            
            if st.button("Add to Nexagaze"):
                users = load_users()
                color_map = {"Admin": "Red", "Senior": "Blue", "Normal": "Green"}
                users.append({
                    "name": new_name,
                    "position": new_pos,
                    "salary": f"{new_sal} PKR",
                    "access_level": new_access,
                    "color_mark": color_map[new_access]
                })
                save_users(users)
                st.success(f"Successfully added {new_name} as {new_pos}")
            st.markdown('</div>', unsafe_allow_html=True)
            
        with col2:
            st.write("### Current Personnel")
            users = load_users()
            for u in users:
                st.write(f"👤 **{u['name']}** - {u['position']}")
                st.caption(f"Salary: {u['salary']} | Access: {u['color_mark']}")
                st.divider()

st.sidebar.divider()
st.sidebar.caption("Nexagaze Founder OS v2.0 - Local Execution")
