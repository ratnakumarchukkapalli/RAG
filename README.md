# Personal Finance RAG Assistant

> **Learning ML by Building**: An end-to-end RAG system for intelligent expense queries

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/)
[![Status](https://img.shields.io/badge/Status-In%20Progress-yellow.svg)]()

---

## 📋 Project Overview

A Retrieval-Augmented Generation (RAG) system that enables natural language queries over personal expense data. Built as a learning project to understand ML concepts through hands-on implementation.

**Example Queries:**
- "How much did I spend on groceries last month?"
- "Show me all dining expenses over ₹500"
- "What were my biggest expenses this year?"

---

## 🎯 Learning Goals

- ✅ **Day 1**: Data preprocessing and ETL pipeline
- ⏳ **Day 2**: Understanding embeddings and sentence-transformers
- ⏳ **Day 3**: Vector databases and similarity search
- ⏳ **Day 4**: RAG pipeline and LLM integration
- ⏳ **Day 5**: Web interface with Streamlit

---

## 🏗️ Architecture

```
┌─────────────────┐
│  Expense Data   │  (SQLite database - 480 records)
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Data Extraction │  (database.py) ✅ Complete
│   & Formatting  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   Embeddings    │  (embeddings.py) ⏳ Next
│ (Text→Vectors)  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Vector Store   │  (vectorstore.py)
│   (ChromaDB)    │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  RAG Pipeline   │  (rag_pipeline.py)
│  Query→Answer   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Streamlit UI    │  (app.py)
│  Web Interface  │
└─────────────────┘
```

---

## 📊 Data Statistics

- **Total Expenses**: 480 records
- **Date Range**: January 2025 - October 2025
- **Categories**: 
  - Personal (210 records)
  - HOME Purpose (117 records)
  - MonthlyBills (103 records)
  - LOANS/CC (27 records)
  - Savings (23 records)

---

## 🛠️ Tech Stack

### Core Technologies
- **Python 3.9+** - Programming language
- **SQLite** - Expense data storage
- **Sentence-Transformers** - Text embeddings
- **ChromaDB** - Vector database
- **LM Studio** - Local LLM (Llama 3.2)
- **Streamlit** - Web interface

### ML Concepts Covered
- Data preprocessing for ML
- Semantic embeddings
- Vector similarity search
- Retrieval-Augmented Generation (RAG)
- Prompt engineering
- Local LLM inference

---

## 📁 Project Structure

```
expense-rag-assistant/
├── README.md                 # This file
├── requirements.txt          # Python dependencies
│
├── src/
│   ├── database.py          # ✅ Data extraction & formatting
│   ├── embeddings.py        # ⏳ Embedding generation
│   ├── vectorstore.py       # ⏳ Vector storage & search
│   ├── rag_pipeline.py      # ⏳ Complete RAG system
│   └── app.py               # ⏳ Streamlit interface
│
├── docs/
│   ├── day1_data_preprocessing.md    # ✅ Day 1 learnings
│   ├── day2_embeddings.md            # ⏳ Coming next
│   └── ... (more documentation)
│
├── data/
│   └── chroma_db/           # Vector database storage
│
└── notebooks/               # Learning experiments
    └── (coming soon)
```

---

## 🚀 Getting Started

### Prerequisites
```bash
# Python 3.9+
python3 --version

# LM Studio installed and running
# Download from: https://lmstudio.ai
# Model: llama-3.2-3b-instruct
```

### Installation

1. **Clone or create project directory:**
   ```bash
   mkdir expense-rag-assistant
   cd expense-rag-assistant
   ```

2. **Create virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On macOS/Linux
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Test data extraction:**
   ```bash
   python src/database.py
   ```

---

## 📚 Learning Documentation

Each day's progress is documented in detail:

- **[Day 1: Data Preprocessing](docs/day1_data_preprocessing.md)** ✅
  - SQL vs Semantic Search
  - Natural language formatting
  - ETL pipeline concepts
  - 480 expense records processed

- **Day 2: Embeddings** (Coming next)
  - What are embeddings?
  - Sentence-transformers deep dive
  - Vector representations
  - Similarity metrics

---

## 💡 Key ML Concepts

### 1. Traditional Search vs Semantic Search

**Traditional (SQL):**
```sql
SELECT * FROM expenses WHERE description LIKE '%food%'
```
❌ Only finds exact word "food"

**Semantic (RAG):**
```
Query: "Show me food expenses"
```
✅ Finds: groceries, restaurant, dining, snacks, etc.

### 2. Why RAG Works

```
User Question
    ↓
Convert to Vector (Embedding)
    ↓
Search Similar Vectors
    ↓
Retrieve Relevant Expenses
    ↓
Give Context to LLM
    ↓
Generate Natural Answer
```

### 3. Data Quality Matters

> "The quality of your RAG system depends on the quality of your data formatting"

**Bad:** `500|groceries|personal`  
**Good:** `On January 15, 2025, I spent ₹500.00 on groceries under Personal category`

---

## 🎓 Resume-Worthy Features

- [x] **ETL Pipeline**: Extract from SQLite, transform to natural language, load for embedding
- [ ] **Semantic Search**: Vector similarity using sentence-transformers
- [ ] **Vector Database**: Efficient storage and retrieval with ChromaDB
- [ ] **RAG Architecture**: Complete retrieval-augmented generation pipeline
- [ ] **Local LLM Integration**: Privacy-preserving inference with LM Studio
- [ ] **Interactive UI**: Streamlit dashboard with real-time queries

---

## 📝 Resume Bullet Point (In Progress)

> Developing end-to-end RAG system for natural language financial queries, implementing semantic search over 480+ expense records using Python, sentence-transformers, and ChromaDB. Integrated local LLM (Llama 3.2) for privacy-preserving inference. Built data preprocessing pipeline transforming structured database records into context-rich embeddings for accurate semantic retrieval.

**Technologies:** Python, Machine Learning, RAG, Sentence-Transformers, ChromaDB, LM Studio, SQLite, Streamlit

---

## 🔜 Next Steps

1. **Day 2**: Build embedding generation system
2. **Day 3**: Set up ChromaDB vector storage
3. **Day 4**: Implement complete RAG pipeline
4. **Day 5**: Create Streamlit web interface
5. **Bonus**: Add unit tests and optimization

---

## 📖 References & Learning Resources

- [Sentence-Transformers Documentation](https://www.sbert.net/)
- [ChromaDB Documentation](https://docs.trychroma.com/)
- [RAG Concepts](https://www.pinecone.io/learn/retrieval-augmented-generation/)
- [LM Studio](https://lmstudio.ai/)

---

## 🤝 Learning Approach

This project follows a **"Learn by Building"** methodology:
1. Understand the concept deeply
2. Implement with detailed comments
3. Test with real data
4. Document learnings
5. Build on previous work

**Goal:** Not just build a working system, but **understand every component** for interviews and future ML work.

---

## 📊 Progress Tracker

- [x] **Phase 1**: Project setup and planning
- [x] **Phase 2**: Data layer (Day 1)
- [ ] **Phase 3**: Embedding layer (Day 2)
- [ ] **Phase 4**: Vector storage (Day 3)
- [ ] **Phase 5**: RAG pipeline (Day 4)
- [ ] **Phase 6**: Web interface (Day 5)
- [ ] **Phase 7**: Documentation and refinement

---

**Status:** 🟢 Active Development  
**Current Focus:** Day 2 - Understanding Embeddings  
**Last Updated:** January 4, 2025
