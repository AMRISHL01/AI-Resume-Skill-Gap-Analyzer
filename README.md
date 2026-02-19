# AI Resume Skill Gap Analyzer

A production-grade AI system that analyzes resumes and job descriptions to identify skill gaps using NLP and embeddings.

> [!WARNING]
> **Python 3.14 Compatibility**: This project has known issues with Python 3.14 due to dependency incompatibilities (specifically `spaCy` and `pydantic`). We recommend using Python 3.10 - 3.12 for full functionality. The system includes fallback mechanisms to run on Python 3.14 with reduced features (NER disabled).

## 🎯 Objective
Design a scalable AI system that:
1. Parses resumes and job descriptions (PDF, DOCX, TXT)
2. Cleans and normalizes extracted text
3. Extracts skills using:
   - Rule-based dictionary
   - NLP NER model
4. Matches resume skills vs JD skills
5. Calculates similarity using embeddings
6. Generates a skill gap report
7. Handles bulk documents (100+)
8. Shows analytics dashboard
9. Provides downloadable reports

## ⚙️ Tech Stack
- **Python**: Core logic
- **Streamlit**: UI
- **spaCy**: NLP and NER
- **Sentence Transformers**: Semantic embeddings
- **Pandas/NumPy**: Data manipulation
- **PyPDF2/python-docx**: Document parsing
- **Plotly**: Visualizations

## 📂 System Architecture

```ascii
project/
│
├── app.py                  # Main Streamlit Application
├── parser/                 # Document Parsers
│     ├── pdf_parser.py
│     ├── docx_parser.py
│     └── txt_parser.py
│
├── preprocessing/          # Text Cleaning
│     └── cleaner.py
│
├── extraction/             # Skill Extraction
│     ├── skill_dictionary.py
│     ├── rule_extractor.py
│     └── ner_model.py
│
├── matching/               # Matching Engine
│     ├── embedding_matcher.py
│     └── similarity_matrix.py
│
├── reports/                # Report Generation
│     └── report_generator.py
│
└── utils/                  # Utilities
```

## 🚀 Installation

1.  **Clone the repository**:
    ```bash
    git clone <repository_url>
    cd ai-resume-skill-gap-analyzer
    ```

2.  **Create a virtual environment (optional but recommended)**:
    ```bash
    python -m venv venv
    # Windows
    venv\Scripts\activate
    # macOS/Linux
    source venv/bin/activate
    ```

3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Download spaCy model**:
    ```bash
    python -m spacy download en_core_web_sm
    ```

## 🏃 Execution

Run the Streamlit app:
```bash
streamlit run app.py
```

## 📊 Features
- **Document Processing**: Upload multiple resumes + JDs. Supports PDF, DOCX, TXT.
- **Skill Extraction**: Hybrid approach using rule-based matching and NER.
- **Matching Engine**: Semantic matching using Sentence-BERT embeddings.
- **Reporting**: Detailed CSV/JSON reports with similarity scores and skill gap analysis.
- **Dashboard**: Visual analytics of skill matches and gaps.

