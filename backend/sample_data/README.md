# Sample Data Directory

This directory contains sample runbooks, incident reports, and documentation that can be used to populate the vector store.

## Files

- `runbooks/` - Operational runbooks for common incidents
- `incidents/` - Historical incident reports
- `docs/` - Error code documentation and guides

## Usage

To add these documents to the vector store:

```bash
python scripts/initialize_data.py
```

The script will read files from this directory and add them to the FAISS vector index.

