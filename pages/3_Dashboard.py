import plotly.express as px
import streamlit as st

from common import (
    AUTHOR,
    DATA_LAST_REFRESHED,
    DATA_SOURCE_URL,
    LABELS,
    SEX_COLORS,
    SPECIES_COLORS,
    load_data,
    page_header,
)

st.set_page_config(page_title=f"Dashboard · {AUTHOR}", layout="wide")
page_header(
    "Penguin Measurements Dashboard",
    "Use the filters in the sidebar. The KPIs and both charts update together.",
)

# Reproducibility: source badge + last-refreshed line
st.markdown(
    f"[![Data: Palmer Penguins](https://img.shields.io/badge/data-Palmer%20Penguins-0072B2)]({DATA_SOURCE_URL})"
)
st.caption(f"Data last refreshed: {DATA_LAST_REFRESHED} (downloaded from the palmerpenguins GitHub repository)")

df = load_data()

# ---------- Filters (sidebar) ----------
with st.sidebar:
    st.header("Filters")
    species = st.multiselect("Species", list(SPECIES_COLORS), default=list(SPECIES_COLORS))
    mass_min, mass_max = int(df["body_mass_g"].min()), int(df["body_mass_g"].max())
    mass_range = st.slider("Body mass (g)", mass_min, mass_max, (mass_min, mass_max), step=50)

view = df[df["species"].isin(species) & df["body_mass_g"].between(*mass_range)]

if view.empty:
    st.warning("No penguins match these filters. Try widening them in the sidebar.")
    st.stop()

# ---------- KPIs ----------
known_sex = view[view["sex"] != "unknown"]
pct_female = (known_sex["sex"] == "female").mean() * 100 if len(known_sex) else float("nan")

k1, k2, k3, k4 = st.columns(4)
k1.metric("Penguins shown", f"{len(view):,}", help=f"Out of {len(df):,} penguins in the cleaned dataset")
k2.metric("Median body mass", f"{view['body_mass_g'].median():,.0f} g")
k3.metric("Mean flipper", f"{view['flipper_length_mm'].mean():.0f} mm")
k4.metric(
    "Female share",
    "n/a" if len(known_sex) == 0 else f"{pct_female:.0f}%",
    help="Share of females among penguins whose sex was recorded",
)

# ---------- Linked visuals ----------
left, right = st.columns(2)

with left:
    fig_scatter = px.scatter(
        view,
        x="flipper_length_mm",
        y="body_mass_g",
        color="species",
        symbol="species",
        color_discrete_map=SPECIES_COLORS,
        category_orders={"species": list(SPECIES_COLORS)},
        hover_data=["island", "sex", "year"],
        labels=LABELS,
        title="Flipper length (mm) vs body mass (g)",
    )
    st.plotly_chart(fig_scatter, width="stretch")

with right:
    summary = (
        view.groupby(["species", "sex"], as_index=False)["body_mass_g"].mean()
        .rename(columns={"body_mass_g": "mean_mass"})
    )
    fig_bar = px.bar(
        summary,
        x="species",
        y="mean_mass",
        color="sex",
        barmode="group",
        color_discrete_map=SEX_COLORS,
        category_orders={"species": list(SPECIES_COLORS), "sex": ["female", "male", "unknown"]},
        labels=LABELS | {"mean_mass": "Mean body mass (g)"},
        title="Mean body mass (g) by species and sex",
        text_auto=".0f",
    )
    fig_bar.update_layout(yaxis_rangemode="tozero", legend_title_text="Sex")
    st.plotly_chart(fig_bar, width="stretch")

# ---------- Narrative ----------
st.markdown("### What this dashboard shows")
st.markdown(
    """
    - **Flipper length and body mass rise together** (r ≈ 0.87 across all penguins):
      the scatter forms a clear upward band for every species.
    - **Gentoo are the heaviest species** (mean ≈ 5,076 g), about 1,350 g more than Adelie or Chinstrap,
      which are nearly identical in mass.
    - **Males outweigh females in every species**: filter to one species to see the gap
      (≈ 670 g for Adelie, ≈ 800 g for Gentoo).
    - **Limitations:** only three seasons (2007–2009), one research site and 342 birds; 9 birds have
      unknown sex. These are descriptive patterns, not evidence of causes.
    """
)
