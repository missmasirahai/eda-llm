import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

sns.set_theme(style="whitegrid")

def generate_charts(df):
    numeric_cols = df.select_dtypes(include=["int64", "float64"]).columns.tolist()
    categorical_cols = df.select_dtypes(include=["object", "category"]).columns.tolist()

    charts_generated = 0

    # Chart 1 — Histogram for each numeric column
    if numeric_cols:
        st.subheader("📊 Distribution of Numeric Columns")
        for col in numeric_cols[:4]:
            fig, ax = plt.subplots(figsize=(8, 4))
            sns.histplot(df[col].dropna(), kde=True, ax=ax, color="#534AB7")
            ax.set_title(f"Distribution of {col}")
            ax.set_xlabel(col)
            ax.set_ylabel("Count")
            st.pyplot(fig)
            plt.close(fig)
            charts_generated += 1

    # Chart 2 — Bar chart for categorical columns
    if categorical_cols:
        st.subheader("📈 Categorical Column Counts")
        for col in categorical_cols[:3]:
            if df[col].nunique() <= 20:
                fig, ax = plt.subplots(figsize=(8, 4))
                value_counts = df[col].value_counts().head(10)
                sns.barplot(
                    x=value_counts.values,
                    y=value_counts.index,
                    ax=ax,
                    palette="Blues_r"
                )
                ax.set_title(f"Top values in {col}")
                ax.set_xlabel("Count")
                ax.set_ylabel(col)
                st.pyplot(fig)
                plt.close(fig)
                charts_generated += 1

    # Chart 3 — Correlation heatmap
    if len(numeric_cols) >= 2:
        st.subheader("🔥 Correlation Heatmap")
        fig, ax = plt.subplots(figsize=(10, 6))
        corr = df[numeric_cols].corr()
        sns.heatmap(
            corr,
            annot=True,
            fmt=".2f",
            cmap="coolwarm",
            ax=ax,
            linewidths=0.5
        )
        ax.set_title("Correlation Between Numeric Columns")
        st.pyplot(fig)
        plt.close(fig)
        charts_generated += 1

    # Chart 4 — Boxplot for outliers
    if numeric_cols:
        st.subheader("📦 Boxplots — Outlier Detection")
        for col in numeric_cols[:4]:
            fig, ax = plt.subplots(figsize=(8, 3))
            sns.boxplot(x=df[col].dropna(), ax=ax, color="#9FE1CB")
            ax.set_title(f"Outliers in {col}")
            ax.set_xlabel(col)
            st.pyplot(fig)
            plt.close(fig)
            charts_generated += 1

    # Chart 5 — Missing values chart
    missing = df.isnull().sum()
    missing = missing[missing > 0]
    if not missing.empty:
        st.subheader("❓ Missing Values")
        fig, ax = plt.subplots(figsize=(8, 4))
        sns.barplot(
            x=missing.values,
            y=missing.index,
            ax=ax,
            palette="Reds_r"
        )
        ax.set_title("Missing Values Per Column")
        ax.set_xlabel("Missing Count")
        st.pyplot(fig)
        plt.close(fig)
        charts_generated += 1

    if charts_generated == 0:
        st.warning("No charts could be generated for this dataset.")

    return charts_generated