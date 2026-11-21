# Penguin Portfolio: a Streamlit Data Visualization Portfolio

A multi-page Streamlit app that is both my professional portfolio and a small analytics product.
It explores the **Palmer Penguins** dataset through an EDA gallery and an interactive dashboard.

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

## Dataset
- **Name:** Palmer Penguins
- **Source:** <https://allisonhorst.github.io/palmerpenguins/>
- **Records:** 344 rows × 8 columns (species, island, bill length/depth, flipper length, body mass, sex, year), 2007–2009.
- **Preprocessing** (in `common.py → load_data()`):
  - Removed 2 rows with no body measurements → **342 rows** used.
  - Labeled the 9 missing `sex` values as `"unknown"` instead of dropping those rows.
  - No imputation of numeric values.

## Requirements
All packages and versions are listed in [`requirements.txt`](requirements.txt).

## AI assistance
I used Claude (Anthropic) to help generate data questions, draft code, and create and upload this GitHub repository; I reviewed, tested and edited all content.
