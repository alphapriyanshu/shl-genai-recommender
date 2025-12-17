import pandas as pd
import csv

from retrieval.retriever import retrieve_candidates
from retrieval.balancer import balance_results

INPUT_FILE = "data/raw/Gen_AI Dataset.xlsx"
OUTPUT_FILE = "submission_predictions.csv"

def main():
    df = pd.read_excel(INPUT_FILE)

    predictions = []

    for query in df["Query"].unique():
        candidates = retrieve_candidates(query, top_k=30)
        final = balance_results(candidates, query, max_results=10)

        for rec in final:
            predictions.append({
                "Query": query,
                "Assessment_url": rec["assessment_url"]
            })

    out_df = pd.DataFrame(predictions)
    out_df.to_csv(OUTPUT_FILE, index=False)

    print("✅ Predictions saved to", OUTPUT_FILE)
    print("Total rows:", len(out_df))


if __name__ == "__main__":
    main()