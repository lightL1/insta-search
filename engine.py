import sys
import os
from serpapi import GoogleSearch
import spacy
from collections import Counter

API_KEY = os.getenv("SERPAPI_KEY")

nlp = spacy.load("pt_core_news_sm")

def extract_locations(text):
    doc = nlp(text)
    return [ent.text for ent in doc.ents if ent.label_ in ["LOC", "GPE"]]

def search(term):
    params = {
        "q": f'site:instagram.com "{term}"',
        "hl": "pt",
        "gl": "br",
        "num": 10,
        "api_key": API_KEY
    }
    search = GoogleSearch(params)
    return search.get_dict().get("organic_results", [])

term = sys.argv[1]
results = search(term)

locations = []
for r in results:
    text = (r.get("title","") + " " + r.get("snippet",""))
    locations.extend(extract_locations(text))

count = Counter(locations)

print("OSINT-LOCATE | RESULTADO\n")
if not count:
    print("Nenhuma localização encontrada.")
else:
    total = sum(count.values())
    for loc, freq in count.most_common():
        print(f"{loc} -> {round((freq/total)*100,2)}%")
