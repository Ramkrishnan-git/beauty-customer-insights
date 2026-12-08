# Beauty Customer Insights — Data Science Problem Definition

## Business problem
Beauty retailers and brands may struggle to turn large volumes of product reviews into actionable insights about customer preferences, satisfaction and recurring complaints.

## Project goal
Explore publicly available beauty product and customer-review data, summarize feedback patterns, and test a simple baseline model for classifying positive reviews.

> This repository is a starter project and proposal. It does not contain completed analysis results. Run the workflow on the downloaded dataset before reporting findings.

## Dataset
Proposed source: [Sephora Products and Skincare Reviews — Kaggle](https://www.kaggle.com/datasets/nadyinky/sephora-products-and-skincare-reviews)

1. Download the dataset from Kaggle.
2. Extract the files into `data/raw/`.
3. Do not upload raw data to GitHub unless the dataset's licence and terms explicitly permit redistribution.
4. Check the actual column names before analysis. The script attempts to identify common review fields, but may need small edits for the downloaded version.

Expected possible fields include rating, review text, review title, product/brand name, recommendation flag, review date and helpful votes. Availability varies by file/version.

## Setup (Windows)
```bash
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Run
Place a review CSV in `data/raw/` and run:
```bash
python src/analyze_reviews.py --input data/raw/reviews.csv --output reports
```

The script creates basic summary CSVs and charts. It does not train a predictive model yet; first inspect the dataset and summaries, then extend the workflow.

## Proposed analysis
1. Inspect rows, columns, data types and missing values.
2. Clean duplicate and invalid records.
3. Explore rating distribution and category/brand feedback.
4. Review frequent terms in positive and negative reviews.
5. Add TF-IDF + Logistic Regression as a baseline classifier after validating the target definition.
6. Evaluate with precision, recall, F1-score and confusion matrix.

## Limitations
Public reviews are self-selected and may not represent all customers. Correlation does not establish causation. This project is not medical advice and should not infer an individual's skin or health needs.

## References
- McKinsey, [State of Beauty 2025](https://www.mckinsey.com/industries/consumer-packaged-goods/our-insights/state-of-beauty-2025)
- McKinsey, [Beauty categories and channels shaping 2030](https://www.mckinsey.com/industries/consumer-packaged-goods/our-insights/state-of-beauty)
- Zenoti, [2025 Beauty and Wellness Benchmark Report](https://www.zenoti.com/wp-content/uploads/2025/09/2025_Benchmark-Report_Rebranded_Final.pdf)
- [Kaggle dataset](https://www.kaggle.com/datasets/nadyinky/sephora-products-and-skincare-reviews)
