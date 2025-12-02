import requests
from decouple import config

NEWS_API_KEY = config('NEWS_API_KEY')
print(f'API Key: {NEWS_API_KEY}')
print(f'Key length: {len(NEWS_API_KEY)}')

try:
    res = requests.get(
        f'https://newsapi.org/v2/top-headlines?country=in&apiKey={NEWS_API_KEY}&category=general',
        timeout=5
    ).json()
    
    print(f'Status: {res.get("status")}')
    print(f'Response keys: {list(res.keys())}')
    
    if res.get("status") == "ok":
        articles = res.get("articles", [])
        print(f'Number of articles: {len(articles)}')
        if articles:
            print(f'First article title: {articles[0].get("title")}')
    else:
        print(f'Error: {res.get("message")}')
        
except Exception as e:
    print(f'Exception: {e}')
