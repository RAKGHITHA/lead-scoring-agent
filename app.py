import streamlit as st
import pandas as pd

# -------------------------------
# Page config
# -------------------------------
st.set_page_config(
    page_title="Lead Scoring Agent",
    layout="wide"
)

# -------------------------------
# Load data
# -------------------------------
@st.cache_data
def load_data():
    return pd.read_csv("leads.csv")

# -------------------------------
# Lead scoring logic
# -------------------------------
def compute_score(row):
    score = 0

    # Title-based seniority
    title = str(row.get("Title", "")).lower()
    if any(k in title for k in ["director", "head", "vp", "vice president"]):
        score += 30

    # Domain relevance
    if any(k in title for k in ["toxicology", "safety"]):
        score += 20

    # Funding stage
    funding = str(row.get("Funding", ""))
    if funding in ["Series A", "Series B"]:
        score += 20

    # Research signal
    if str(row.get("Published_Paper", "")).lower() == "yes":
        score += 40

    # HQ location (robust match)
    hq = str(row.get("HQ_Location", "")).lower()
    if any(city in hq for city in ["boston", "cambridge", "san diego"]):
        score += 10

    return min(score, 100)

# -------------------------------
# App UI
# -------------------------------
st.title("Lead Scoring Web Agent")

# Safe load
try:
    df = load_data()
except Exception as e:
    st.error(f"Failed to load leads.csv: {e}")
    st.stop()

# Compute scores
df["Score"] = df.apply(compute_score, axis=1)
df = df.sort_values(by="Score", ascending=False)
df.insert(0, "Rank", range(1, len(df) + 1))

# Search
search = st.text_input("Search leads")

if search:
    search = search.lower()
    df = df[df.apply(
        lambda r: any(search in str(v).lower() for v in r.values),
        axis=1
    )]

# Display
st.dataframe(df, use_container_width=True)

# Download
csv = df.to_csv(index=False).encode("utf-8")
st.download_button(
    label="Download Ranked Leads (CSV)",
    data=csv,
    file_name="ranked_leads.csv",
    mime="text/csv"
)
