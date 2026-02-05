import requests

API_KEY = "YOUR_REAL_API_KEY"

SAMPLE_NEWS = [
    {
        "title": "Markets show mixed signals amid inflation concerns",
        "description": "Global stock markets reacted cautiously today as inflation worries continue.",
        "source": {"name": "Sample News"}
    },
    {
        "title": "Startup funding slows in Q4",
        "description": "Venture capital investments declined in the fourth quarter according to reports.",
        "source": {"name": "Sample News"}
    }
]

def fetch_news(category, date=None):
    url = "https://newsapi.org/v2/top-headlines"

    params = {
        "apiKey": API_KEY,
        "category": category.lower(),
        "language": "en",
        "pageSize": 5
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        data = response.json()

        # if API gives articles and not empty
        if "articles" in data and len(data["articles"]) > 0:
            return data["articles"]

    except:
        pass

    # ALWAYS fallback
    return SAMPLE_NEWS


