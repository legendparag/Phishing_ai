import pandas as pd

phish = pd.read_csv("data/raw/phishing-urls.csv")
legit = pd.read_csv("data/raw/legitimate-urls.csv")

def build_url(df):
    return df["Protocol"] + "://" + df["Domain"] + df["Path"]

phish_urls = pd.DataFrame({
    "url": build_url(phish),
    "label": 1
})

legit_urls = pd.DataFrame({
    "url": build_url(legit),
    "label": 0
})

df = pd.concat([phish_urls, legit_urls], ignore_index=True)
df.drop_duplicates(inplace=True)
df.dropna(inplace=True)

df.to_csv("data/raw/urls.csv", index=False)

print("Final dataset size:", df.shape)
print(df["label"].value_counts())