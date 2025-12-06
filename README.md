# Web Data Analytics Final Project  
**E-commerce Product Pricing Analysis**

This project demonstrates a full data analytics pipeline based on real-world web data.  
The goal is to collect product information from multiple online sources and analyze pricing, text descriptions, and product clusters using machine learning and NLP techniques.

---

## 📌 Project Workflow

### 1. Data Acquisition
- Scraped data from:
  - **WebScraper Test E-commerce Site** (HTML parsing)
  - **FakeStoreAPI** (JSON API)
  - **OpenFoodFacts API** (JSON API, bulk data)
- Collected **3000+ products** across all sources.
- Saved as `data/combined_products.csv`.

### 2. Data Cleaning & Preprocessing
- Normalized inconsistent price formats.
- Cleaned text fields (lowercasing, removing HTML, punctuation).
- Added features:
  - `title_clean`, `description_clean`
  - `price_num`
  - `word_count`
- Output: `data/combined_products_clean.csv`

### 3. Feature Engineering & Analysis
- Applied **TF-IDF vectorization** (max 3000 features).
- **Dimensionality reduction** using SVD (100 components).
- **K-means clustering** for product grouping (8 clusters).
- **Sentiment analysis** (VADER) on descriptions.
- Saved feature dataset and ML models.

### 4. Visualization
- Key plots generated using Matplotlib:
  - Price distribution  
  - Word count distribution  
  - Cluster size bar chart  
- Saved under `/figures`.

### 5. Streamlit Dashboard
Interactive dashboard to explore:
- Price histograms  
- Cluster distributions  
- Data inspection  
Run with:
```bash
streamlit run scripts/dashboard_advanced.py
pip install -r requirements.txt
python scripts/data_acquisition.py
python scripts/preprocessing.py
python scripts/feature_engineering.py
python scripts/eda_visualization.py
streamlit run scripts/dashboard_advanced.py
