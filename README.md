# 📊 EDA using LLMs — AI-Powered Data Analysis

An intelligent Exploratory Data Analysis web app that uses Google Gemini AI to automatically analyse any CSV dataset, generate insights, create charts, and answer questions in plain English.

## 🌐 Live Demo
👉 [eda-llm-haveywkcmmcfpb7uzyqmlx.streamlit.app](https://eda-llm-haveywkcmmcfpb7uzyqmlx.streamlit.app)

---

## ✨ Features

- **📁 CSV Upload** — Upload any CSV file up to 200MB
- **🔍 Data Preview** — View raw data, column info, and basic statistics instantly
- **🤖 AI Insights** — Gemini AI automatically generates:
  - Dataset summary
  - 5 key insights
  - Data quality rating
  - Interesting patterns
  - Chart suggestions
- **📈 Auto Charts** — Automatically generates:
  - Histograms for numeric columns
  - Bar charts for categorical columns
  - Correlation heatmap
  - Boxplots for outlier detection
  - Missing values chart
- **💬 Ask AI** — Chat with Gemini AI about your data in plain English

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web app framework |
| Pandas | Data reading and analysis |
| Matplotlib | Chart generation |
| Seaborn | Beautiful chart styling |
| Google Gemini API | AI insights and Q&A |
| python-dotenv | Environment variable management |

---

## 📁 Project Structure

```
eda-llm/
├── app.py              # Main Streamlit web app
├── analyzer.py         # Pandas + Gemini AI analysis logic
├── chart_gen.py        # Automatic chart generation
├── requirements.txt    # Python dependencies
├── .env                # Secret API key (not uploaded to GitHub)
└── README.md           # Project documentation
```

---

## 🚀 How to Run Locally

### Step 1 — Clone the repository
```bash
git clone https://github.com/missmasirahai/eda-llm.git
cd eda-llm
```

### Step 2 — Install dependencies
```bash
pip install -r requirements.txt
```

### Step 3 — Add your Gemini API key
Create a `.env` file in the root folder:
```
GEMINI_API_KEY=your-gemini-api-key-here
```
Get your free API key at: https://aistudio.google.com/apikey

### Step 4 — Run the app
```bash
streamlit run app.py
```

### Step 5 — Open in browser
```
http://localhost:8501
```

---

## 📊 How to Use

1. Upload any CSV file from the left sidebar
2. Click **"🔍 Data Preview"** to see your data
3. Click **"🤖 AI Insights"** → **"Generate AI Insights"** for automatic analysis
4. Click **"📈 Charts"** → **"Generate All Charts"** for visualisations
5. Click **"💬 Ask AI"** and type any question about your data

---

## 🌍 Deployment

- **Frontend + Backend:** Deployed on [Streamlit Cloud](https://streamlit.io/cloud) (free tier)
- **API:** Google Gemini 2.5 Flash model

---

## 👩‍💻 Author

**Masirah Saudagar**
- GitHub: [@missmasirahai](https://github.com/missmasirahai)
- LinkedIn: [masirah-saudagar](https://linkedin.com/in/masirah-saudagar-2980a93a1)
- B.Sc. Information Technology — University of Mumbai (CDOE)

---

## 📌 Part of LLM Project Hub

This project is part of a series of 7 AI/LLM-powered projects:

1. Movie Recommendation System
2. ✅ Podcast Summarization App
3. Fake News Detection
4. ✅ EDA using LLMs ← This project
5. Cryptocurrency Analysis
6. Product Features Extractor
7. Stock Market Trend Prediction
