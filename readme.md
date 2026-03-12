# ICEDIS AI Parser (Proof of Concept)

### Overview
This project automates the extraction of subscription data from legacy ICEDIS `.txt` files using **Local Agentic AI**. It replaces manual data entry by converting unstructured text into a structured MySQL database.

### Tech Stack
* **LLM:** Llama 3.2 (via Ollama)
* **Backend:** Python 3.12
* **Database:** MySQL
* **OS:** macOS (Optimized for Apple Silicon M2)

### How it Works
1. **Input:** Raw `.txt` files in ICEDIS fixed-width format.
2. **AI Processing:** Uses a local Llama model to identify Agency, Journal, and Technical (IP) metadata.
3. **Database Sync:** Python pipeline validates and inserts data into a relational MySQL schema.