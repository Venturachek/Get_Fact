import random
from urllib.parse import quote
import requests
headers = {
    "User-Agent": "german_facts_bot/1.0 (derabkinigor092@gmail.com)"
}


def get_fact():
    topics = ["Astronomie", "Biologie", "Geschichte", "Technik"]
    topic = random.choice(topics)

    # 1. поиск статей
    search_url = f"https://de.wikipedia.org/w/api.php?action=query&list=search&srsearch={topic}&format=json"
    search_response = requests.get(search_url, headers=headers)

    if search_response.status_code != 200:
        return "Error"

    search_data = search_response.json()
    print(search_data)

    results = search_data["query"]["search"]
    print(results)

    if not results:
        return "Нет результатов"

    # 2. берём случайную статью
    random_page = random.choice(results)
    title = random_page["title"]

    # 3. получаем summary
    summary_url = f"https://de.wikipedia.org/api/rest_v1/page/summary/{quote(title)}"
    summary_response = requests.get(summary_url, headers=headers)

    if summary_response.status_code != 200:
        return "Error"

    data = summary_response.json()
    return data.get("extract", "Нет текста")
