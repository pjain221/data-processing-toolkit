#!/usr/bin/env python3
"""
Data Processing Toolkit
A comprehensive toolkit for document processing and data analysis.
"""

import os
import json
import logging
from typing import List, Dict, Any, Optional
from datetime import datetime
import docarray
from docarray import Document, DocumentArray

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class DataProcessor:
    """Main data processing class using DocArray for document management."""
    
    def __init__(self, config_path: Optional[str] = None):
        self.config = self._load_config(config_path)
        self.document_store = DocumentArray()
        logger.info("Data Processor initialized")
    
    def _load_config(self, config_path: str) -> Dict[str, Any]:
        """Load configuration from JSON file."""
        default_config = {
            "max_documents": 1000,
            "processing_batch_size": 50,
            "output_format": "json",
            "enable_caching": True
        }
        
        if config_path and os.path.exists(config_path):
            try:
                with open(config_path, 'r') as f:
                    user_config = json.load(f)
                    default_config.update(user_config)
                    logger.info(f"Configuration loaded from {config_path}")
            except Exception as e:
                logger.error(f"Failed to load config: {e}")
        
        return default_config
    
    def add_document(self, content: str, metadata: Dict[str, Any] = None) -> str:
        """Add a document to the processing queue."""
        try:
            doc = Document(
                text=content,
                tags=metadata or {},
                id=f"doc_{datetime.now().timestamp()}"
            )
            self.document_store.append(doc)
            logger.info(f"Document added: {doc.id}")
            return doc.id
        except Exception as e:
            logger.error(f"Failed to add document: {e}")
            raise
    
    def process_documents(self) -> List[Dict[str, Any]]:
        """Process all documents in the store."""
        results = []
        
        for doc in self.document_store:
            try:
                # Simulate document processing
                processed_doc = {
                    "id": doc.id,
                    "content_length": len(doc.text) if doc.text else 0,
                    "word_count": len(doc.text.split()) if doc.text else 0,
                    "processed_at": datetime.now().isoformat(),
                    "metadata": doc.tags,
                    "summary": self._generate_summary(doc.text)
                }
                results.append(processed_doc)
                logger.info(f"Processed document: {doc.id}")
            except Exception as e:
                logger.error(f"Failed to process document {doc.id}: {e}")
        
        return results
    
    def _generate_summary(self, text: str) -> str:
        """Generate a simple summary of the text."""
        if not text:
            return "Empty document"
        
        words = text.split()
        if len(words) <= 20:
            return text
        
        # Simple summary: first and last 10 words
        summary = " ".join(words[:10]) + "..." + " ".join(words[-10:])
        return summary
    
    def search_documents(self, query: str) -> List[Dict[str, Any]]:
        """Search documents by content."""
        results = []
        
        for doc in self.document_store:
            if doc.text and query.lower() in doc.text.lower():
                results.append({
                    "id": doc.id,
                    "content": doc.text,
                    "metadata": doc.tags,
                    "relevance_score": doc.text.lower().count(query.lower())
                })
        
        # Sort by relevance score
        results.sort(key=lambda x: x["relevance_score"], reverse=True)
        logger.info(f"Found {len(results)} documents matching query: {query}")
        return results
    
    def export_results(self, results: List[Dict[str, Any]], filename: str) -> str:
        """Export processing results to file."""
        try:
            output_path = os.path.join(os.getcwd(), filename)
            
            if self.config["output_format"] == "json":
                with open(output_path, 'w') as f:
                    json.dump(results, f, indent=2)
            else:
                # Default to JSON
                with open(output_path, 'w') as f:
                    json.dump(results, f, indent=2)
            
            logger.info(f"Results exported to {output_path}")
            return output_path
        except Exception as e:
            logger.error(f"Failed to export results: {e}")
            raise
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get processing statistics."""
        total_docs = len(self.document_store)
        total_chars = sum(len(doc.text) if doc.text else 0 for doc in self.document_store)
        
        return {
            "total_documents": total_docs,
            "total_characters": total_chars,
            "average_document_length": total_chars / total_docs if total_docs > 0 else 0,
            "config": self.config
        }

def main():
    """Main function for CLI usage."""
    print("Data Processing Toolkit v1.0.0")
    print("=" * 40)
    
    # Initialize processor
    processor = DataProcessor()
    
    # Add sample documents
    sample_docs = [
        {
            "content": "This is a sample document about data processing and analysis. It contains important information about machine learning algorithms and their applications in real-world scenarios.",
            "metadata": {"category": "ml", "author": "admin", "priority": "high"}
        },
        {
            "content": "User authentication and authorization are crucial components of modern web applications. This document explores various security measures and best practices.",
            "metadata": {"category": "security", "author": "security_team", "priority": "critical"}
        },
        {
            "content": "Database optimization techniques can significantly improve application performance. This guide covers indexing strategies and query optimization methods.",
            "metadata": {"category": "database", "author": "dba", "priority": "medium"}
        }
    ]
    
    # Process sample documents
    doc_ids = []
    for doc_data in sample_docs:
        doc_id = processor.add_document(doc_data["content"], doc_data["metadata"])
        doc_ids.append(doc_id)
    
    # Process all documents
    print("\nProcessing documents...")
    results = processor.process_documents()
    
    # Display results
    print(f"\nProcessed {len(results)} documents:")
    for result in results:
        print(f"- {result['id']}: {result['word_count']} words")
    
    # Search functionality
    print("\nSearching for 'security'...")
    search_results = processor.search_documents("security")
    print(f"Found {len(search_results)} matching documents")
    
    # Export results
    output_file = processor.export_results(results, "processing_results.json")
    print(f"\nResults exported to: {output_file}")
    
    # Display statistics
    stats = processor.get_statistics()
    print(f"\nStatistics:")
    print(f"- Total documents: {stats['total_documents']}")
    print(f"- Total characters: {stats['total_characters']}")
    print(f"- Average length: {stats['average_document_length']:.2f}")

if __name__ == "__main__":
    main()