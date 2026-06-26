import pandas as pd
import os
from dotenv import load_dotenv
from google import genai

load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), ".env"))

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("❌ GEMINI_API_KEY not found!")
else:
    print("✅ Gemini API key loaded!")

client = genai.Client(api_key=api_key)

def analyze_csv(df):
    # Step 1 — Basic info about the data
    num_rows, num_cols = df.shape
    col_names = list(df.columns)
    dtypes = df.dtypes.astype(str).to_dict()
    missing = df.isnull().sum().to_dict()
    
    # Step 2 — Basic statistics
    try:
        stats = df.describe().to_string()
    except Exception:
        stats = "Could not generate statistics"

    # Step 3 — Build the prompt for Gemini
    prompt = f"""
You are an expert data analyst. Analyze this dataset and give insights in simple English.

Dataset Overview:
- Total rows: {num_rows}
- Total columns: {num_cols}
- Column names: {col_names}
- Data types: {dtypes}
- Missing values per column: {missing}

Statistical Summary:
{stats}

Please provide a structured JSON response with exactly these fields:
{{
  "dataset_summary": "2-3 sentences describing what this dataset is about",
  "key_insights": [
    "Insight 1",
    "Insight 2", 
    "Insight 3",
    "Insight 4",
    "Insight 5"
  ],
  "data_quality": {{
    "overall_quality": "Good / Fair / Poor",
    "issues_found": ["issue 1", "issue 2"],
    "recommendations": ["recommendation 1", "recommendation 2"]
  }},
  "interesting_patterns": [
    "Pattern 1",
    "Pattern 2",
    "Pattern 3"
  ],
  "suggested_charts": [
    {{
      "chart_type": "histogram / bar / scatter / line / heatmap",
      "column": "column_name",
      "reason": "why this chart is useful"
    }}
  ]
}}

Return ONLY the JSON. No explanation. No markdown backticks.
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text


def get_column_info(df):
    info = []
    for col in df.columns:
        col_info = {
            "name": col,
            "type": str(df[col].dtype),
            "missing": int(df[col].isnull().sum()),
            "unique": int(df[col].nunique())
        }
        if df[col].dtype in ["int64", "float64"]:
            col_info["min"] = float(df[col].min())
            col_info["max"] = float(df[col].max())
            col_info["mean"] = round(float(df[col].mean()), 2)
        info.append(col_info)
    return info


def ask_question(df, question):
    stats = ""
    try:
        stats = df.describe().to_string()
    except Exception:
        pass

    prompt = f"""
You are a data analyst assistant. Answer this question about the dataset.

Dataset columns: {list(df.columns)}
Dataset shape: {df.shape}
Statistics: {stats}
First 5 rows: {df.head().to_string()}

User question: {question}

Give a clear, simple answer in 2-4 sentences. Focus on the data.
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text