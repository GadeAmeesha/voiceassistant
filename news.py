import requests

def get_news():
    """Fetch top 5 headlines"""
    api_key = "6e4ddb7c417717bfcdbe4beafa768cc5"
    url = f"https://newsapi.org/v2/top-headlines?country=in&apiKey={api_key}"
    response = requests.get(url).json()
    articles = response["articles"][:5]
    headlines = [a["title"] for a in articles]
    return headlines
