import streamlit as st
import json
from news import fetch_news
from summarizer import summarize
from datetime import date

CATEGORIES = ["Technology","Business","Sports","Health","Entertainment","Politics"]

st.title("📰 Daily News Brief Generator")

# Load saved preferences
try:
    with open("preferences.json") as f:
        prefs = json.load(f)
except:
    prefs = {"categories": ["Technology"]}

selected = st.multiselect(
    "Select News Segments",
    CATEGORIES,
    prefs["categories"]
)

picked_date = st.date_input("Select Date", date.today())

if st.button("Save Preferences"):
    with open("preferences.json","w") as f:
        json.dump({"categories": selected}, f)
    st.success("Preferences saved")

st.header("Your Personalized News Brief")

for cat in selected:
    st.subheader(cat)
    articles = fetch_news(cat, str(picked_date))

    for a in articles:
        summary = summarize(a["description"] or a["title"])
        st.write("•", summary)
        st.caption(f"Source: {a['source']['name']}")
