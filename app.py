import streamlit as st
import pandas as pd
import plotly.express as px

# ── Page config ──
st.set_page_config(
    page_title="La Lacune — Lancôme Whitespace Engine",
    layout="wide"
)

# ── Styling ──
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,600;1,400&family=Lato:wght@300;400;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Lato', sans-serif;
        font-weight: 300;
    }
    h1, h2, h3 {
        font-family: 'Cormorant Garamond', serif !important;
        color: #8B1A4A;
        letter-spacing: 0.04em;
    }
    h1 { font-size: 3rem !important; font-weight: 600 !important; }
    h2 { font-size: 2rem !important; }
    h3 { font-size: 1.5rem !important; }
    .main { background-color: #fdf6f9; }
    p, div, span, label {
        font-family: 'Lato', sans-serif !important;
        font-weight: 300;
        color: #2C2C2C;
    }
    .stMetric label {
        font-family: 'Cormorant Garamond', serif !important;
        font-size: 1rem !important;
        color: #8B1A4A !important;
        letter-spacing: 0.05em;
    }
    .stMetric [data-testid="metric-container"] {
        background: white;
        border: 1px solid #D4A0B8;
        border-radius: 4px;
        padding: 16px;
    }
    .stTabs [data-baseweb="tab"] {
        font-family: 'Lato', sans-serif !important;
        font-weight: 400;
        letter-spacing: 0.05em;
        color: #8B1A4A;
    }
</style>
""", unsafe_allow_html=True)

# ── Load data ──
@st.cache_data
def load_data():
    reviews = pd.read_csv("data/lancome_reviews_clean.csv")
    desires = pd.read_csv("data/lancome_desires_clustered.csv")
    return reviews, desires

reviews, desires = load_data()

# ── Cluster labels ──
cluster_labels = {
    0: "Sensitive Skin — Breakout Risk",
    1: "Clean & Cruelty-Free Formulas",
    2: "Discovery Gap — Low Awareness",
    3: "Glow + Hydration for Dry Skin",
    4: "Lightweight Anti-Aging",
    5: "Long-Lasting / Value",
    6: "Fragrance & Packaging Concerns",
    7: "Routine-Friendly Hydration"
}

desires["cluster_label"] = desires["cluster"].map(cluster_labels)

# ── Header ──
st.markdown("### A Product Whitespace Discovery Engine for Lancôme")
st.markdown("---")

# ── Top metrics ──
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("Total Lancôme Reviews", f"{len(reviews):,}")
with col2:
    st.metric("Desire Language Detected", f"{len(desires):,}")
with col3:
    st.metric("Whitespace Clusters", "8")
with col4:
    st.metric("Avg Rating", f"{reviews['rating'].mean():.2f} ⭐")

st.markdown("---")

# ── Tabs ──
tab1, tab2, tab3 = st.tabs(["Gap Map", "Trending Desires", "Opportunity Brief"])

# ── TAB 1: Gap Map ──
with tab1:
    st.markdown("## Whitespace Gap Map")
    st.markdown("Each bubble is a cluster of consumer desires. Bigger = more reviews expressing that desire.")

    cluster_summary = desires.groupby("cluster_label").agg(
        review_count=("review_text", "count"),
        avg_rating=("rating", "mean")
    ).reset_index()

    fig = px.scatter(
        cluster_summary,
        x="avg_rating",
        y="review_count",
        size="review_count",
        color="cluster_label",
        hover_name="cluster_label",
        text="cluster_label",
        size_max=80,
        color_discrete_sequence=px.colors.qualitative.Set2,
        labels={
            "avg_rating": "Average Rating (lower = more frustration)",
            "review_count": "Number of Desire Reviews (higher = stronger signal)"
        }
    )
    fig.update_traces(textposition="top center")
    fig.update_layout(
        height=550,
        showlegend=False,
        plot_bgcolor="white",
        paper_bgcolor="#fdf6f9",
        font=dict(family="Lato, sans-serif", size=12, color="#2C2C2C")
    )
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("### All Clusters Ranked by Volume")
    cluster_summary_sorted = cluster_summary.sort_values("review_count", ascending=False)
    st.dataframe(cluster_summary_sorted, use_container_width=True)

# ── TAB 2: Trending Desires ──
with tab2:
    st.markdown("## Desire Volume by Cluster")
    st.markdown("Which unmet needs have the most consumer voices behind them?")

    fig2 = px.bar(
        cluster_summary.sort_values("review_count", ascending=True),
        x="review_count",
        y="cluster_label",
        orientation="h",
        color="review_count",
        color_continuous_scale=["#F5E6EE", "#8B1A4A"],
        labels={"review_count": "Number of Reviews", "cluster_label": "Desire Cluster"}
    )
    fig2.update_layout(
        height=500,
        plot_bgcolor="white",
        paper_bgcolor="#fdf6f9",
        coloraxis_showscale=False,
        font=dict(family="Lato, sans-serif", size=12, color="#2C2C2C")
    )
    st.plotly_chart(fig2, use_container_width=True)

    st.markdown("### Browse Desire Reviews by Cluster")
    selected = st.selectbox("Select a cluster to explore:", list(cluster_labels.values()))
    filtered = desires[desires["cluster_label"] == selected][["product_name", "rating", "review_text"]]
    st.dataframe(
        filtered.head(20),
        use_container_width=True,
        height=600,
        column_config={
            "product_name": st.column_config.TextColumn("Product", width="medium"),
            "rating": st.column_config.NumberColumn("Rating", width="small"),
            "review_text": st.column_config.TextColumn("Review", width="large"),
        }
    )

# ── TAB 3: Opportunity Brief ──
with tab3:
    st.markdown("## 📋 Product Opportunity Brief")
    st.markdown("Auto-generated from the highest-signal whitespace cluster.")
    st.markdown("---")

    top_cluster = cluster_summary.sort_values("review_count", ascending=False).iloc[0]
    top_reviews = desires[desires["cluster_label"] == top_cluster["cluster_label"]]["review_text"].head(3).tolist()

    st.markdown(f"### Opportunity: **{top_cluster['cluster_label']}**")

    col1, col2 = st.columns(2)
    with col1:
        st.metric("Consumer Voices", int(top_cluster["review_count"]))
    with col2:
        st.metric("Average Rating", f"{top_cluster['avg_rating']:.2f} ⭐")

    st.markdown("#### What consumers are saying:")
    for r in top_reviews:
        st.markdown(f"> _{r[:300]}..._")

    st.markdown("#### Strategic Recommendation:")
    st.info(
        f"**Gap Identified:** '{top_cluster['cluster_label']}' represents the highest-volume "
        f"unmet desire in Lancôme's current consumer base with {int(top_cluster['review_count'])} "
        f"desire-language reviews.\n\n"
        f"**Product Concept:** A Lancôme formula specifically addressing this need, "
        f"positioned within their existing luxury skincare line.\n\n"
        f"**Suggested Next Step:** Cross-reference with Google Trends data and "
        f"competitive catalog analysis to validate market whitespace before briefing the product team."
    )

    st.markdown("---")
    st.caption("La Lacune — Built by Dhwani Jain  |  Data source: Sephora Reviews Dataset")
