# Penguin Portfolio: a Streamlit Data Visualization Portfolio

A multi-page Streamlit app that is both my professional portfolio and a small analytics product.
It explores the **Palmer Penguins** dataset through an EDA gallery and an interactive dashboard, with a friendship-network analysis page.

**Live app:** https://dsml2120project2-bao6aplcoahwgxfzu3khzw.streamlit.app/

## Author
**Adam Long**, Data Science & Machine Learning, MSU Denver

## App navigation
| Page | Contents |
|---|---|
| **Home** | Overview of the app and dataset |
| **Bio** | Professional summary, highlights, and my visualization philosophy |
| **Charts Gallery** | Four EDA charts (bar, histogram, scatter, box), each with its question, a "How to read this chart" guide and observations |
| **Dashboard** | Two filters, four KPIs, two linked charts, and insight bullets |
| **Future Work** | Next steps and reflection on changes from my Lab 4.3 paper prototype |
| **Friendship Network** | The supplied 10-person, 16-friendship graph; degree, betweenness and closeness for every person; greedy-modularity communities; and a highlighted high-reach person |

## Dataset
- **Name:** Palmer Penguins
- **Source:** <https://allisonhorst.github.io/palmerpenguins/>
- **Records:** 344 rows × 8 columns (species, island, bill length/depth, flipper length, body mass, sex, year), 2007–2009.
- **Preprocessing** (in `common.py → load_data()`):
  - Removed 2 rows with no body measurements at all → **342 rows** used.
  - Labeled the 9 missing `sex` values as `"unknown"` instead of dropping those rows.
  - No imputation of numeric values.

## Run locally
Install dependencies with `pip install -r requirements.txt`, then run `streamlit run app.py`.

## AI assistance
I used Claude (Anthropic) to help generate data questions, draft code, and create and upload this GitHub repository; I reviewed, tested and edited all content.
