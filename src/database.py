"""
database.py - Data Extraction Layer for RAG System

ML Concepts Covered:
- Data preprocessing for embeddings
- Context-aware text formatting
- Structured data → Natural language conversion
- Data quality impact on ML performance

Author: Your Name
Date: 2025-01-04
Part of: Personal Finance RAG Assistant

This module extracts expense data from SQLite and formats it
for semantic embedding. Rich, contextual text improves embedding
quality and ultimately the RAG system's ability to understand queries.
"""

import sqlite3
from typing import List, Dict, Optional
from datetime import datetime


class ExpenseDatabase:
    """
    Extracts and preprocesses expense data for RAG system.
    
    Design Principles:
    - Centralized data access (single source of truth)
    - Consistent formatting (all text follows same pattern)
    - Easy to test and modify (separation of concerns)
    
    ML Relevance:
    In traditional databases, you query with exact matches.
    In RAG, you get ALL data once, embed it, then use
    vector similarity for "smart" searching.
    """
    
    def __init__(self, db_path: str):
        """
        Initialize database connection.
        
        Args:
            db_path: Path to SQLite database file
            
        Design Note:
        We store the path but don't create connection yet.
        This is "lazy loading" - only connect when needed.
        Prevents issues with connection timeouts and locks.
        
        ML Note:
        We keep this simple - just read data.
        No complex SQL queries needed because vector search
        handles the "finding similar items" intelligently.
        """
        self.db_path = db_path
        
    def connect(self) -> sqlite3.Connection:
        """
        Create database connection.
        
        Returns:
            SQLite connection object
            
        Design Pattern:
        Separate method for connection allows us to:
        - Add error handling in one place
        - Switch to connection pooling later if needed
        - Make testing easier (can mock this method)
        """
        return sqlite3.connect(self.db_path)
    
    def get_all_expenses(self) -> List[Dict]:
        """
        Fetch all expenses from database.
        
        Returns:
            List of expense dictionaries with keys:
            - id: Unique identifier
            - date: Expense date (ISO format)
            - description: What was purchased
            - amount: Cost in rupees
            - category: Expense category
            
        ML Concept: Why get ALL data?
        
        Traditional Database Thinking:
        "Query only what you need with WHERE clauses"
        
        Vector Database Thinking:
        "Load everything once, embed it, then search semantically"
        
        Benefits of our approach:
        1. Vector DB handles filtering efficiently
        2. Complete semantic coverage (no missing data)
        3. More data = better search results
        4. User can ask any question about any time period
        
        Example:
        User asks: "dining expenses last month"
        - We don't need WHERE date > 'last month'
        - Vector search finds semantically similar items
        - Metadata filtering handles time constraints
        """
        conn = self.connect()
        cursor = conn.cursor()
        
        # Get all expense fields we need
        query = """
            SELECT id, date, description, amount, category 
            FROM expenses 
            ORDER BY date DESC
        """
        
        cursor.execute(query)
        rows = cursor.fetchall()
        conn.close()
        
        # Convert from tuples to dictionaries
        # Why? Dictionaries are more readable and flexible
        # expense['description'] vs expense[2]
        expenses = []
        for row in rows:
            expenses.append({
                'id': row[0],
                'date': row[1],
                'description': row[2],
                'amount': row[3],
                'category': row[4]
            })
            
        return expenses
    
    def format_for_embedding(self, expense: Dict) -> str:
        """
        Convert expense to embedding-ready natural language text.
        
        ⭐ THIS IS THE MOST IMPORTANT FUNCTION FOR ML QUALITY! ⭐
        
        Args:
            expense: Dictionary with expense data
            
        Returns:
            Natural language string optimized for embedding
            
        ML Concepts Applied Here:
        
        1. NATURAL LANGUAGE FORMAT
           Why: Embedding models are trained on human text
           Bad: "500|groceries|personal"
           Good: "On January 15, 2025, I spent ₹500.00 on groceries"
           
        2. RICH CONTEXT
           Why: More context = more semantic meaning
           - Date (when)
           - Amount (how much)
           - Description (what)
           - Category (type)
           All contribute to understanding the expense
           
        3. CONSISTENT STRUCTURE
           Why: Same pattern across all expenses
           - Helps model learn the structure
           - Makes embeddings more comparable
           - Easier for LLM to understand context
           
        4. HUMAN READABLE
           Why: Helps LLM generate natural answers
           - Easy to show in retrieved context
           - User can verify what was found
           - Transparency in RAG system
        
        Example Transformation:
        
        Input (structured):
        {
            'date': '2025-01-15',
            'description': 'Groceries',
            'amount': 500.0,
            'category': 'Personal'
        }
        
        Output (natural language):
        "On January 15, 2025, I spent ₹500.00 on Groceries under Personal category"
        
        Why this format works well:
        - Reads naturally (like a sentence)
        - Contains all important information
        - Easy to embed semantically
        - LLM can easily understand and use it
        """
        # Parse date to natural format
        # "2025-01-15" → "January 15, 2025"
        try:
            # Handle both ISO datetime and date strings
            date_str_raw = expense['date'].split('T')[0]  # Remove time if present
            date_obj = datetime.fromisoformat(date_str_raw)
            date_str = date_obj.strftime("%B %d, %Y")  # Full month name format
        except (ValueError, AttributeError):
            # Fallback if date parsing fails
            date_str = expense['date']
        
        # Format amount with currency symbol and 2 decimal places
        amount_str = f"₹{expense['amount']:.2f}"
        
        # Create natural language sentence
        # Pattern: "On [date], I spent [amount] on [description] under [category] category"
        text = (
            f"On {date_str}, I spent {amount_str} on "
            f"{expense['description']} under {expense['category']} category"
        )
        
        return text
    
    def get_formatted_expenses(self) -> List[Dict]:
        """
        Get all expenses with added formatted text for embedding.
        
        Returns:
            List of expenses with additional 'formatted_text' key
            
        ML Design Decision:
        We keep BOTH original data AND formatted text:
        
        Original Data (metadata):
        - For filtering (date ranges, categories)
        - For display (show amount, date)
        - For updates/deletes (use ID)
        
        Formatted Text (for embedding):
        - Converted to vectors
        - Used for semantic search
        - Provides context for LLM
        
        This dual approach gives us:
        ✓ Powerful semantic search (from embeddings)
        ✓ Precise filtering (from metadata)
        ✓ Rich context for answers (from both)
        
        Example output:
        [
            {
                'id': 1,
                'date': '2025-01-15',
                'description': 'Groceries',
                'amount': 500.0,
                'category': 'Personal',
                'formatted_text': 'On January 15, 2025, I spent ₹500.00 on Groceries...'
            },
            ...
        ]
        """
        expenses = self.get_all_expenses()
        
        # Add formatted text to each expense
        for expense in expenses:
            expense['formatted_text'] = self.format_for_embedding(expense)
            
        return expenses
    
    def get_category_summary(self) -> Dict[str, int]:
        """
        Get count of expenses by category.
        
        Returns:
            Dictionary mapping category name to count
            
        Use Cases:
        1. Data exploration (understand your data)
        2. Quality check (any categories with very few items?)
        3. Future work (category-specific embeddings?)
        
        ML Note: Data Distribution Matters!
        
        Imbalanced data can affect search quality:
        - 1000 "Personal" expenses
        - 5 "Savings" expenses
        
        Vector search might be biased toward common categories.
        
        Solutions (for future):
        - Category-specific embedding models
        - Weighted retrieval
        - Balanced sampling
        
        For now, just good to be aware of distribution!
        
        Example output:
        {
            'Personal': 450,
            'MonthlyBills': 120,
            'HOME Purpose': 80,
            'LOANS/CC': 45,
            'Savings': 30
        }
        """
        conn = self.connect()
        cursor = conn.cursor()
        
        query = """
            SELECT category, COUNT(*) as count
            FROM expenses
            GROUP BY category
            ORDER BY count DESC
        """
        
        cursor.execute(query)
        rows = cursor.fetchall()
        conn.close()
        
        return {row[0]: row[1] for row in rows}
    
    def get_total_expenses_count(self) -> int:
        """
        Get total number of expenses in database.
        
        Returns:
            Count of all expenses
            
        Useful for:
        - Progress tracking during embedding
        - Data validation
        - Performance estimation
        """
        conn = self.connect()
        cursor = conn.cursor()
        
        cursor.execute("SELECT COUNT(*) FROM expenses")
        count = cursor.fetchone()[0]
        conn.close()
        
        return count


