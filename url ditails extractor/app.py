import streamlit as st
import pandas as pd
import json
import os
import asyncio
import sys
from scout import scrape_leads
from brain import analyze_leads

# Fix for Windows NotImplementedError
if sys.platform == 'win32':
    asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())

# Set page config
st.set_page_config(page_title="NexaScout - Autonomous Lead Engine", page_icon="🚀", layout="wide")

# Title and Description
st.title("🚀 NexaScout: Autonomous Lead Engine")
st.markdown("""
Welcome, **Supreme Leader**. Use this interface to find and score high-value leads for Nexagaze.
1. Enter a target URL (e.g., a business directory).
2. Click **'Start Scouting'** to harvest data.
3. Review the **AI-Scored Leads** and personalized pitches.
""")

# Sidebar for settings
st.sidebar.header("Settings")
target_url = st.sidebar.text_input("Target URL", "https://www.yellowpages.com.pk/categories/software-companies")
headless = st.sidebar.checkbox("Headless Browser", True)

# Main interface
col1, col2 = st.columns([1, 1])

with col1:
    if st.button("🔍 Start Scouting"):
        with st.spinner("Scouting leads... This may take a moment."):
            try:
                # Run the async scraper
                leads = asyncio.run(scrape_leads(target_url))
                st.success(f"Harvested {len(leads)} leads from {target_url}!")
                
                # Run the AI brain
                st.info("AI Brain is scoring leads...")
                scored_leads = analyze_leads()
                st.session_state.scored_leads = scored_leads
            except Exception as e:
                st.error(f"Error during scouting: {e}")

# Display results
if 'scored_leads' in st.session_state and st.session_state.scored_leads:
    scored_leads = st.session_state.scored_leads
    df = pd.DataFrame(scored_leads)
    
    # Reorder columns for better display
    cols = ['score', 'name', 'email', 'reason', 'pitch', 'description', 'url']
    df = df[cols]
    
    st.divider()
    st.subheader("📊 Scored Leads Dashboard")
    
    # Filter by score
    score_filter = st.multiselect("Filter by Score", options=["Green", "Yellow", "Red"], default=["Green", "Yellow", "Red"])
    filtered_df = df[df['score'].isin(score_filter)]

    # Download Reports
    st.sidebar.divider()
    st.sidebar.subheader("📥 Download Reports")
    
    csv = filtered_df.to_csv(index=False).encode('utf-8')
    st.sidebar.download_button(
        label="📄 Download Scored Leads (CSV)",
        data=csv,
        file_name='nexascout_leads_report.csv',
        mime='text/csv',
    )
    
    # JSON download option
    json_str = filtered_df.to_json(orient='records', indent=4)
    st.sidebar.download_button(
        label="📦 Download Raw Data (JSON)",
        data=json_str,
        file_name='nexascout_leads_data.json',
        mime='application/json',
    )
    
    # Display the dataframe with color coding
    def color_score(val):
        color = 'white'
        if val == 'Green':
            color = '#d4edda'
        elif val == 'Yellow':
            color = '#fff3cd'
        elif val == 'Red':
            color = '#f8d7da'
        return f'background-color: {color}'

    st.dataframe(filtered_df.style.map(color_score, subset=['score']), use_container_width=True)
    
    # Action section for Green leads
    st.divider()
    st.subheader("🔥 High-Value Targets (Green)")
    green_leads = [l for l in scored_leads if l['score'] == 'Green']
    
    if green_leads:
        for i, lead in enumerate(green_leads):
            with st.expander(f"Lead: {lead['name']}"):
                st.write(f"**Email:** {lead['email']}")
                st.write(f"**Reason:** {lead['reason']}")
                st.text_area("Personalized Pitch", lead['pitch'], height=150, key=f"pitch_{i}")
                if st.button(f"Copy Pitch for {lead['name']}", key=f"btn_{i}"):
                    st.write("Pitch copied to clipboard! (Feature coming soon)")
    else:
        st.write("No high-value leads found yet. Try another URL!")

else:
    st.info("Waiting for the Supreme Leader to start scouting...")

# Footer
st.divider()
st.caption("Powered by Nexagaze AI | Autonomous Lead Generation Engine")
