import streamlit as st

from common import AUTHOR, page_header

st.set_page_config(page_title=f"Future Work · {AUTHOR}", layout="wide")
page_header("Future Work & Reflection")

st.markdown("### Next steps I would pursue")
st.markdown(
    """
    1. **Species classifier with explanation.** Train a simple model (logistic regression or a
       decision tree) that predicts species from bill and flipper measurements, and show *which*
       measurements drive each prediction, building directly on the Simpson's-paradox scatter.
    2. **Add newer seasons and climate context.** Extend the data beyond 2009 with later Palmer LTER
       seasons and join sea-ice or temperature records to explore change over time.
    3. **Accessibility audit.** Test every page with a screen reader and a color-blindness simulator,
       add text summaries under each chart, and check keyboard-only navigation.
    4. **A/B test the dashboard layout.** Compare sidebar filters with filters placed above the charts
       and measure which layout helps classmates answer questions faster.
    5. **Apply the same app to a second dataset** (e.g. a city bike-share or weather dataset) to turn
       the gallery and dashboard into a reusable template.
    """
)

st.markdown("### What changed from my Lab 4.3 paper prototype")
st.markdown(
    """
    - My prototype put filters at the top of the page; I moved them to the sidebar so the
      charts get more space and the filters stay visible while scrolling.
    - I planned a pie chart for species share, but switched to a bar chart because
      lengths are easier to compare than angles.
    - I added "How to read this chart" guides after peer feedback that the charts
      needed more explanation.
    - I added a per-species trend-line toggle after noticing the overall trend was misleading.
    """
)

