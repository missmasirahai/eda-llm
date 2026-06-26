import streamlit as st
import pandas as pd
import json
import os
from analyzer import analyze_csv, get_column_info, ask_question
from chart_gen import generate_charts

st.set_page_config(
    page_title="EDA using LLMs",
    page_icon="📊",
    layout="wide"
)

st.title("📊 EDA using LLMs")
st.markdown("Upload any CSV file and let AI analyse it for you automatically.")

st.sidebar.title("📁 Upload Data")
uploaded_file = st.sidebar.file_uploader(
    "Choose a CSV file",
    type=["csv"],
    help="Upload any CSV file to analyse"
)

if uploaded_file is not None:
    # Read the CSV
    try:
        df = pd.read_csv(uploaded_file)
        st.sidebar.success(f"✅ File loaded: {uploaded_file.name}")
        st.sidebar.info(f"Rows: {df.shape[0]} | Columns: {df.shape[1]}")
    except Exception as e:
        st.error(f"Error reading file: {e}")
        st.stop()

    # Tabs for different sections
    tab1, tab2, tab3, tab4 = st.tabs([
        "🔍 Data Preview",
        "🤖 AI Insights",
        "📈 Charts",
        "💬 Ask AI"
    ])

    # Tab 1 — Data Preview
    with tab1:
        st.subheader("Raw Data")
        st.dataframe(df.head(50), use_container_width=True)

        st.subheader("Column Information")
        col_info = get_column_info(df)
        col_df = pd.DataFrame(col_info)
        st.dataframe(col_df, use_container_width=True)

        st.subheader("Basic Statistics")
        try:
            st.dataframe(df.describe(), use_container_width=True)
        except Exception:
            st.warning("Could not generate statistics for this dataset.")

    # Tab 2 — AI Insights
    with tab2:
        st.subheader("🤖 AI Analysis")

        if st.button("✨ Generate AI Insights", type="primary"):
            with st.spinner("Gemini AI is analysing your data..."):
                try:
                    result = analyze_csv(df)

                    # Clean the response
                    clean = result.strip()
                    if clean.startswith("```"):
                        clean = clean.split("```")[1]
                        if clean.startswith("json"):
                            clean = clean[4:]
                    clean = clean.strip()

                    parsed = json.loads(clean)

                    # Dataset Summary
                    st.markdown("### 📋 Dataset Summary")
                    st.info(parsed.get("dataset_summary", ""))

                    # Key Insights
                    st.markdown("### 💡 Key Insights")
                    for i, insight in enumerate(parsed.get("key_insights", []), 1):
                        st.markdown(f"**{i}.** {insight}")

                    # Data Quality
                    st.markdown("### ✅ Data Quality")
                    quality = parsed.get("data_quality", {})
                    overall = quality.get("overall_quality", "Unknown")

                    if overall == "Good":
                        st.success(f"Overall Quality: {overall}")
                    elif overall == "Fair":
                        st.warning(f"Overall Quality: {overall}")
                    else:
                        st.error(f"Overall Quality: {overall}")

                    issues = quality.get("issues_found", [])
                    if issues:
                        st.markdown("**Issues Found:**")
                        for issue in issues:
                            st.markdown(f"- {issue}")

                    recs = quality.get("recommendations", [])
                    if recs:
                        st.markdown("**Recommendations:**")
                        for rec in recs:
                            st.markdown(f"- {rec}")

                    # Patterns
                    st.markdown("### 🔍 Interesting Patterns")
                    for pattern in parsed.get("interesting_patterns", []):
                        st.markdown(f"- {pattern}")

                    # Suggested Charts
                    st.markdown("### 📊 Suggested Charts")
                    suggested = parsed.get("suggested_charts", [])
                    for chart in suggested:
                        st.markdown(
                            f"- **{chart.get('chart_type','').title()}** "
                            f"on `{chart.get('column','')}` — "
                            f"{chart.get('reason','')}"
                        )

                except json.JSONDecodeError:
                    st.markdown("### AI Analysis")
                    st.write(result)
                except Exception as e:
                    st.error(f"Error generating insights: {e}")

    # Tab 3 — Charts
    with tab3:
        st.subheader("📈 Auto Generated Charts")
        st.markdown("Charts are generated automatically based on your data.")

        if st.button("🎨 Generate All Charts", type="primary"):
            with st.spinner("Generating charts..."):
                try:
                    count = generate_charts(df)
                    st.success(f"✅ Generated {count} charts!")
                except Exception as e:
                    st.error(f"Error generating charts: {e}")

    # Tab 4 — Ask AI
    with tab4:
        st.subheader("💬 Ask AI About Your Data")
        st.markdown("Ask any question about your dataset in plain English.")

        if "chat_history" not in st.session_state:
            st.session_state.chat_history = []

        # Show chat history
        for msg in st.session_state.chat_history:
            if msg["role"] == "user":
                st.chat_message("user").write(msg["content"])
            else:
                st.chat_message("assistant").write(msg["content"])

        # Question input
        question = st.chat_input("Ask something about your data...")

        if question:
            st.chat_message("user").write(question)
            st.session_state.chat_history.append({
                "role": "user",
                "content": question
            })

            with st.spinner("Thinking..."):
                try:
                    answer = ask_question(df, question)
                    st.chat_message("assistant").write(answer)
                    st.session_state.chat_history.append({
                        "role": "assistant",
                        "content": answer
                    })
                except Exception as e:
                    st.error(f"Error: {e}")

else:
    # Show welcome screen when no file uploaded
    st.markdown("---")
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("### 🔍 Data Preview")
        st.markdown("See your raw data, column info, and basic statistics instantly.")

    with col2:
        st.markdown("### 🤖 AI Insights")
        st.markdown("Gemini AI reads your data and explains patterns in plain English.")

    with col3:
        st.markdown("### 💬 Ask Questions")
        st.markdown("Chat with AI about your data — no coding required.")

    st.markdown("---")
    st.info("👈 Upload a CSV file from the sidebar to get started!")