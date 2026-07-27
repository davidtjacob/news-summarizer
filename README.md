# 📰 News Summarizer App

A real-time Python web application built with Streamlit that fetches and displays current news using NewsAPI.

🚀 **[View Live Demo Here](https://news-summarizer-l9uj8k6jvn3qqh8fsbdrb5.streamlit.app/)**

---

## ✨ Features
* Fetches live news articles based on top headlines.
* Simple, clean, and responsive user interface built with Streamlit.
* Securely manages API keys using environment variables.

---

## 🛠️ Tech Stack
* **Python 3**
* **Streamlit** (UI framework)
* **NewsAPI** (Data source)
* **Python-Dotenv** (Environment variable management)

---

## 💻 Local Setup & Installation

If you want to run this project locally on your machine:

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/davidtjacob/news-summarizer](https://github.com/davidtjacob/news-summarizer)
   cd news-summarizer
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables:**
   Create a `.env` file in the root directory and add your NewsAPI key:
   ```env
   NEWS_API_KEY=your_news_api_key_here
   ```

4. **Run the app:**
   ```bash
   streamlit run app.py
   ```