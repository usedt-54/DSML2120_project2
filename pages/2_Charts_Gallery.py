import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from common import (
    AUTHOR,
    LABELS,
    SEX_COLORS,
    SPECIES_COLORS,
    load_data,
    page_header,
    source_caption,
)

st.set_page_config(page_title=f"Charts Gallery · {AUTHOR}", layout="wide")
page_header(
    "EDA Gallery: Palmer Penguins",
    "Four exploratory charts. Each one starts from a question, explains how to read it, "
    "and lists what the data shows.",
)

df = load_data()
SPECIES_ORDER = {"species": list(SPECIES_COLORS)}


def chart_guide(how_to_read: list[str], observations: list[str]) -> None:
    """Render the 'How to read' and 'Observations' blocks side by side."""
    left, right = st.columns(2)
    with left:
        st.markdown("**How to read this chart**")
        st.markdown("\n".join(f"- {b}" for b in how_to_read))
    with right:
        st.markdown("**Observations**")
        st.markdown("\n".join(f"- {b}" for b in observations))


# =====================================================================
# 1. BAR CHART: where does each species live?
# =====================================================================
st.header("1 · Bar chart: Which species live on which island?")
counts = df.groupby(["island", "species"]).size().reset_index(name="count")
fig_bar = px.bar(
    counts,
    x="island",
    y="count",
    color="species",
    barmode="stack",
    color_discrete_map=SPECIES_COLORS,
    category_orders=SPECIES_ORDER,
    labels=LABELS,
    title="Penguins sampled per island, by species (2007–2009)",
    text_auto=True,
)
fig_bar.update_layout(yaxis_rangemode="tozero", legend_title_text="Species")
st.plotly_chart(fig_bar, width="stretch")
source_caption()
chart_guide(
    [
        "Each bar is one island; its height is the **number of penguins measured** there.",
        "Colors are species (orange = Adelie, blue = Chinstrap, green = Gentoo); "
        "each colored segment is labeled with its count.",
        "The y-axis starts at zero, so bar heights are directly comparable.",
    ],
    [
        "**Adelie is the only species found on all three islands** (44 on Biscoe, 56 on Dream, 51 on Torgersen).",
        "**Gentoo were only sampled on Biscoe** (123 birds) and **Chinstrap only on Dream** (68 birds).",
        "Torgersen has Adelie penguins only, so any island comparison there is really a species comparison.",
        "Because island and species overlap so strongly, later charts color by species "
        "rather than island to avoid mixing the two effects.",
    ],
)

st.divider()

# =====================================================================
# 2. HISTOGRAM: how is body mass distributed?
# =====================================================================
st.header("2 · Histogram: How is body mass distributed?")
h1, h2 = st.columns(2)
split_by = h1.selectbox("Color bars by", ["species", "sex", "nothing (all penguins)"], key="hist_split")
nbins = h2.slider("Number of bins", min_value=10, max_value=50, value=25, step=5, key="hist_bins")

color_arg = None if split_by.startswith("nothing") else split_by
fig_hist = px.histogram(
    df.dropna(subset=["body_mass_g"]),
    x="body_mass_g",
    color=color_arg,
    nbins=nbins,
    barmode="overlay",
    opacity=0.7,
    color_discrete_map=SPECIES_COLORS | SEX_COLORS,
    category_orders=SPECIES_ORDER,
    labels=LABELS,
    title="Distribution of penguin body mass (g)",
)
fig_hist.update_layout(yaxis_title="Number of penguins")
if color_arg is None:
    fig_hist.update_traces(marker_color="#0072B2")
# Annotate the high-mass cluster that only Gentoo reach
fig_hist.add_vrect(x0=5500, x1=6350, fillcolor="#009E73", opacity=0.08, line_width=0)
fig_hist.add_annotation(
    x=5900, y=1, yref="paper", yanchor="top", showarrow=False,
    text="Only Gentoo<br>above 5,500 g", font=dict(size=12),
)
st.plotly_chart(fig_hist, width="stretch")
source_caption()
chart_guide(
    [
        "The x-axis is **body mass in grams**, split into bins; the y-axis is **how many penguins** fall in each bin.",
        "Bars are semi-transparent and overlap. Where colors mix, both groups have birds at that weight.",
        "Use the controls to color by species or sex, or change bin width to see more or less detail.",
    ],
    [
        "With all penguins together the shape is **right-skewed**, with a long tail toward heavier birds.",
        "Coloring by species shows why: **Gentoo form a separate, heavier group** (median 5,000 g vs 3,700 g for both other species).",
        "**Adelie and Chinstrap overlap almost completely** in body mass, so mass alone can't tell them apart.",
        "All 28 penguins heavier than 5,500 g are Gentoo (shaded area).",
        "Coloring by sex shows males tend to be heavier within every species. The sex gap is smaller than the species gap.",
    ],
)

