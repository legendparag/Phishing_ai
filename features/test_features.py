import pandas as pd
from features.url_features import extract_url_features

INPUT_PATH = "data/processed/urls_clean.csv"
OUTPUT_PATH = "data/processed/url_features.csv"

def main():
    df = pd.read_csv(INPUT_PATH)

    feature_rows = []
    for url in df["url"]:
        feature_rows.append(extract_url_features(url))

    X = pd.DataFrame(feature_rows)
    y = df["label"].reset_index(drop=True)

    final_df = pd.concat([X, y], axis=1)
    final_df.to_csv(OUTPUT_PATH, index=False)

    print("Feature dataset created.")
    print("Shape:", final_df.shape)

if __name__ == "__main__":
    main()