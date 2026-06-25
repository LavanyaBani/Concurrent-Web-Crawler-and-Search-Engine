import json
import os
import re
from collections import defaultdict

STOP_WORDS = {
    "the", "is", "and", "of", "to", "a", "in", "for",
    "on", "with", "as", "by", "at", "from", "or", "an",
    "be", "this", "that", "are", "was", "were", "it", "has", "have",
    "but", "not", "what", "all", "we", "when", "your", "can", "said"
}

def tokenize_and_normalize(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z0-9\s]', ' ', text)
    tokens = text.split()
    tokens = [token for token in tokens if token not in STOP_WORDS]
    return tokens

def load_index(filepath="data/inverted_index.json"):
    if not os.path.exists(filepath):
        print("Error: 'data/inverted_index.json' not found. Run the indexer first")
        return {}
    
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)

def search(query, index, top_k=10, debug=False):
    query_words = tokenize_and_normalize(query)
    
    if debug:
        print(f"[DEBUG] Processed query tokens: {query_words}\n")
        
    if not query_words:
        return []

    scores = defaultdict(int)
    matches = defaultdict(int) 
    
    for word in set(query_words):
        postings = index.get(word, {})
        
        for url, count in postings.items():
            scores[url] += count
            matches[url] += 1  
            
    ranked_results = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    
 
    final_results = []
    for url, score in ranked_results[:top_k]:
        final_results.append({"url": url, "score": score, "matched_terms": matches[url]})
        
    return final_results

def main():
    print("--- Mini Search Engine---")
    print("Loading index into memory...")
    
    index = load_index()
    
    if not index:
        return
        
    print(f"Loaded {len(index)} unique keywords into RAM.\n")
    print("Type 'quit' to stop.\n")
    
    while True:
        try:
            query = input("Search> ").strip()
            
            if query.lower() in ['exit', 'quit']:
                print("Goodbye!")
                break
                
            if not query:
                continue
                
            results = search(query, index, top_k=5, debug=True)
            
            if not results:
                print("No results found.\n")
                continue
                
            print(f"Found {len(results)} results:\n")
           
            for i, res in enumerate(results, 1):
                print(f"{i}. {res['url']}")
                print(f"   Score: {res['score']} | Matched Terms: {res['matched_terms']}\n")
                
        except KeyboardInterrupt:
            print("\nExiting.")
            break

if __name__ == "__main__":
    main()