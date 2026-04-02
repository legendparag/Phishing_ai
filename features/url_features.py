import re
import tldextract
import math
from urllib.parse import urlparse
from collections import Counter

SUSPICIOUS_WORDS = [
    "login","secure","verify","account",
    "update","bank","confirm","signin"
]

SUSPICIOUS_TLDS = [
    "zip","review","country","kim","cricket",
    "science","work","party","gq","tk","cf","xyz","top"
]

BRAND_KEYWORDS = [
    "paypal","apple","amazon","google",
    "microsoft","facebook","bank",
    "netflix","instagram","linkedin"
]


def entropy(string):
    prob = [n_x/len(string) for x,n_x in Counter(string).items()]
    return -sum(p * math.log2(p) for p in prob)


def extract_url_features(url):

    features = {}

    parsed = urlparse(url)
    netloc = parsed.netloc
    path = parsed.path

    ext = tldextract.extract(url)

    # ---------- ORIGINAL FEATURES ----------
    SUSPICIOUS_PATH_WORDS = [
        "verify","update","password","billing","secure","confirm","signin"
    ]
    REDIRECT_WORDS = ["redirect","auth","session","login"]

    features["redirect_keyword"] = sum(word in url.lower() for word in REDIRECT_WORDS)
    features["param_count"] = parsed.query.count("&") + (1 if parsed.query else 0)
    features["excessive_dots"] = 1 if url.count(".") > 4 else 0
    features["brand_prefix"] = 1 if any(netloc.startswith(b) for b in BRAND_KEYWORDS) else 0
    features["suspicious_path_word"] = sum(word in path.lower() for word in SUSPICIOUS_PATH_WORDS)
    features["url_length"] = len(url)
    features["dot_count"] = url.count(".")
    features["hyphen_count"] = url.count("-")
    features["special_char_count"] = len(re.findall(r"[@?=]", url))
    features["has_ip"] = 1 if re.search(r"\d+\.\d+\.\d+\.\d+", netloc) else 0
    features["https"] = 1 if parsed.scheme == "https" else 0
    features["path_length"] = len(path)
    features["digit_count"] = sum(char.isdigit() for char in url)
    features["suspicious_word_count"] = sum(word in url.lower() for word in SUSPICIOUS_WORDS)
    features["tld_length"] = len(ext.suffix)

    # ---------- NEW FEATURES ----------
    # double slash redirect
    features["double_slash_redirect"] = 1 if url.count("//") > 1 else 0

    # @ symbol usage
    features["at_symbol"] = 1 if "@" in url else 0

    # url entropy (randomness)
    features["url_entropy"] = entropy(url)

    # long path flag
    features["long_path_flag"] = 1 if len(path) > 50 else 0

    # multiple hyphen flag
    features["multiple_hyphen_flag"] = 1 if url.count("-") > 3 else 0

    # subdomain entropy
    subdomain = netloc.split(".")[0]
    features["subdomain_entropy"] = entropy(subdomain)

    # query length
    features["query_length"] = len(parsed.query)

    # fragment present
    features["fragment_present"] = 1 if parsed.fragment != "" else 0
    # digit ratio in domain
    features["domain_digit_ratio"] = sum(c.isdigit() for c in netloc) / max(len(netloc), 1)

    # symbol ratio
    features["symbol_ratio"] = sum(c in "-_@" for c in url) / max(len(url), 1)

    # subdomain risk
    subdomains = netloc.split(".")[:-2]
    features["subdomain_risk"] = 1 if len(subdomains) > 3 else 0

    # domain length score
    features["domain_length_score"] = 1 if len(netloc) > 25 else 0

    features["domain_length"] = len(netloc)

    features["subdomain_count"] = netloc.count(".") - 1

    features["path_depth"] = path.count("/")

    features["suspicious_tld"] = 1 if ext.suffix in SUSPICIOUS_TLDS else 0

    features["domain_entropy"] = entropy(netloc)

    features["brand_keyword"] = sum(word in url.lower() for word in BRAND_KEYWORDS)

    return features