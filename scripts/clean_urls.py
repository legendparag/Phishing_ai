import pandas as pd
from urllib.parse import urlparse, urlunparse

INPUT_PATH = "data/raw/urls.csv"
OUTPUT_PATH = "data/processed/urls_clean.csv"

def normalize_url(url):
    if not isinstance(url, str):
        return None

    url = url.strip().lower()

    try:
        parsed = urlparse(url)

        # Must have scheme and netloc
        if not parsed.scheme or not parsed.netloc:
            return None

        # Remove fragment (#...)
        parsed = parsed._replace(fragment="")

        # Remove trailing slash (except root)
        path = parsed.path.rstrip("/") if parsed.path != "/" else parsed.path
        parsed = parsed._replace(path=path)

        return urlunparse(parsed)

    except Exception:
        return None


def main():
    df = pd.read_csv(INPUT_PATH)

    # Normalize URLs
    df["url"] = df["url"].apply(normalize_url)

    # Drop invalid URLs
    df.dropna(subset=["url"], inplace=True)

    # Remove duplicates
    df.drop_duplicates(subset=["url"], inplace=True)

    # Reset index
    df.reset_index(drop=True, inplace=True)

    # Save cleaned dataset
    df.to_csv(OUTPUT_PATH, index=False)

    print("Cleaned dataset saved.")
    print("Total rows:", len(df))
    print("Label distribution:")
    print(df["label"].value_counts())


if __name__ == "__main__":
    main()