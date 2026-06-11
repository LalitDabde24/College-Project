import streamlit as st
import pandas as pd
import plotly.express as px



st.set_page_config(
    page_title="IPL Analysis & Prediction Dashboard",
    page_icon="🏏",
    layout="wide"
)

#-DARK THEME-

st.markdown("""
<style>
.stMetric {
    background-color: white;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #dcdcdc;
    box-shadow: 0px 2px 8px rgba(0,0,0,0.1);
}
</style>
""", unsafe_allow_html=True)


@st.cache_data
def load_data():
    matches = pd.read_csv("matches.csv")
    deliveries = pd.read_csv("deliveries.csv")
    return matches, deliveries

matches, deliveries = load_data()
# -- SIDEBAR ---

st.sidebar.title("🏏 IPL Dashboard")

menu = st.sidebar.radio(
    "Select Analysis",
    [
        "Dashboard",
        "Season Analysis",
        "Team Analysis",
        "Toss Analysis",
        "Batting Analysis",
        "Venue Analysis",
        "Orange Cap",
        "Purple Cap",
        "Team Comparison",
        "Win Prediction"
    ]
)

st.sidebar.markdown("---")

st.sidebar.info(
    """
🏏 IPL Data Analysis & Prediction System

Developed Using:
• Python
• Streamlit
• Pandas
• Plotly

"""
)



