import cohere
import os

# ---------------------------------------------------------
# SECURITY: API Key configuration.
# Use environment variables in production.
# ---------------------------------------------------------
api_key = "PASTE_YOUR_COHERE_API_KEY_HERE"

# Init client
co = cohere.ClientV2(api_key)

# Mock Dataset: Mixed financial headlines (Signal vs Noise)
docs = [
    "Apple Inc. reports Q3 earnings beat expectations.",           # Relevant
    "How to bake a perfect apple pie in 30 minutes.",              # Noise
    "Federal Reserve pauses interest rate hikes.",                 # Relevant
    "New iPhone 16 leaks suggest design changes.",                 # Semi-relevant
    "The weather in London is rainy today.",                       # Noise
    "Tech stocks rally as inflation data cools down."              # Relevant
]

# Query context
query = "What is happening in the US stock market?"

print(f"Query: '{query}'")
print(">>> Reranking documents using Cohere Rerank v3...")

try:
    # Rerank execution
    results = co.rerank(
        model="rerank-english-v3.0",
        query=query,
        documents=docs,
        top_n=3
    )

    print("\n--- Top Relevant Headlines ---")
    for idx, result in enumerate(results.results):
        print(f"Rank {idx+1}: {docs[result.index]}")
        print(f"        (Relevance Score: {result.relevance_score:.4f})")
    print("------------------------------\n")

except Exception as e:
    print(f"Error during reranking: {e}")