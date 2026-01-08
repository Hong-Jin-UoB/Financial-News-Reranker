# Financial News Reranker

A Python tool implementing **Semantic Search** to filter financial news headlines. 
Powered by **Cohere Rerank v3**.

## Overview
In high-frequency trading or market analysis, filtering noise is critical. This tool uses the Rerank endpoint to score documents based on semantic relevance to a query, rather than just keyword matching.

## Features
- **Noise Reduction:** Filters out irrelevant data (e.g., distinguishing "Apple Inc" from "Apple pie").
- **Semantic Ranking:** Orders results by relevance score.
- **Integration:** Uses Cohere Python SDK V2.

## Quick Start

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
2. **Configuration** Add your Cohere API Key in ranker.py.

3. **Run**
   ```bash
   python ranker.py
   ```