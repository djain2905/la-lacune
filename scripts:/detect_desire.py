import pandas as pd
import re

# Load Lancôme reviews
df = pd.read_csv("data/lancome_reviews_clean.csv")

# Drop rows with no review text
df = df.dropna(subset=["review_text"])

# ── Desire language patterns ──
desire_patterns = [
    r"i wish",
    r"i hope",
    r"i want",
    r"i need",
    r"would love",
    r"would be great",
    r"why (is there |isn't there |don't they |doesn't it |can't they )",
    r"wish (it|they|there|this)",
    r"if only",
    r"needs? to (have|include|add|make|come in)",
    r"should (have|include|add|come in|make|offer)",
    r"doesn't (have|include|come in|exist|offer)",
    r"can't find",
    r"nothing (on the market|exists|like this|available)",
    r"no (product|option|version|shade|formula)",
    r"looking for (a|an|something)",
    r"doesn't exist",
    r"please (make|add|include|create|launch)",
    r"hoping (they|it|lancôme|for)",
    r"want (a|an|this|it|them) to",
]

# Combine into one big pattern
combined_pattern = "|".join(desire_patterns)

def is_desire(text):
    return bool(re.search(combined_pattern, str(text).lower()))

# Apply to every review
df["is_desire"] = df["review_text"].apply(is_desire)

# Filter to just desire reviews
desire_df = df[df["is_desire"] == True].copy()

print(f"Total Lancôme reviews: {len(df)}")
print(f"Desire language reviews: {len(desire_df)}")
print(f"Percentage: {round(len(desire_df)/len(df)*100, 1)}%")
print()
print("=== SAMPLE DESIRE REVIEWS ===")
for i, row in desire_df.head(10).iterrows():
    print(f"Product: {row['product_name']}")
    print(f"Review: {row['review_text'][:300]}")
    print("---")

# Save
desire_df.to_csv("data/lancome_desire_reviews.csv", index=False)
print(f"\nSaved {len(desire_df)} desire reviews to data/lancome_desire_reviews.csv")
