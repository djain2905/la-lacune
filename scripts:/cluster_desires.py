import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans

# Load desire reviews
df = pd.read_csv("data/lancome_desire_reviews.csv")
df = df.dropna(subset=["review_text"])

# Convert review text into numbers (TF-IDF)
vectorizer = TfidfVectorizer(
    max_features=500,
    stop_words="english",
    ngram_range=(1, 2)  # captures two-word phrases like "cruelty free"
)
X = vectorizer.fit_transform(df["review_text"])

# Group into 8 clusters
NUM_CLUSTERS = 8
model = KMeans(n_clusters=NUM_CLUSTERS, random_state=42, n_init=10)
df["cluster"] = model.fit_predict(X)

# Show top keywords per cluster
print("=== DESIRE CLUSTERS ===\n")
terms = vectorizer.get_feature_names_out()
for i in range(NUM_CLUSTERS):
    cluster_reviews = df[df["cluster"] == i]
    top_terms = [terms[j] for j in model.cluster_centers_[i].argsort()[-8:][::-1]]
    print(f"Cluster {i} ({len(cluster_reviews)} reviews)")
    print(f"Top keywords: {', '.join(top_terms)}")
    print(f"Sample: {cluster_reviews.iloc[0]['review_text'][:200]}")
    print()

# Save
df.to_csv("data/lancome_desires_clustered.csv", index=False)
print("Saved to data/lancome_desires_clustered.csv")
