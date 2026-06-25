# 🔍 Concurrent Web Crawler & Search Engine

<p align="center">
  <b>A multithreaded search engine built from scratch in Python.</b><br>
  Crawl websites concurrently, build an inverted index, and perform ranked keyword search.
</p>

<p align="center">

  <img src="https://img.shields.io/badge/Python-3.10+-blue?logo=python" />

  <img src="https://img.shields.io/badge/Concurrency-Threading-green" />

  <img src="https://img.shields.io/badge/Algorithm-BFS-orange" />

  <img src="https://img.shields.io/badge/Search-Inverted%20Index-red" />

  <img src="https://img.shields.io/badge/Networking-HTTP-lightgrey" />

  <img src="https://img.shields.io/badge/Status-Completed-success" />

</p>

---

## 🚀 Overview

This project implements the core components of a search engine from scratch:

- 🌐 Concurrent Web Crawling
- 🧵 Multithreading & Synchronization
- 📄 HTML Parsing & Text Extraction
- 📚 Inverted Index Construction
- 🔎 Query Processing
- 📈 Relevance-Based Ranking

The crawler explores webpages using **Breadth-First Search (BFS)** while multiple worker threads fetch and process pages concurrently. Crawled documents are indexed into a searchable inverted index, enabling fast keyword-based retrieval.
---
## ✨ Features

### 🌐 Concurrent Web Crawling

- Multithreaded crawling using Python `threading`
- Producer–Consumer architecture with thread-safe queues
- Thread-safe URL management using locks
- Breadth-First Search (BFS) based traversal
- Configurable crawl depth and page limits
- Duplicate URL detection and elimination

### 📄 Document Processing

- HTML parsing using BeautifulSoup
- Text extraction from webpages
- Content cleaning and normalization
- URL normalization and validation
- Filtering of invalid links (`javascript:`, `mailto:`, fragments, etc.)
- Document storage in JSON format

### 🔍 Search Infrastructure

- Text tokenization and normalization
- Stop-word filtering
- Inverted index construction
- Fast keyword-based document retrieval
- Relevance scoring using term frequencies
- Multi-keyword query support
- Ranked search results

### ⚡ Concurrency & Systems Concepts

- Multithreading
- Thread synchronization using locks
- Shared resource management
- Producer–Consumer pattern
- Concurrent task execution

### 🧠 Algorithms & Data Structures

- Breadth-First Search (BFS)
- Hash-based indexing
- Queue-based task scheduling
- Set-based duplicate detection
- Dictionary-based inverted indexing

### 📚 Information Retrieval

- Query processing
- Keyword matching
- Document ranking
- Inverted indexing
- Search result scoring

## 🏗️ Architecture

```text
                 Seed URL
                     │
                     ▼
        Concurrent Web Crawler
                     │
                     ▼
          HTML Page Retrieval
                     │
                     ▼
           Text Extraction
                     │
                     ▼
            Document Storage
                     │
                     ▼
             Inverted Index
                     │
                     ▼
              Query Engine
                     │
                     ▼
             Ranked Results
```
## 📁 Project Structure

```text
search_engine/
│
├── crawler.py
├── indexer.py
├── search.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   ├── sample_documents.json
│   └── sample_inverted_index.json
│
└── screenshots/
```

---

## ⚙️ How It Works

### Step 1: Crawl

The crawler starts from a seed URL and explores webpages using a concurrent Breadth-First Search (BFS) traversal strategy.

```bash
python crawler.py
```

Input:

```text
https://python.org
```

Output:

```text
data/documents.json
```

The crawler:

* Fetches webpages concurrently using multiple worker threads
* Extracts visible text content
* Discovers new URLs
* Prevents duplicate crawling using a visited URL set
* Stores extracted documents locally

---

### Step 2: Build the Inverted Index

The collected documents are processed and transformed into an inverted index for efficient search.

```bash
python indexer.py
```

Output:

```text
data/inverted_index.json
```

Example:

```json
{
  "python": {
    "https://python.org": 12,
    "https://docs.python.org": 8
  }
}
```

The index maps each keyword to the documents containing it along with occurrence counts.

---

### Step 3: Search

Run the search engine:

```bash
python search.py
```

Example query:

```text
python threading
```

Example output:

```text
1. https://docs.python.org
   Score: 20

2. https://python.org
   Score: 12
```

The search engine:

* Tokenizes and normalizes user queries
* Removes stop words
* Looks up matching documents from the inverted index
* Computes relevance scores using term frequencies
* Returns ranked search results

---

## 🧠 Concepts Implemented

### Operating Systems

* Threads
* Synchronization
* Locks
* Shared Resources

### Concurrency

* Producer–Consumer Pattern
* Thread Coordination
* Concurrent Task Execution
* Thread-Safe Data Structures

### Data Structures

* Queue
* Set
* Dictionary
* Hash-Based Indexing

### Algorithms

* Breadth-First Search (BFS)
* Search Ranking
* URL Deduplication

### Information Retrieval

* Tokenization
* Text Normalization
* Stop-Word Filtering
* Inverted Index Construction
* Query Processing
* Relevance Ranking

---

## 🚧 Challenges Faced

* Preventing duplicate URL crawling
* Managing shared state safely across multiple threads
* Handling invalid links (`javascript:`, `mailto:`, fragments, etc.)
* Limiting crawl depth and page growth
* Building efficient keyword lookups using inverted indexes
* Balancing crawl performance with thread synchronization

---

## 🔮 Future Improvements

* TF-IDF Based Ranking
* PageRank-Inspired Scoring
* Async Crawling using `asyncio`
* Distributed Crawling Architecture
* Flask/FastAPI Search Interface
* Database-Backed Storage
* Incremental Index Updates
* Search Result Snippets
* Domain-Specific Crawling Rules

---

## 📚 Key Learnings

This project provided hands-on experience with:

* Concurrent software design
* Search engine architecture
* Information retrieval systems
* Multithreaded programming
* Thread synchronization and locking
* Graph traversal using BFS
* Networking and web scraping
* End-to-end system development
* Building scalable software components from scratch

```
```
