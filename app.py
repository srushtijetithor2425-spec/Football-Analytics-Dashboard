
import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Football Analytics",
    page_icon="⚽",
    layout="wide"
)

# ---------------- CUSTOM DESIGN ----------------
st.markdown("""
<style>
.stApp {
    background-color: #0b1220;
    color: white;
}
[data-testid="stSidebar"] {
    background-color: #111c2e;
}
.metric-card {
    background: linear-gradient(135deg, #172b45, #203b55);
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #29445f;
}
.metric-label {
    color: #aabbd0;
    font-size: 14px;
}
.metric-value {
    color: #ffffff;
    font-size: 30px;
    font-weight: bold;
}
h1, h2, h3 {
    color: #ffffff !important;
}
</style>
""", unsafe_allow_html=True)

# ---------------- LOAD DATA ----------------
df = pd.read_csv("football_players.csv")

# ---------------- HEADER ----------------
st.title("⚽ FOOTBALL ANALYTICS")
st.caption("Player Performance | Team Statistics | Match Insights")
st.info("Note: This dashboard uses illustrative sample statistics, not verified real-world season data.")

st.divider()

# ---------------- SIDEBAR ----------------
st.sidebar.title("⚙️ Dashboard Filters")

team_options = ["All Teams"] + sorted(df["Team"].unique())
position_options = ["All Positions"] + sorted(df["Position"].unique())

selected_team = st.sidebar.selectbox("Select Team", team_options)
selected_position = st.sidebar.selectbox("Select Position", position_options)

min_rating, max_rating = st.sidebar.slider(
    "Player Rating",
    float(df["Rating"].min()),
    float(df["Rating"].max()),
    (float(df["Rating"].min()), float(df["Rating"].max()))
)

# ---------------- FILTER DATA ----------------
filtered_df = df.copy()

if selected_team != "All Teams":
    filtered_df = filtered_df[filtered_df["Team"] == selected_team]

if selected_position != "All Positions":
    filtered_df = filtered_df[filtered_df["Position"] == selected_position]

filtered_df = filtered_df[
    (filtered_df["Rating"] >= min_rating) &
    (filtered_df["Rating"] <= max_rating)
]

# ---------------- KPI SECTION ----------------
st.subheader("📊 Performance Overview")

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">TOTAL PLAYERS</div>
        <div class="metric-value">{len(filtered_df)}</div>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">TOTAL GOALS</div>
        <div class="metric-value">{filtered_df['Goals'].sum()}</div>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">TOTAL ASSISTS</div>
        <div class="metric-value">{filtered_df['Assists'].sum()}</div>
    </div>
    """, unsafe_allow_html=True)

with c4:
    avg_rating = filtered_df["Rating"].mean()
    rating_text = f"{avg_rating:.2f}" if not filtered_df.empty else "N/A"
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">AVERAGE RATING</div>
        <div class="metric-value">{rating_text}</div>
    </div>
    """, unsafe_allow_html=True)

st.divider()

if filtered_df.empty:
    st.warning("No players match the selected filters. Please change your filters.")
    st.stop()

# ---------------- PLAYER PERFORMANCE ----------------
st.subheader("🏆 Top Player Performance")

top_players = filtered_df.nlargest(10, "Goals")

fig1 = px.bar(
    top_players.sort_values("Goals"),
    x="Goals",
    y="Player",
    orientation="h",
    color="Goals",
    color_continuous_scale="teal",
    text="Goals",
    title="Top 10 Goal Scorers"
)

fig1.update_layout(
    template="plotly_dark",
    paper_bgcolor="#0b1220",
    plot_bgcolor="#111c2e",
    height=450,
    coloraxis_showscale=False
)

st.plotly_chart(fig1, width="stretch")

# ---------------- GOALS AND ASSISTS ----------------
st.subheader("⚡ Goals vs Assists Analysis")

fig2 = px.scatter(
    filtered_df,
    x="Goals",
    y="Assists",
    size="Rating",
    color="Position",
    hover_name="Player",
    hover_data=["Team", "Matches", "Rating"],
    title="Player Attacking Contribution",
    size_max=35
)

fig2.update_layout(
    template="plotly_dark",
    paper_bgcolor="#0b1220",
    plot_bgcolor="#111c2e",
    height=450
)

st.plotly_chart(fig2, width="stretch")

# ---------------- TEAM ANALYSIS ----------------
st.subheader("🏟️ Team Performance Analysis")

team_stats = filtered_df.groupby("Team", as_index=False).agg(
    Total_Goals=("Goals", "sum"),
    Total_Assists=("Assists", "sum"),
    Players=("Player", "count")
)

fig3 = px.bar(
    team_stats.sort_values("Total_Goals"),
    x="Total_Goals",
    y="Team",
    orientation="h",
    color="Total_Goals",
    text="Total_Goals",
    title="Goals by Team"
)

fig3.update_layout(
    template="plotly_dark",
    paper_bgcolor="#0b1220",
    plot_bgcolor="#111c2e",
    height=450,
    coloraxis_showscale=False
)

st.plotly_chart(fig3, width="stretch")

# ---------------- POSITION ANALYSIS ----------------
st.subheader("📌 Position-wise Analysis")

position_stats = filtered_df.groupby("Position", as_index=False).agg(
    Goals=("Goals", "sum"),
    Assists=("Assists", "sum")
)

fig4 = px.pie(
    position_stats,
    names="Position",
    values="Goals",
    hole=0.5,
    title="Goal Distribution by Position"
)

fig4.update_layout(
    template="plotly_dark",
    paper_bgcolor="#0b1220",
    height=400
)

st.plotly_chart(fig4, width="stretch")

# ---------------- PLAYER RATING ----------------
st.subheader("⭐ Player Rating Comparison")

fig5 = px.bar(
    filtered_df.sort_values("Rating", ascending=False),
    x="Player",
    y="Rating",
    color="Rating",
    text="Rating",
    title="Player Ratings",
    color_continuous_scale="Viridis"
)

fig5.update_layout(
    template="plotly_dark",
    paper_bgcolor="#0b1220",
    plot_bgcolor="#111c2e",
    height=450,
    coloraxis_showscale=False
)

st.plotly_chart(fig5, width="stretch")

# ---------------- DATA TABLE ----------------
st.subheader("📋 Complete Player Statistics")

st.dataframe(
    filtered_df.sort_values("Rating", ascending=False),
    width="stretch",
    hide_index=True
)

# ---------------- DOWNLOAD ----------------
csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇️ Download Player Data",
    data=csv_data,
    file_name="football_analytics_data.csv",
    mime="text/csv"
)

st.divider()

st.caption("Football Analytics Dashboard | Built with Python, Streamlit, Pandas & Plotly")
