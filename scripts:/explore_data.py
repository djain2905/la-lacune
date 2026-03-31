import pandas as pd

# Load the product info
products = pd.read_csv("data/product_info.csv")

# Load one chunk of reviews
reviews = pd.read_csv("data/reviews_0-250.csv")

# Let's see what we're working with
print("=== PRODUCTS ===")
print(f"Total products: {len(products)}")
print(f"Columns: {list(products.columns)}")
print()

print("=== REVIEWS ===")
print(f"Total reviews: {len(reviews)}")
print(f"Columns: {list(reviews.columns)}")
print()

# Filter to just Lancôme products
lancome_products = products[products["brand_name"].str.lower() == "lancôme"]
print(f"=== LANCÔME PRODUCTS: {len(lancome_products)} ===")
print(lancome_products[["product_name", "rating", "loves_count"]].head(20))
