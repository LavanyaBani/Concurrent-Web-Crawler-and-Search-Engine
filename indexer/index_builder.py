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

def load_documents(filepath="data/documents.json"):
    if not os.path.exists(filepath):
        print("Error: 'data/documents.json' not found. Run the crawler first")
        return {}
    
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)

def tokenize_and_normalize(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z0-9\s]', ' ', text)
    tokens = text.split()
    tokens = [token for token in tokens if token not in STOP_WORDS]
    return tokens

from collections import defaultdict, Counter

def build_inverted_index(documents):

    index = defaultdict(dict)

    for url, text in documents.items():

        words = tokenize_and_normalize(text)

        word_counts = Counter(words)

        for word, count in word_counts.items():

            index[word][url] = count

    return index

def save_index(index, filepath="data/inverted_index.json"):

    os.makedirs("data", exist_ok=True)

    with open(filepath, "w", encoding="utf-8") as f:

        json.dump( index, f, indent=2, ensure_ascii=False)

    print(f"Index successfully saved to {filepath}")

if __name__ == "__main__":
    documents = load_documents()
    
    if documents:
        inverted_index = build_inverted_index(documents)
        
        print(f"Total unique keywords indexed: {len(inverted_index)}")
        
        save_index(inverted_index)
    else:
        print("No documents to index.")