# Data Processing Toolkit

A comprehensive Python toolkit for document processing and data analysis using DocArray for efficient document management.

## Features

- Document processing and analysis
- Text summarization
- Document search functionality
- Batch processing capabilities
- Export results in multiple formats
- Statistical analysis and reporting
- Configurable processing pipeline

## Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup
```bash
# Clone the repository
git clone https://github.com/pjain221/data-processing-toolkit.git
cd data-processing-toolkit

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Unix/macOS:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## Usage

### Basic Usage
```bash
python main.py
```

### Programmatic Usage
```python
from main import DataProcessor

# Initialize processor
processor = DataProcessor("config.json")

# Add documents
doc_id = processor.add_document(
    content="Your document content here",
    metadata={"category": "example", "author": "user"}
)

# Process documents
results = processor.process_documents()

# Search documents
search_results = processor.search_documents("query term")

# Export results
processor.export_results(results, "output.json")
```

## Configuration

Create a `config.json` file to customize processing:

```json
{
  "max_documents": 1000,
  "processing_batch_size": 50,
  "output_format": "json",
  "enable_caching": true
}
```

## API Reference

### DataProcessor Class

#### Methods
- `add_document(content, metadata)` - Add document to processing queue
- `process_documents()` - Process all documents in store
- `search_documents(query)` - Search documents by content
- `export_results(results, filename)` - Export results to file
- `get_statistics()` - Get processing statistics

## Examples

### Document Processing
```python
processor = DataProcessor()

# Add multiple documents
docs = [
    "Document about machine learning algorithms...",
    "Security best practices for web applications...",
    "Database optimization techniques..."
]

for doc in docs:
    processor.add_document(doc, {"category": "technical"})

# Process and get results
results = processor.process_documents()
print(f"Processed {len(results)} documents")
```

### Search and Filter
```python
# Search for specific content
results = processor.search_documents("machine learning")

# Filter by metadata
filtered_docs = [doc for doc in processor.document_store 
                 if doc.tags.get("category") == "technical"]
```

## Dependencies

- **docarray**: Document array processing (vulnerable version for testing)
- **numpy**: Numerical computations
- **pandas**: Data manipulation
- **scikit-learn**: Machine learning utilities
- **matplotlib**: Data visualization

## Development

### Running Tests
```bash
pytest tests/
```

### Code Formatting
```bash
black .
flake8 .
```

## Security Notice

This package includes specific versions for security testing purposes. 
Please review all dependencies before production use.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

MIT License - see LICENSE file for details

## Author

Created by pjain221

## Support

For issues and questions, please use the GitHub issue tracker.