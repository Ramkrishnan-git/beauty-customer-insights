import argparse
from pathlib import Path
import re
import pandas as pd
import matplotlib.pyplot as plt

def find_col(df, candidates):
    lower = {c.lower().strip(): c for c in df.columns}
    for candidate in candidates:
        if candidate in lower:
            return lower[candidate]
    for c in df.columns:
        if any(candidate in c.lower() for candidate in candidates):
            return c
    return None

def main():
    parser = argparse.ArgumentParser(description="Basic exploratory analysis of beauty product reviews.")
    parser.add_argument("--input", required=True, help="Path to a review CSV file")
    parser.add_argument("--output", default="reports", help="Output folder")
    args = parser.parse_args()

    input_path = Path(args.input)
    output = Path(args.output)
    output.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(input_path, low_memory=False)
    print(f"Loaded {len(df):,} rows and {len(df.columns)} columns")
    print("Columns:", list(df.columns))

    df.columns = [str(c).strip() for c in df.columns]
    rating_col = find_col(df, ["rating", "stars", "score"])
    text_col = find_col(df, ["review_text", "reviewtext", "content", "text", "review"])
    product_col = find_col(df, ["product_name", "productname", "displayname", "product"])
    brand_col = find_col(df, ["brand_name", "brandname", "brand"])

    df.isna().sum().sort_values(ascending=False).to_csv(output / "missing_values.csv", header=["missing_count"])
    df.describe(include="all").transpose().to_csv(output / "descriptive_summary.csv")

    if rating_col:
        ratings = pd.to_numeric(df[rating_col], errors="coerce").dropna()
        ratings.value_counts().sort_index().to_csv(output / "rating_counts.csv", header=["count"])
        if not ratings.empty:
            ax = ratings.value_counts().sort_index().plot(kind="bar", title="Review Rating Distribution")
            ax.set_xlabel("Rating")
            ax.set_ylabel("Number of reviews")
            plt.tight_layout()
            plt.savefig(output / "rating_distribution.png", dpi=160)
            plt.close()
    else:
        print("No rating column detected; skipped rating chart.")

    for label, col in [("product", product_col), ("brand", brand_col)]:
        if col and rating_col:
            temp = df[[col, rating_col]].copy()
            temp[rating_col] = pd.to_numeric(temp[rating_col], errors="coerce")
            summary = temp.groupby(col)[rating_col].agg(["count", "mean"]).sort_values("count", ascending=False)
            summary.to_csv(output / f"{label}_rating_summary.csv")

    if text_col:
        texts = df[text_col].dropna().astype(str)
        words = re.findall(r"[a-zA-Z]{3,}", " ".join(texts).lower())
        stop = {"the","and","for","this","that","with","was","are","but","not","you","have","had","it","its","they","them","from","very","one","use","using","product"}
        freq = pd.Series([w for w in words if w not in stop]).value_counts().head(30)
        freq.to_csv(output / "frequent_review_terms.csv", header=["count"])
        if not freq.empty:
            ax = freq.sort_values().plot(kind="barh", title="Most Frequent Review Terms")
            ax.set_xlabel("Frequency")
            plt.tight_layout()
            plt.savefig(output / "frequent_review_terms.png", dpi=160)
            plt.close()
    else:
        print("No review text column detected; skipped text exploration.")

    print(f"Finished. Outputs saved in: {output.resolve()}")
    print("Review the output and dataset fields before drawing conclusions.")

if __name__ == "__main__":
    main()
