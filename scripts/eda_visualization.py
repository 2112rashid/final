import pandas as pd, matplotlib.pyplot as plt, os

def main(inpath='data/features_products.csv'):
    os.makedirs('figures', exist_ok=True)
    df = pd.read_csv(inpath, low_memory=False)
    if 'word_count' in df.columns:
        plt.figure(figsize=(8,4)); plt.hist(df['word_count'].dropna(), bins=30); plt.title('Word count distribution'); plt.savefig('figures/wordcount_hist.png'); plt.close()
    if 'price_num' in df.columns:
        plt.figure(figsize=(8,4)); plt.hist(df['price_num'].dropna(), bins=40); plt.title('Price distribution'); plt.savefig('figures/price_hist.png'); plt.close()
    if 'cluster' in df.columns:
        df['cluster'].value_counts().sort_index().plot(kind='bar', title='Cluster sizes'); plt.tight_layout(); plt.savefig('figures/cluster_sizes.png'); plt.close()
    print('Saved figures.')

if __name__=='__main__':
    main()
