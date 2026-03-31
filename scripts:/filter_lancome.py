import pandas as pd

# Load both files
products = pd.read_csv("data/product_info.csv")
reviews = pd.read_csv("data/reviews_0-250.csv")

# Filter reviews to Lancôme only
lancome_reviews = reviews[reviews["brand_name"].str.lower() == "lancôme"]

print(f"Total reviews in dataset: {len(reviews)}")
print(f"Lancôme reviews: {len(lancome_reviews)}")
print()

# Preview the actual review text
print("=== SAMPLE REVIEW TEXTS ===")
for i, row in lancome_reviews.head(5).iterrows():
    print(f"Product: {row['product_name']}")
    print(f"Rating: {row['rating']}")
    print(f"Review: {row['review_text'][:200]}")
    print("---")

# Save Lancôme reviews to their own file
lancome_reviews.to_csv("data/lancome_reviews_clean.csv", index=False)
print(f"\nSaved to data/lancome_reviews_clean.csv")
