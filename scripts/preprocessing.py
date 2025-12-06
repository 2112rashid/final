import pandas as pd, numpy as np, re, os

def load_csv(p='data/combined_products.csv'):
    return pd.read_csv(p, low_memory=False)

def clean_text(s):
    if pd.isna(s): return ''
    s = str(s).lower()
    s = re.sub(r'<[^>]+>',' ',s)
    s = re.sub(r'[^0-9a-zA-Zа-яёӘәӨөҰұҮүІіғҒ\\s\\.,]',' ',s)
    s = re.sub(r'\\s+',' ',s).strip()
    return s

def normalize_price_col(s):
    def tofloat(x):
        try:
            if pd.isna(x): return np.nan
            x=str(x)
            x=re.sub(r'[^0-9\\.,]','',x)
            x=x.replace(',','.')
            return float(x) if x!='' else np.nan
        except:
            return np.nan
    return s.apply(tofloat)

def pipeline(inpath='data/combined_products.csv', out='data/combined_products_clean.csv'):
    os.makedirs('../data', exist_ok=True)
    df = load_csv(inpath)
    df['title_clean']=df.get('title','').apply(clean_text)
    df['description_clean']=df.get('description','').apply(clean_text)
    if 'price' in df.columns:
        df['price_num']=normalize_price_col(df['price'])
    df['word_count']=df['title_clean'].apply(lambda x: len(x.split()))
    df.drop_duplicates(subset=['title_clean'], inplace=True)
    df.to_csv(out, index=False)
    print('Saved',out)
    return df

if __name__ == '__main__':
    pipeline()
