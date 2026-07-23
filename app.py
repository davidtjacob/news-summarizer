import os
import requests
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

try:
    API_KEY = st.secrets["NEWS_API_KEY"] 
except(FileNotFoundError, KeyError):
    API_KEY = os.getenv("NEWS_API_KEY")

def fetch_news(topic):
    url = "https://newsapi.org/v2/everything"
    params = {"q" : topic, "apiKey" : API_KEY, "pageSize": 5}

    try:
        response = requests.get(url, params = params)
        if response.status_code == 401:
            return {"error" : "Invalid API key."}
        if response.status_code != 200:
            return {"error" : "API request failed."}
        return response.json() 
    
    except requests.exceptions.RequestException:
        return {"error" : "Network error occured"}
    
def process_news(data):
    if 'articles' not in data:
        return []
    
    articles = []
    for article in data['articles']:
        articles.append({'title': article.get("title", "No title"),
                         'description': article.get("description", "No description"),
                         "url": article.get("url", "#")
                         })
    return articles

def display_news(articles):
    if not articles:
        st.warning("No results found.")
        return

    for article in articles:
        st.subheader(article["title"])
        st.write(article["description"])
        st.markdown(f"[Read full article]({article['url']})")
        st.divider()


st.title("News Summarizer")
topic = st.text_input("Enter a topic:")

if st.button("Search"):
    if not topic:
        st.warning("Please enter a topic")
    elif not API_KEY:
        st.error("API key not found")
    else:
        data = fetch_news(topic)
        if "error" in data:
            st.error(data["error"])
        else:
            articles = process_news(data)
            display_news(articles)