if menu == "Dashboard":

    st.title("🏏 IPL Analysis & Prediction Dashboard")

    total_matches = matches.shape[0]
    total_seasons = matches["season"].nunique()
    total_teams = len(pd.unique(matches[['team1','team2']].values.ravel()))
    total_runs = deliveries["total_runs"].sum()

    total_sixes = len(
        deliveries[deliveries["batsman_runs"] == 6]
    )

    

    c1, c2, c3, c4, c5 = st.columns(5)

    with c1:
        st.markdown(f"""
        <div style='background:#3B82F6;color:white;
        padding:20px;border-radius:15px;text-align:center'>
        <h4>Total Matches</h4>
        <h2>{total_matches}</h2>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown(f"""
        <div style='background:#10B981;color:white;
        padding:20px;border-radius:15px;text-align:center'>
        <h4>Total Seasons</h4>
        <h2>{total_seasons}</h2>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown(f"""
        <div style='background:#F59E0B;color:white;
        padding:20px;border-radius:15px;text-align:center'>
        <h4>Total Teams</h4>
        <h2>{total_teams}</h2>
        </div>
        """, unsafe_allow_html=True)

    with c4:
        st.markdown(f"""
        <div style='background:#EF4444;color:white;
        padding:20px;border-radius:15px;text-align:center'>
        <h4>Total Runs</h4>
        <h2>{int(total_runs)}</h2>
        </div>
        """, unsafe_allow_html=True)

    with c5:
        st.markdown(f"""
        <div style='background:#8B5CF6;color:white;
        padding:20px;border-radius:15px;text-align:center'>
        <h4>Total Sixes</h4>
        <h2>{total_sixes}</h2>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    st.info(
        f"🏏 IPL Dashboard | {total_matches} Matches | {total_seasons} Seasons | {total_teams} Teams"
    )

    # == CHARTS ==

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("📅 Matches Per Season")

        season_count = matches["season"].value_counts().sort_index()

        fig = px.bar(
            x=season_count.index,
            y=season_count.values,
            color=season_count.values,
            color_continuous_scale="Viridis"
        )

        fig.update_layout(
            xaxis_title="Season",
            yaxis_title="Matches"
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:

        st.subheader("🏆 Top Winning Teams")

        winners = matches["winner"].value_counts().head(10)

        fig2 = px.bar(
            x=winners.index,
            y=winners.values,
            color=winners.values,
            color_continuous_scale="Turbo"
        )

        fig2.update_layout(
            xaxis_title="Team",
            yaxis_title="Wins"
        )

        st.plotly_chart(fig2, use_container_width=True)

    # == PIE CHART ==

    st.subheader("🏏 Match Results Overview")

    result_data = matches["result"].value_counts().reset_index()

    result_data.columns = ["Result", "Count"]

    fig3 = px.pie(
        result_data,
        names="Result",
        values="Count",
        hole=0.5
    )

    st.plotly_chart(fig3, use_container_width=True)



elif menu == "Season Analysis":

    st.title("📅 Season Analysis")

    season = st.selectbox(
        "Select Season",
        sorted(matches["season"].unique())
    )

    season_data = matches[matches["season"] == season]

    st.metric("Matches Played", len(season_data))

    st.dataframe(season_data)


elif menu == "Team Analysis":

    st.title("🏆 Team Performance Dashboard")

    # Team List
    teams = sorted(
        list(
            set(matches["team1"].dropna())
        )
    )

    selected_team = st.selectbox(
        "Select Team",
        teams
    )

    # Overall Wins
    total_wins = len(
        matches[matches["winner"] == selected_team]
    )

    # Matches Played
    matches_played = len(
        matches[
            (matches["team1"] == selected_team)
            |
            (matches["team2"] == selected_team)
        ]
    )

    # Win Percentage
    win_percent = round(
        (total_wins / matches_played) * 100,
        2
    ) if matches_played > 0 else 0

    # KPI Cards

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown(f"""
        <div style='background:#3B82F6;
        color:white;
        padding:20px;
        border-radius:15px;
        text-align:center'>
        <h4>Matches Played</h4>
        <h2>{matches_played}</h2>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown(f"""
        <div style='background:#10B981;
        color:white;
        padding:20px;
        border-radius:15px;
        text-align:center'>
        <h4>Total Wins</h4>
        <h2>{total_wins}</h2>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown(f"""
        <div style='background:#F59E0B;
        color:white;
        padding:20px;
        border-radius:15px;
        text-align:center'>
        <h4>Win %</h4>
        <h2>{win_percent}%</h2>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # Team Overall Ranking

    st.subheader("🏆 IPL Team Rankings")

    winners = matches["winner"].value_counts().head(10)

    fig = px.bar(
        x=winners.index,
        y=winners.values,
        color=winners.values,
        color_continuous_scale="Turbo"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.markdown("---")

    # Season-wise Performance

    st.subheader("📅 Season Wise Wins")

    season_wins = matches[
        matches["winner"] == selected_team
    ]["season"].value_counts().sort_index()

    if len(season_wins) > 0:

        fig2 = px.line(
            x=season_wins.index,
            y=season_wins.values,
            markers=True
        )

        fig2.update_layout(
            xaxis_title="Season",
            yaxis_title="Wins"
        )

        st.plotly_chart(
            fig2,
            use_container_width=True
        )

    st.markdown("---")

    # Venues

    st.subheader("🏟 Top Venues For Team")

    team_matches = matches[
        (matches["team1"] == selected_team)
        |
        (matches["team2"] == selected_team)
    ]

    venue_count = team_matches["venue"] \
        .value_counts() \
        .head(10)

    fig3 = px.pie(
        names=venue_count.index,
        values=venue_count.values,
        hole=0.5
    )

    st.plotly_chart(
        fig3,
        use_container_width=True
    )

    st.markdown("---")

    # Match Details

    st.subheader("📋 Team Match Records")

    st.dataframe(
        team_matches[
            [
                "season",
                "team1",
                "team2",
                "winner",
                "venue"
            ]
        ],
        use_container_width=True
    )



elif menu == "Toss Analysis":

    st.title("🎯 Toss Impact Analysis")

    total_matches = len(matches)

    toss_win_match_win = len(
        matches[matches["toss_winner"] == matches["winner"]]
    )

    toss_win_match_lose = len(
        matches[matches["toss_winner"] != matches["winner"]]
    )

    win_percent = round(
        (toss_win_match_win / total_matches) * 100,
        2
    )

    lose_percent = round(
        (toss_win_match_lose / total_matches) * 100,
        2
    )

    # -- KPI CARDS --

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(f"""
        <div style="
        background:#dbeafe;
        padding:20px;
        border-radius:15px;
        text-align:center;">
        <h4>🏏 Total Matches</h4>
        <h2>{total_matches}</h2>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div style="
        background:#dcfce7;
        padding:20px;
        border-radius:15px;
        text-align:center;">
        <h4>🎯 Toss Impact</h4>
        <h2>{win_percent}%</h2>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div style="
        background:#dbeafe;
        padding:20px;
        border-radius:15px;
        text-align:center;">
        <h4>🏆 Won After Toss</h4>
        <h2>{toss_win_match_win}</h2>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown(f"""
        <div style="
        background:#ffedd5;
        padding:20px;
        border-radius:15px;
        text-align:center;">
        <h4>❌ Lost After Toss</h4>
        <h2>{toss_win_match_lose}</h2>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # -- DONUT CHART --

    fig = px.pie(
        names=[
            "Win (Toss Won)",
            "Lose (Toss Lost)"
        ],
        values=[
            toss_win_match_win,
            toss_win_match_lose
        ],
        hole=0.60,
        color=[
            "Win (Toss Won)",
            "Lose (Toss Lost)"
        ],
        color_discrete_map={
            "Win (Toss Won)": "#0066ff",
            "Lose (Toss Lost)": "#ff7a00"
        }
    )

    fig.update_traces(
        textinfo="percent+label"
    )

    fig.update_layout(
        title="Toss Impact Overview"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.markdown("---")

    # -- TEAM WISE TOSS WINS --

    st.subheader("🏆 Team Wise Toss Wins")

    toss = matches["toss_winner"].value_counts().reset_index()

    toss.columns = [
        "Team",
        "Toss Wins"
    ]

    fig2 = px.bar(
        toss.head(10),
        x="Team",
        y="Toss Wins",
        title="Top 10 Teams by Toss Wins",
        color="Toss Wins"
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

    # -- TOSS DECISION --

    st.subheader("📊 Toss Decision Analysis")

    decision = matches["toss_decision"].value_counts().reset_index()

    decision.columns = [
        "Decision",
        "Count"
    ]

    fig3 = px.bar(
        decision,
        x="Decision",
        y="Count",
        color="Decision",
        title="Bat vs Field Decision"
    )

    st.plotly_chart(
        fig3,
        use_container_width=True
    )

    # -- SUMMARY --

    st.markdown(f"""
    <div style="
    background:#f8fafc;
    padding:20px;
    border-radius:15px;
    border:1px solid #e5e7eb;">
    <h3>📋 Summary</h3>
    <p><b>Toss Win Impact:</b> {win_percent}%</p>
    <p><b>Won After Toss:</b> {toss_win_match_win}</p>
    <p><b>Lost After Toss:</b> {toss_win_match_lose}</p>
    </div>
    """, unsafe_allow_html=True)


elif menu == "Batting Analysis":

    st.title("🏏 Advanced Batting Analysis")

    total_runs = deliveries["batsman_runs"].sum()

    total_sixes = len(
        deliveries[deliveries["batsman_runs"] == 6]
    )

    total_fours = len(
        deliveries[deliveries["batsman_runs"] == 4]
    )

    total_batsmen = deliveries["batter"].nunique()

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(f"""
        <div style='background:#FFE5B4;padding:20px;
        border-radius:15px;text-align:center'>
        <h4>Total Runs</h4>
        <h2>{total_runs}</h2>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div style='background:#FFB6C1;padding:20px;
        border-radius:15px;text-align:center'>
        <h4>Total Sixes</h4>
        <h2>{total_sixes}</h2>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div style='background:#ADD8E6;padding:20px;
        border-radius:15px;text-align:center'>
        <h4>Total Fours</h4>
        <h2>{total_fours}</h2>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown(f"""
        <div style='background:#90EE90;padding:20px;
        border-radius:15px;text-align:center'>
        <h4>Total Batsmen</h4>
        <h2>{total_batsmen}</h2>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    st.subheader("🟠 Orange Cap Leaderboard")

    runs = deliveries.groupby(
        "batter"
    )["batsman_runs"].sum().sort_values(
        ascending=False
    ).head(10)

    runs_df = runs.reset_index()
    runs_df.columns = ["Player", "Runs"]

    runs_df.insert(0, "Rank", range(1, len(runs_df)+1))

    col1, col2 = st.columns([1,2])

    with col1:
        st.dataframe(
            runs_df,
            hide_index=True,
            use_container_width=True
        )

    with col2:
        fig = px.bar(
            runs_df,
            x="Player",
            y="Runs",
            color="Runs",
            color_continuous_scale="Oranges",
            title="🏆 Top Run Scorers"
        )
        st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    st.subheader("💥 Top Six Hitters")

    sixes = deliveries[
        deliveries["batsman_runs"] == 6
    ]

    six_df = sixes.groupby(
        "batter"
    ).size().sort_values(
        ascending=False
    ).head(10).reset_index()

    six_df.columns = ["Player", "Sixes"]

    fig2 = px.bar(
        six_df,
        x="Player",
        y="Sixes",
        color="Sixes",
        color_continuous_scale="Reds",
        title="💥 Most Sixes"
    )

    st.plotly_chart(fig2, use_container_width=True)

    st.markdown("---")

    st.subheader("🏏 Top Four Hitters")

    fours = deliveries[
        deliveries["batsman_runs"] == 4
    ]

    four_df = fours.groupby(
        "batter"
    ).size().sort_values(
        ascending=False
    ).head(10).reset_index()

    four_df.columns = ["Player", "Fours"]

    fig3 = px.bar(
        four_df,
        x="Player",
        y="Fours",
        color="Fours",
        color_continuous_scale="Blues",
        title="🏏 Most Fours"
    )

    st.plotly_chart(fig3, use_container_width=True)

    st.markdown("---")

    st.subheader("🔍 Player Analysis")

    players = sorted(
        deliveries["batter"].dropna().unique()
    )

    selected_player = st.selectbox(
        "Select Player",
        players
    )

    player_data = deliveries[
        deliveries["batter"] == selected_player
    ]

    player_runs = player_data["batsman_runs"].sum()

    player_sixes = len(
        player_data[player_data["batsman_runs"] == 6]
    )

    player_fours = len(
        player_data[player_data["batsman_runs"] == 4]
    )

    c1, c2, c3 = st.columns(3)

    c1.metric("Runs", player_runs)
    c2.metric("Sixes", player_sixes)
    c3.metric("Fours", player_fours)



elif menu == "Venue Analysis":

    st.title("🏟 Venue Analysis Dashboard")

    total_venues = matches["venue"].nunique()

    top_venue = matches["venue"].value_counts().idxmax()

    top_venue_matches = matches["venue"].value_counts().max()

    c1, c2, c3 = st.columns(3)

    c1.metric("Total Venues", total_venues)
    c2.metric("Most Used Venue", top_venue)
    c3.metric("Matches Played", top_venue_matches)

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("🏟 Top 10 Venues")

        venue = matches["venue"].value_counts().head(10)

        fig = px.bar(
            x=venue.index,
            y=venue.values,
            color=venue.values,
            color_continuous_scale="Turbo"
        )

        fig.update_layout(
            xaxis_title="Venue",
            yaxis_title="Matches"
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:

        st.subheader("🥧 Venue Distribution")

        venue_pie = matches["venue"].value_counts().head(10)

        fig2 = px.pie(
            names=venue_pie.index,
            values=venue_pie.values,
            hole=0.5
        )

        st.plotly_chart(fig2, use_container_width=True)

    st.markdown("---")

    st.subheader("📍 City Wise Matches")

    city = matches["city"].value_counts().head(10)

    fig3 = px.bar(
        x=city.index,
        y=city.values,
        color=city.values,
        color_continuous_scale="Blues"
    )

    fig3.update_layout(
        xaxis_title="City",
        yaxis_title="Matches"
    )

    st.plotly_chart(fig3, use_container_width=True)

    st.markdown("---")

    st.subheader("📋 Venue Leaderboard")

    venue_df = matches["venue"].value_counts().head(15).reset_index()

    venue_df.columns = ["Venue", "Matches"]

    venue_df.insert(0, "Rank", range(1, len(venue_df)+1))

    st.dataframe(
        venue_df,
        hide_index=True,
        use_container_width=True
    )


elif menu == "Orange Cap":

    st.title("🟠 Orange Cap Dashboard")

    orange = deliveries.groupby(
        "batter"
    )["batsman_runs"].sum().sort_values(
        ascending=False
    ).head(20)

    orange_df = orange.reset_index()
    orange_df.columns = ["Player", "Runs"]

    # Winner Cards
    top_player = orange_df.iloc[0]["Player"]
    top_runs = orange_df.iloc[0]["Runs"]

    c1, c2 = st.columns(2)

    with c1:
        st.markdown(f"""
        <div style='background:#FFA500;
        color:white;
        padding:20px;
        border-radius:15px;
        text-align:center'>
        <h3>🧢 Orange Cap Holder</h3>
        <h2>{top_player}</h2>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown(f"""
        <div style='background:#FF6B35;
        color:white;
        padding:20px;
        border-radius:15px;
        text-align:center'>
        <h3>🏏 Total Runs</h3>
        <h2>{top_runs}</h2>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # Top 3 Players
    st.subheader("🥇 Top 3 Run Scorers")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.success(
            f"🥇 {orange_df.iloc[0]['Player']}  ({orange_df.iloc[0]['Runs']} Runs)"
        )

    with col2:
        st.info(
            f"🥈 {orange_df.iloc[1]['Player']}  ({orange_df.iloc[1]['Runs']} Runs)"
        )

    with col3:
        st.warning(
            f"🥉 {orange_df.iloc[2]['Player']}  ({orange_df.iloc[2]['Runs']} Runs)"
        )

    st.markdown("---")

    # Leaderboard
    st.subheader("🏆 Orange Cap Leaderboard")

    orange_df.insert(
        0,
        "Rank",
        range(1, len(orange_df)+1)
    )

    st.dataframe(
        orange_df,
        hide_index=True,
        use_container_width=True
    )

    st.markdown("---")

    # Chart
    fig = px.bar(
        orange_df.head(10),
        x="Player",
        y="Runs",
        color="Runs",
        color_continuous_scale="Oranges",
        title="Top 10 Run Scorers"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )



elif menu == "Purple Cap":

    st.title("🟣 Purple Cap Dashboard")

    if "player_dismissed" in deliveries.columns:

        wickets = deliveries[
            deliveries["player_dismissed"].notna()
        ]

        wickets = wickets.groupby(
            "bowler"
        ).size().sort_values(
            ascending=False
        ).head(20)

        purple_df = wickets.reset_index()
        purple_df.columns = ["Bowler", "Wickets"]

        # Winner Cards
        top_bowler = purple_df.iloc[0]["Bowler"]
        top_wickets = purple_df.iloc[0]["Wickets"]

        c1, c2 = st.columns(2)

        with c1:
            st.markdown(f"""
            <div style='background:#8B5CF6;
            color:white;
            padding:20px;
            border-radius:15px;
            text-align:center'>
            <h3>🧢 Purple Cap Holder</h3>
            <h2>{top_bowler}</h2>
            </div>
            """, unsafe_allow_html=True)

        with c2:
            st.markdown(f"""
            <div style='background:#6D28D9;
            color:white;
            padding:20px;
            border-radius:15px;
            text-align:center'>
            <h3>🎯 Total Wickets</h3>
            <h2>{top_wickets}</h2>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("---")

        # Top 3 Bowlers
        st.subheader("🥇 Top 3 Wicket Takers")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.success(
                f"🥇 {purple_df.iloc[0]['Bowler']} ({purple_df.iloc[0]['Wickets']} Wickets)"
            )

        with col2:
            st.info(
                f"🥈 {purple_df.iloc[1]['Bowler']} ({purple_df.iloc[1]['Wickets']} Wickets)"
            )

        with col3:
            st.warning(
                f"🥉 {purple_df.iloc[2]['Bowler']} ({purple_df.iloc[2]['Wickets']} Wickets)"
            )

        st.markdown("---")

        # Leaderboard
        st.subheader("🏆 Purple Cap Leaderboard")

        purple_df.insert(
            0,
            "Rank",
            range(1, len(purple_df)+1)
        )

        st.dataframe(
            purple_df,
            hide_index=True,
            use_container_width=True
        )

        st.markdown("---")

        # Chart
        fig = px.bar(
            purple_df.head(10),
            x="Bowler",
            y="Wickets",
            color="Wickets",
            color_continuous_scale="Purples",
            title="Top 10 Wicket Takers"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    else:
        st.warning("player_dismissed column not available")


elif menu == "Team Comparison":

    st.title("⚔ Team vs Team Comparison")

    teams = sorted(list(set(matches["team1"].dropna())))

    col1, col2 = st.columns(2)

    with col1:
        team1 = st.selectbox(
            "Select Team 1",
            teams
        )

    with col2:
        team2 = st.selectbox(
            "Select Team 2",
            teams,
            index=1
        )

    # Overall Wins

    team1_total_wins = len(
        matches[matches["winner"] == team1]
    )

    team2_total_wins = len(
        matches[matches["winner"] == team2]
    )

    # Head to Head

    h2h = matches[
        (
            (matches["team1"] == team1)
            &
            (matches["team2"] == team2)
        )
        |
        (
            (matches["team1"] == team2)
            &
            (matches["team2"] == team1)
        )
    ]

    total_h2h = len(h2h)

    team1_h2h_wins = len(
        h2h[h2h["winner"] == team1]
    )

    team2_h2h_wins = len(
        h2h[h2h["winner"] == team2]
    )

    # KPI Cards

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        f"{team1} Wins",
        team1_total_wins
    )

    c2.metric(
        f"{team2} Wins",
        team2_total_wins
    )

    c3.metric(
        "Head-to-Head Matches",
        total_h2h
    )

    c4.metric(
        "Winner Lead",
        abs(team1_h2h_wins - team2_h2h_wins)
    )

    st.markdown("---")

    # Head to Head Cards

    col1, col2 = st.columns(2)

    with col1:
        st.success(
            f"🏆 {team1} won {team1_h2h_wins} H2H matches"
        )

    with col2:
        st.info(
            f"🏆 {team2} won {team2_h2h_wins} H2H matches"
        )

    st.markdown("---")

    # Donut Chart

    pie_df = pd.DataFrame({
        "Team":[team1, team2],
        "Wins":[team1_h2h_wins, team2_h2h_wins]
    })

    fig = px.pie(
        pie_df,
        names="Team",
        values="Wins",
        hole=0.55,
        title="Head-to-Head Win Share"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # Comparison Chart

    compare_df = pd.DataFrame({
        "Team":[team1, team2],
        "Wins":[team1_total_wins, team2_total_wins]
    })

    fig2 = px.bar(
        compare_df,
        x="Team",
        y="Wins",
        color="Wins",
        color_continuous_scale="Turbo",
        title="Overall Team Wins"
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

    # H2H Table

    st.subheader("📋 Head-to-Head Match Details")

    st.dataframe(
        h2h[
            [
                "season",
                "team1",
                "team2",
                "winner",
                "venue"
            ]
        ],
        use_container_width=True
    )



elif menu == "Win Prediction":

    st.title("🤖 IPL Match Winner Prediction")

    teams = sorted(list(set(matches["team1"].dropna())))

    col1, col2 = st.columns(2)

    with col1:
        team1 = st.selectbox(
            "🏏 Select Team 1",
            teams
        )

    with col2:
        team2 = st.selectbox(
            "🏏 Select Team 2",
            teams,
            index=1
        )

    toss = st.selectbox(
        "🎯 Toss Winner",
        [team1, team2]
    )

    venues = sorted(matches["venue"].dropna().unique())

    venue = st.selectbox(
        "🏟 Select Venue",
        venues
    )

    st.markdown("---")

    if st.button("🚀 Predict Winner"):

        # Historical Wins
        team1_wins = len(
            matches[matches["winner"] == team1]
        )

        team2_wins = len(
            matches[matches["winner"] == team2]
        )

        # Toss Impact
        if toss == team1:
            team1_score = team1_wins + 10
            team2_score = team2_wins
        else:
            team1_score = team1_wins
            team2_score = team2_wins + 10

        total = team1_score + team2_score

        team1_prob = round(
            (team1_score / total) * 100,
            2
        )

        team2_prob = round(
            (team2_score / total) * 100,
            2
        )

        winner = (
            team1
            if team1_prob > team2_prob
            else team2
        )

        st.markdown(f"""
        <div style="
        background:#10B981;
        color:white;
        padding:25px;
        border-radius:20px;
        text-align:center;">
        <h2>🏆 Predicted Winner</h2>
        <h1>{winner}</h1>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        st.subheader("📊 Winning Probability")

        prob_df = pd.DataFrame({
            "Team":[team1, team2],
            "Probability":[team1_prob, team2_prob]
        })

        fig = px.bar(
            prob_df,
            x="Team",
            y="Probability",
            color="Probability",
            color_continuous_scale="Turbo",
            title="Winning Chances"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.subheader("📋 Match Summary")

        c1, c2, c3, c4 = st.columns(4)

        c1.metric("Team 1", team1)
        c2.metric("Team 2", team2)
        c3.metric("Venue", venue)
        c4.metric("Toss Winner", toss)

        st.info(
            f"""
            Team 1 Winning Chance: {team1_prob}%

            Team 2 Winning Chance: {team2_prob}%

            Predicted Winner: {winner}
            """
        )