# Example usage (for testing during development)
if __name__ == "__main__":
    """
    Test the database module with your actual expenses.
    
    To run this:
    python src/database.py
    """
    import os
    
    # Path to your expenses database
    db_path = "/Users/ratnakumarchukkapalli/Expenses-app/data/expenses.db"
    
    # Check if database exists
    if not os.path.exists(db_path):
        print(f"❌ Database not found at: {db_path}")
        print("Please update the db_path variable with correct path")
        exit(1)
    
    # Create database instance
    print("🔌 Connecting to expenses database...")
    db = ExpenseDatabase(db_path)
    
    # Get summary statistics
    total = db.get_total_expenses_count()
    print(f"📊 Total expenses: {total}")
    
    # Show category distribution
    print("\n📁 Expenses by category:")
    categories = db.get_category_summary()
    for category, count in categories.items():
        print(f"  {category}: {count}")
    
    # Show sample formatted expenses
    print("\n📝 Sample formatted expenses (first 5):")
    expenses = db.get_formatted_expenses()[:5]
    for i, expense in enumerate(expenses, 1):
        print(f"\n{i}. Original: {expense['description']} - ₹{expense['amount']}")
        print(f"   Formatted: {expense['formatted_text']}")
    
    print("\n✅ Database module working correctly!")
    print("\nNext steps:")
    print("1. Review the formatted text - does it look natural?")
    print("2. Check if all important information is included")
    print("3. Ready to move to Day 2: Embeddings!")