st.divider()

# =====================================================================
# 3. SCATTER PLOT: how do bill length and depth relate?
# =====================================================================
st.header("3 · Scatter plot: How does bill length relate to bill depth?")
trend = st.radio(
    "Trend lines",
    ["None", "One line for all penguins", "One line per species"],
    horizontal=True,
    key="trend",
)
sc = df.dropna(subset=["bill_length_mm", "bill_depth_mm"])
fig_sc = px.scatter(
    sc,
    x="bill_length_mm",
    y="bill_depth_mm",
    color="species",
    symbol="species",  # shape as a second cue, not color alone
    color_discrete_map=SPECIES_COLORS,
    category_orders=SPECIES_ORDER,
    hover_data={"island": True, "sex": True, "body_mass_g": True},
    labels=LABELS,
    title="Bill length vs. bill depth (mm), by species",
)


def add_fit(fig, data, name, color, dash="solid"):
    """Least-squares straight line, drawn with numpy (no extra dependencies)."""
    slope, intercept = np.polyfit(data["bill_length_mm"], data["bill_depth_mm"], 1)
    xs = np.array([data["bill_length_mm"].min(), data["bill_length_mm"].max()])
    fig.add_trace(
        go.Scatter(
            x=xs, y=slope * xs + intercept, mode="lines", name=name,
            line=dict(color=color, width=3, dash=dash), hoverinfo="name",
        )
    )


if trend == "One line for all penguins":
    add_fit(fig_sc, sc, "Trend: all penguins", "#555555", "dash")
    fig_sc.add_annotation(
        xref="paper", yref="paper", x=0.99, y=0.02, xanchor="right", yanchor="bottom",
        text="Overall trend slopes <b>down</b>…", showarrow=False, font=dict(size=13)
    )
elif trend == "One line per species":
    for sp, color in SPECIES_COLORS.items():
        add_fit(fig_sc, sc[sc["species"] == sp], f"Trend: {sp}", color)
    fig_sc.add_annotation(
        xref="paper", yref="paper", x=0.99, y=0.02, xanchor="right", yanchor="bottom",
        text="…but within each species it slopes <b>up</b>", showarrow=False, font=dict(size=13)
    )
st.plotly_chart(fig_sc, width="stretch")
source_caption()
chart_guide(
    [
        "Each point is **one penguin**: x = bill length, y = bill depth, both in millimetres.",
        "Color **and** marker shape show species, so the chart still works without color.",
        "Hover over a point to see its island, sex and body mass. Use the trend-line buttons to compare overall vs per-species patterns.",
    ],
    [
        "The three species form **three distinct clusters**: Adelie have short, deep bills; "
        "Gentoo long, shallow bills; Chinstrap long, deep bills.",
        "**Simpson's paradox:** across all penguins the relationship is slightly *negative* (r ≈ −0.24), "
        "but within every species it is *positive* (r ≈ 0.39–0.65).",
        "Ignoring species would lead to the wrong conclusion, a reminder to check subgroups before summarizing.",
        "Together, the two bill measurements separate the species better than body mass does (chart 2).",
    ],
)

st.divider()

# =====================================================================
# 4. BOX PLOT: flipper length by species and sex
# =====================================================================
st.header("4 · Box plot: How does flipper length differ by species and sex?")
bx = df[(df["sex"] != "unknown")].dropna(subset=["flipper_length_mm"])
fig_box = px.box(
    bx,
    x="species",
    y="flipper_length_mm",
    color="sex",
    points="outliers",
    color_discrete_map=SEX_COLORS,
    category_orders=SPECIES_ORDER | {"sex": ["female", "male"]},
    labels=LABELS,
    title="Flipper length (mm) by species and sex",
)
fig_box.update_layout(legend_title_text="Sex")
st.plotly_chart(fig_box, width="stretch")
source_caption()
st.caption("9 penguins with unrecorded sex are left out of this chart.")
chart_guide(
    [
        "Each box covers the **middle 50%** of penguins; the line inside is the **median**.",
        "Whiskers reach the typical range; dots beyond them are unusual values (outliers).",
        "Pink boxes are females and dark blue boxes are males, grouped under each species.",
    ],
    [
        "**Gentoo have the longest flippers** (median 216 mm), with almost no overlap with the other two species.",
        "**Males have longer flippers than females in every species**: e.g. Gentoo 221 vs 212 mm, Chinstrap 200.5 vs 192 mm.",
        "Chinstrap flippers are slightly longer than Adelie (median 196 vs 190 mm) even though their body mass is about the same.",
        "Spread is similar across groups and there are few outliers, so the medians are good summaries here.",
    ],
)

