import pandas as pd, numpy as np, joblib, os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.decomposition import TruncatedSVD
from sklearn.cluster import KMeans

try:
    from nltk.sentiment import SentimentIntensityAnalyzer
    _HAS_VADER=True
except Exception:
    _HAS_VADER=False

def run(inpath='data/combined_products_clean.csv', out='data/features_products.csv'):
    os.makedirs('models', exist_ok=True)
    df = pd.read_csv(inpath, low_memory=False)
    texts = df['title_clean'].fillna('') + ' ' + df['description_clean'].fillna('')
    vect = TfidfVectorizer(max_features=3000, ngram_range=(1,2))
    X = vect.fit_transform(texts)
    svd = TruncatedSVD(n_components=100, random_state=42)
    Xred = svd.fit_transform(X)
    kmeans = KMeans(n_clusters=8, random_state=42)
    labels = kmeans.fit_predict(Xred)
    df['cluster']=labels
    if _HAS_VADER:
        sia = SentimentIntensityAnalyzer()
        s = texts.apply(lambda t: sia.polarity_scores(str(t))['compound'])
        df['sentiment_compound']=s
    else:
        df['sentiment_compound']=0.0
    df.to_csv(out, index=False)
    joblib.dump({'vect':vect,'svd':svd,'kmeans':kmeans},'models/products_models.joblib')
    print('Saved features and models.')
    return df

if __name__ == '__main__':
    run()
