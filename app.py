import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Video Game Sales Dashboard", layout="wide")


@st.cache_data
def load_data():
    df = pd.read_csv("vgsales.csv")
    df["Publisher"] = df["Publisher"].fillna("Unknown")
    df["Year"] = pd.to_numeric(df["Year"], errors="coerce")
    df = df.dropna(subset=["Year"])
    df["Year"] = df["Year"].astype(int)
    return df


df = load_data()

st.title("🎮 Video Game Sales Dashboard")
st.write(
    "Explore 16,000+ video games sold worldwide (1980–2020): which genres, "
    "platforms and regions sell the most. Data: Video Game Sales dataset (Kaggle / VGChartz)."
)

# ---------------- Sidebar filters ----------------
st.sidebar.header("Filters")

genre_options = ["All"] + sorted(df["Genre"].unique().tolist())
genre = st.sidebar.selectbox("Genre", genre_options)

platform_options = ["All"] + sorted(df["Platform"].unique().tolist())
platform = st.sidebar.selectbox("Platform", platform_options)

year_min, year_max = int(df["Year"].min()), int(df["Year"].max())
year_range = st.sidebar.slider("Release year", year_min, year_max, (year_min, year_max))

filtered = df.copy()
if genre != "All":
    filtered = filtered[filtered["Genre"] == genre]
if platform != "All":
    filtered = filtered[filtered["Platform"] == platform]
filtered = filtered[(filtered["Year"] >= year_range[0]) & (filtered["Year"] <= year_range[1])]

# ---------------- Key numbers ----------------
top_game = filtered.loc[filtered["Global_Sales"].idxmax()] if not filtered.empty else None

col1, col2, col3, col4 = st.columns(4)
col1.metric("Games", f"{len(filtered):,}")
col2.metric("Total global sales", f"{filtered['Global_Sales'].sum():,.1f}M")
col3.metric("Average global sales", f"{filtered['Global_Sales'].mean():.2f}M")
col4.metric(
    "Best-selling game",
    top_game["Name"] if top_game is not None else "-",
    f"{top_game['Global_Sales']:.1f}M" if top_game is not None else None,
)

# ---------------- Graphs ----------------
st.subheader("Total global sales by genre")
genre_total = (
    filtered.groupby("Genre")["Global_Sales"].sum().sort_values(ascending=True).reset_index()
)
fig_genre = px.bar(genre_total, x="Global_Sales", y="Genre", orientation="h",
                   labels={"Global_Sales": "Total global sales (millions)", "Genre": ""})
st.plotly_chart(fig_genre, width="stretch")
st.caption("Action leads total sales, mostly because it has the most games released.")

st.subheader("Distribution of global sales per game")
fig_hist = px.histogram(filtered, x="Global_Sales", nbins=50,
                        labels={"Global_Sales": "Global sales (millions)", "count": "Number of games"})
st.plotly_chart(fig_hist, width="stretch")
st.caption("Most games sell very little; a small number of hits sell tens of millions.")

col_a, col_b = st.columns(2)

with col_a:
    st.subheader("NA sales vs Global sales")
    fig_scatter = px.scatter(filtered, x="NA_Sales", y="Global_Sales", opacity=0.4,
                             labels={"NA_Sales": "NA sales (millions)",
                                     "Global_Sales": "Global sales (millions)"})
    st.plotly_chart(fig_scatter, width="stretch")
    st.caption("Very strong relationship (correlation 0.94): North America decides global success.")

with col_b:
    st.subheader("Correlation heatmap — regional sales")
    corr = filtered[["NA_Sales", "EU_Sales", "JP_Sales", "Other_Sales", "Global_Sales"]].corr()
    fig_heat = px.imshow(corr, text_auto=".2f", color_continuous_scale="Blues",
                         labels={"color": "Correlation"})
    st.plotly_chart(fig_heat, width="stretch")
    st.caption("Japan correlates the least with global sales (0.61) — its tastes are different.")

st.subheader("Total global sales by release year")
year_total = filtered.groupby("Year")["Global_Sales"].sum().reset_index()
fig_year = px.line(year_total, x="Year", y="Global_Sales",
                   labels={"Global_Sales": "Total global sales (millions)", "Year": "Release year"})
st.plotly_chart(fig_year, width="stretch")
st.caption("Global sales peaked in 2008, in the Wii / DS / PS2 era.")

st.subheader("Average global sales per game, by genre")
genre_mean = (
    df.groupby("Genre")["Global_Sales"].mean().sort_values(ascending=False).reset_index()
)
fig_mean = px.bar(genre_mean, x="Genre", y="Global_Sales",
                  labels={"Global_Sales": "Average global sales (millions)", "Genre": ""})
st.plotly_chart(fig_mean, width="stretch")
st.caption("Per game, Platform titles earn the most on average (0.95M) — Action only averages 0.53M.")

# ---------------- Raw data ----------------
if st.checkbox("Show raw data"):
    st.dataframe(filtered)

# ---------------- Findings ----------------
st.subheader("Key findings")
st.markdown(
    """
1. **A few hits dominate.** Half of all games sell 0.17M or less, while Wii Sports alone sold 82.74M.
2. **North America decides global success** (correlation 0.94 with global sales). Europe moves with NA (0.77), Japan is different (0.61) — and Japan is the only region where Role-Playing games beat their North America average.
3. **Platform games earn the most per game (0.95M average)**, even though Action releases the most games. The PS2 is the top platform overall with 1,233.5M total sales, and Nintendo is the top publisher (1,784.4M).

**Suggestion:** a new studio should aim a Platform or Shooter game at North America and Europe first instead of joining the crowded Action genre — and give Japan its own plan for RPGs.
"""
)
