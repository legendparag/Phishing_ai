def explain_features(features):

    reasons = []

    if features["suspicious_tld"] == 1:
        reasons.append("suspicious top-level domain")

    if features["brand_keyword"] > 0:
        reasons.append("brand keyword present in URL")

    if features["domain_entropy"] > 3.5:
        reasons.append("domain appears randomly generated")

    if features["subdomain_risk"] == 1:
        reasons.append("too many subdomains")

    if features["domain_digit_ratio"] > 0.2:
        reasons.append("high number of digits in domain")

    if features["symbol_ratio"] > 0.1:
        reasons.append("unusual symbol usage in URL")

    if features["domain_length_score"] == 1:
        reasons.append("unusually long domain")

    if features["has_ip"] == 1:
        reasons.append("IP address used instead of domain")

    return reasons