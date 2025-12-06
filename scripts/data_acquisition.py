import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import os

HEADERS = {'User-Agent':'Mozilla/5.0 (compatible; PriceScraper/1.0)'}

def scrape_webscraper_test():
    base = 'https://webscraper.io/test-sites/e-commerce/static'
    rows = []
    try:
        r = requests.get(base, headers=HEADERS, timeout=10)
        r.raise_for_status()
        soup = BeautifulSoup(r.text, 'html.parser')
        items = soup.select('div.thumbnail')
        for it in items:
            title = it.select_one('a.title').get('title') if it.select_one('a.title') else (it.select_one('a').text.strip() if it.select_one('a') else '')
            price = it.select_one('h4.price').text.strip() if it.select_one('h4.price') else ''
            desc = it.select_one('p.description').text.strip() if it.select_one('p.description') else ''
            rows.append({'source':'webscraper_test','title':title,'price':price,'description':desc,'extra':''})
    except Exception as e:
        print('scrape_webscraper_test error', e)
    return rows

def fetch_fakestore(limit=100):
    rows = []
    for p in range(1, limit+1):
        url = f'https://fakestoreapi.com/products/{p}'
        try:
            r = requests.get(url, headers=HEADERS, timeout=10)
            if r.status_code==200:
                j = r.json()
                rows.append({'source':'fakestoreapi','title':j.get('title',''),'price':j.get('price',''),'description':j.get('description',''),'category':j.get('category','')})
        except Exception as e:
            print('fakestore error', e)
    return rows

def fetch_openfoodfacts(page_limit=60, page_size=100, delay=0.2):
    rows = []
    page = 1
    collected = 0
    while page <= page_limit:
        url = f'https://world.openfoodfacts.org/cgi/search.pl?action=process&json=true&page={page}&page_size={page_size}'
        try:
            r = requests.get(url, headers=HEADERS, timeout=20)
            if r.status_code!=200:
                break
            j = r.json()
            products = j.get('products', [])
            for p in products:
                title = p.get('product_name','') or p.get('generic_name','') or ''
                price = ''  # OpenFoodFacts often lacks price
                desc = (p.get('brands','') or '') + ' ' + (p.get('ingredients_text','') or '')
                rows.append({'source':'openfoodfacts','title':title,'price':price,'description':desc,'barcode':p.get('code','')})
                collected += 1
            print(f'OpenFoodFacts page {page} fetched, total collected {collected}')
            page += 1
            time.sleep(delay)
        except Exception as e:
            print('openfoodfacts error', e)
            break
    return rows

def collect_all(target=3000):
    all_rows = []
    print('Scraping test e-commerce site...')
    all_rows.extend(scrape_webscraper_test())
    print('Fetching FakeStoreAPI...')
    all_rows.extend(fetch_fakestore(limit=100))
    print('Fetching OpenFoodFacts (this may take a while)...')
    of = fetch_openfoodfacts(page_limit=60, page_size=100, delay=0.2)
    all_rows.extend(of)
    df = pd.DataFrame(all_rows)
    df.drop_duplicates(subset=['title','source'], inplace=True)
    print('Total collected rows:', len(df))
    os.makedirs('../data', exist_ok=True)
    df.to_csv('data/combined_products.csv', index=False)
    return df

if __name__ == '__main__':
    df = collect_all(target=3000)
    print(df.head())
