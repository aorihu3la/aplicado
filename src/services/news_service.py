import requests

class NewsService:
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base_url = "https://newsapi.org/v2/top-headlines"

    def get_lastest_tech_news(self)-> str:
        params = {
            "category": "technology",
            "from": "2026-08-01",
            "sortBy": "popularity",
            "apiKey": self.api_key
        }

        response = requests.get(self.base_url, params=params)
        data = response.json()

        if not data.get("articles"):
            return "No hay noticias"

        article = data["articles"][1]
        return f"""
        {article.get('title', '')}.
        {article.get('description', '')}.
        {article.get('content', '')}"""