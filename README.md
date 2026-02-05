# 📰 Daily News Brief Generator

An AI-powered personalized Daily News Brief Generator that aggregates news from multiple sources and provides concise summaries based on user-selected preferences.

This project is developed as part of Vibeathon 2.0.

---

## 🚀 Features

- User preference–based news selection (Technology, Business, Sports, Health, Entertainment, Politics)
- Personalized daily news brief on home page
- Short AI-generated summaries for each article
- Category switching and date selection
- Offline fallback sample news (for network/API issues)
- Clean Streamlit-based user interface
- Python backend with AI integration

---

## 🛠 Tech Stack

- Backend: Python  
- Frontend: Streamlit  
- News Source: NewsAPI + Offline Sample Data  
- AI / NLP: HuggingFace Transformers (GPT-2 for summarization)  
- Storage: JSON (user preferences)  

---

## 📂 Project Structure

```
daily-news-brief/
│
├── app.py              # Main Streamlit application
├── news.py             # News collection logic
├── summarizer.py       # AI summarization logic
├── preferences.json    # User preference storage
├── requirements.txt    # Python dependencies
└── README.md
```

