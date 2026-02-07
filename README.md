# Regulatory Document Intelligence using RAG

An LLM-powered system for structured extraction of regulatory reporting fields from normative documents using retrieval-augmented generation (RAG) and systematic validation.

## Overview

This project implements a production-grade pipeline for extracting compliance-critical information from regulatory templates—specifically COREP documents used in banking compliance. The system combines semantic retrieval with grounded LLM inference to produce JSON-structured outputs with verifiable source attribution. Each generated field is traceable to specific regulatory paragraphs, enabling compliance officers and internal auditors to validate AI-assisted determinations against source regulation.

The architecture prioritizes reliability over speed: retrieval eliminates hallucination risk by constraining generation to document context, a validation layer confirms reporting field completeness, and confidence scoring reflects retrieval quality. This design is suitable for domains where auditability and legal defensibility are non-negotiable requirements.

## Key Capabilities

- **Semantic Retrieval**: FAISS-based vector database indexes regulatory documents. Queries retrieve top-K contextually relevant passages with configurable similarity thresholds.

- **Grounded Generation**: The LLM receives retrieved context alongside user queries. System prompts enforce JSON-only output and restrict responses to information present in documents.

- **Structured Output**: All responses conform to predefined JSON schemas. Responses that fail parsing are rejected and flagged, preventing silent malformations.

- **Field-Level Validation**: A validation layer cross-checks generated outputs against required and optional field lists. Missing critical fields trigger completion warnings.

- **Source Attribution**: The system returns both AI outputs and the document fragments used to generate them, enabling full auditability of reasoning.

- **Modular Architecture**: Document loading, chunking, embedding, retrieval, generation, and validation are decoupled. Each stage can be independently tested, modified, or replaced.

- **Browser Interface**: Streamlit provides interactive querying without requiring command-line expertise. Results persist in session state for comparative analysis.

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│ User Query (via Streamlit UI)                               │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│ Retriever (FAISS Vector Database)                           │
│ ├─ Semantic search using Gemini Embeddings                 │
│ └─ Returns K closest document chunks with scores           │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│ RAG Chain                                                    │
│ ├─ System Prompt: JSON-only, context-constrained           │
│ ├─ User Message: Context + Question                         │
│ └─ Gemini LLM: Generates structured JSON response          │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│ JSON Parser                                                  │
│ ├─ Strips markdown code fences                              │
│ ├─ Parses JSON into Python dict                             │
│ └─ Raises error if malformed                                │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│ Validator                                                    │
│ ├─ Checks for required fields                               │
│ ├─ Flags missing or incomplete fields                       │
│ └─ Returns completion status                                │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│ Streamlit UI                                                 │
│ ├─ Display structured JSON output                           │
│ ├─ Show validation results                                  │
│ ├─ List source documents used                               │
│ └─ Allow iterative refinement                               │
└─────────────────────────────────────────────────────────────┘
```

## Repository Structure

```
.
├── app.py                     # Streamlit application entry point
├── requirements.txt           # Python dependencies
├── .env                       # Environment variables (API keys)
├── data/                      # Input regulatory documents (PDF)
├── faiss_index/               # Persisted FAISS vector database
├── src/
│   ├── loader.py              # PDF document loading (PyPDFLoader)
│   ├── chunker.py             # Text segmentation (RecursiveCharacterTextSplitter)
│   ├── vector_store.py        # FAISS indexing and persistence
│   ├── retriever.py           # Similarity search interface
│   ├── llm_model.py           # Gemini LLM initialization
│   ├── prompt.py              # System and user prompt templates
│   ├── rag_chain.py           # RAG pipeline orchestration
│   ├── json_parser.py         # LLM response parsing
│   ├── validator.py           # Output validation logic
│   └── __pycache__/           # Python bytecode cache
├── tests/
│   ├── test_loader.py         # Document loading tests
│   ├── test_vector_store.py   # Vector database tests
│   ├── test_llm_model.py      # LLM interaction tests
│   └── test_rag.py            # Full pipeline integration test
├── build_index.py             # One-time script to generate FAISS index
└── README.md                  # This file
```

## Installation

### Prerequisites

- Python 3.11 or higher
- A Google Cloud project with Gemini API credentials
- pip or conda package manager

### Steps

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd regulatory-reporting-assistant
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Configure credentials:
   ```bash
   cp .env.example .env
   ```
   Edit `.env` and add your Google API key:
   ```
   GOOGLE_API_KEY=your_api_key_here
   ```

5. Build the vector index (one-time operation):
   ```bash
   python build_index.py
   ```
   This loads the PDF from `data/`, chunks it, generates embeddings via Gemini API, and saves the FAISS index to `faiss_index/`.

## Running the Application

Start the Streamlit server:

```bash
streamlit run app.py
```

The interface will launch at `http://localhost:8501`. Enter a regulatory question and click "Run Analysis" to see structured outputs and source documents.


## Example Use Cases

**Compliance Officer**: Uploads a new regulatory document. The system extracts template fields and flags missing required data before submission, reducing audit cycles.

**Internal Auditor**: Queries the system to verify that capital adequacy calculations reference the correct regulatory paragraphs. Source attribution provides a compliance trail.

**Regulatory Affairs Team**: Uses the system to test how proposed policy changes would affect current regulatory reporting. Semantic search finds all affected sections automatically.

**Training and Documentation**: Employees query the system to understand which regulatory rules apply to their department, with direct links to the underlying regulation.

## Why This Project Matters

Regulatory compliance systems face a unique problem: errors in produced documents carry legal and financial consequences. Traditional LLM systems lack the transparency needed for high-stakes environments—models can generate plausible but incorrect outputs (hallucinations) that propagate into regulatory filings.

This system solves this through design:

1. **Constraint-Based Safety**: The model is not asked to predict; it is asked to find and explain. Retrieval constrains the output space to document content.

2. **Auditability**: Every output can be traced to a specific regulation. This satisfies both technical and compliance requirements.

3. **Modular Validation**: Rather than trusting a single end-to-end model, multiple stages check for common failure modes. A missing field validator catches incomplete outputs before they reach users.

4. **Reproducibility**: The FAISS index persists. Running the same query twice produces identical results, unlike API-dependent systems.

The approach is directly applicable to any domain where reasoning must be defensible in front of regulators or courts: medical coding, loan underwriting, contract analysis, and financial risk assessment.

## Future Improvements

- **Multi-Document Retrieval**: Extend the index to support multiple regulatory frameworks (MiFID II, GDPR, etc.) with tagged source filtering.

- **Confidence Thresholds**: Implement per-field confidence scoring based on retrieval similarity and LLM uncertainty estimation.

- **Streaming Output**: For large documents, stream results incrementally rather than blocking for full completion.

- **A/B Testing Framework**: Compare multiple chunking strategies and retrieval parameters to optimize for domain-specific accuracy metrics.

- **Cached Retrieval** Layer: Store frequently-requested passages in a fast cache to reduce API calls and latency.

- **User Feedback Loop**: Allow users to mark responses as correct or incorrect, building a dataset for fine-tuning or reranking.

- **Quantized Embeddings**: Reduce index size and inference latency using approximate nearest neighbor techniques.

---

**Author**: Sivaramakrishna Reddy  
**Last Updated**: February 2026  
#   R A G - R e g u l a t o r y - R e p o r t i n g - A s s i s t a n t  
 