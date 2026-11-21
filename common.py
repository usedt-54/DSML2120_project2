"""Shared helpers: branding, color palette, and cached data loading.

Every page imports from here so the look and the data stay consistent.
"""
from pathlib import Path

import pandas as pd
import streamlit as st

# ---------- Branding (edit these once, every page updates) ----------
AUTHOR = "Adam Long"
SUBTITLE = "Data Visualization Portfolio · DSML 2120"
CONTACT_EMAIL = "Adamlong173@gmail.com"

# ---------- Data provenance ----------
DATA_PATH = Path(__file__).resolve().parent / "data" / "penguins.csv"
DATA_NAME = "Palmer Penguins"
DATA_SOURCE_URL = "https://allisonhorst.github.io/palmerpenguins/"
DATA_CITATION = (
    "Gorman, Williams & Fraser (2014), Palmer Station Antarctica LTER; "
    "packaged by Horst, Hill & Gorman (2020)."
)
DATA_LAST_REFRESHED = "2026-11-20"  # date the CSV was downloaded into data/

# ---------- Color-blind-safe palette (Okabe–Ito) ----------
# The same species always gets the same color on every chart.
SPECIES_COLORS = {
    "Adelie": "#E69F00",     # orange
    "Chinstrap": "#56B4E9",  # sky blue
    "Gentoo": "#009E73",     # bluish green
}
SEX_COLORS = {"female": "#CC79A7", "male": "#0072B2", "unknown": "#999999"}

# Friendly axis labels with units, reused by every chart
LABELS = {
    "bill_length_mm": "Bill length (mm)",
    "bill_depth_mm": "Bill depth (mm)",
    "flipper_length_mm": "Flipper length (mm)",
    "body_mass_g": "Body mass (g)",
    "species": "Species",
    "island": "Island",
    "sex": "Sex",
    "year": "Year",
    "count": "Number of penguins",
}


@st.cache_data
def load_data() -> pd.DataFrame:
    """Read the raw CSV and apply the light cleaning described in the README.

    - Drop the 2 rows that have no body measurements at all (342 rows remain).
    - Fill the 9 remaining missing `sex` values with "unknown" instead of
      dropping those birds, so counts stay honest.
    """
    df = pd.read_csv(DATA_PATH)
    measure_cols = ["bill_length_mm", "bill_depth_mm", "flipper_length_mm", "body_mass_g"]
    df = df.dropna(subset=measure_cols, how="all").copy()
    df["sex"] = df["sex"].fillna("unknown")
    df["year"] = df["year"].astype(int)
    return df


def page_header(title: str, subtitle: str | None = None) -> None:
    """Consistent page title plus a sidebar identity card."""
    st.title(title)
    if subtitle:
        st.caption(subtitle)
    with st.sidebar:
        st.markdown(f"**{AUTHOR}**  \n{SUBTITLE}")
        st.markdown(f"[Email](mailto:{CONTACT_EMAIL})")


def source_caption() -> None:
    """One-line data source caption used under every chart."""
    st.caption(f"Source: [{DATA_NAME}]({DATA_SOURCE_URL}) · {DATA_CITATION}")

