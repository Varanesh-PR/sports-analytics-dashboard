import streamlit as st
import requests
import pandas as pd
from streamlit_autorefresh import st_autorefresh

# ---------------- CONFIG ----------------
st.set_page_config(page_title="Sports Analytics Dashboard", layout="wide")

st.title("🏆 Sports Analytics Dashboard")

# Auto refresh for live data
st_autorefresh(interval=2000, key="refresh")

# Sidebar
sport = st.sidebar.selectbox(
    "Select Sport",
    ["NBA (Live)", "IPL (Dataset)"]
)

# Session state for NBA chart
if "history" not in st.session_state:
    st.session_state.history = []

# ---------------- NBA LIVE ----------------
if sport == "NBA (Live)":

    st.header("🏀 Live NBA Score")

    url = "https://site.api.espn.com/apis/v2/sports/basketball/nba/scoreboard"

    try:
        data = requests.get(url).json()

        game = data['events'][0]
        comp = game['competitions'][0]

        home = comp['competitors'][0]
        away = comp['competitors'][1]

        home_name = home['team']['name']
        away_name = away['team']['name']

        home_score = int(home['score'])
        away_score = int(away['score'])

        # Show scores
        col1, col2 = st.columns(2)
        col1.metric(home_name, home_score)
        col2.metric(away_name, away_score)

        # Store history
        st.session_state.history.append({
            "Time": len(st.session_state.history),
            home_name: home_score,
            away_name: away_score
        })

        df = pd.DataFrame(st.session_state.history)

        # Chart
        st.subheader("📈 Live Score Trend")
        st.line_chart(df.set_index("Time"))

    except:
        st.error("⚠️ Unable to fetch NBA data")

# ---------------- IPL DATASET ----------------
elif sport == "IPL (Dataset)":

    st.header("🏏 IPL Data Analysis")

    try:
        matches = pd.read_csv("matches.csv")
        deliveries = pd.read_csv("deliveries.csv")

        # Show raw data
        st.subheader("Matches Data")
        st.dataframe(matches.head())

        # Top teams
        st.subheader("🏆 Top Winning Teams")
        top_teams = matches['winner'].value_counts()
        st.bar_chart(top_teams)

        # Top batsmen
        st.subheader("🏏 Top Batsmen")
        top_batsmen = deliveries.groupby('batter')['batsman_runs'].sum().sort_values(ascending=False).head(10)
        st.bar_chart(top_batsmen)

        # Top bowlers
        st.subheader("🎯 Top Bowlers")
        top_bowlers = deliveries['bowler'].value_counts().head(10)
        st.bar_chart(top_bowlers)

    except FileNotFoundError:
        st.error("❌ CSV files not found. Make sure matches.csv and deliveries.csv are in the project folder.")