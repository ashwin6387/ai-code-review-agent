# 🤖 AI Code Review Agent

An autonomous AI-powered code review system that clones GitHub repositories, parses source code using AST (Abstract Syntax Tree), analyzes code using Large Language Models, and generates structured confidence-rated review comments through an interactive Streamlit dashboard.

---

# 🚀 Project Overview

This project is a production-grade AI code review pipeline designed to simulate an intelligent software reviewer.

The system automatically:

- Clones GitHub repositories
- Scans and parses source code
- Extracts functions, classes, and imports using AST
- Splits large files into manageable chunks
- Sends code chunks to an LLM for analysis
- Generates structured review comments
- Assigns severity levels and confidence scores
- Displays results in a modern Streamlit dashboard

---

# 🎯 Assignment Objective

Build an end-to-end Agentic AI system capable of:

- Autonomous repository ingestion
- AST-based code analysis
- AI-powered review generation
- Confidence-aware recommendations
- Interactive review visualization

---

# ✨ Key Features

## 🔹 GitHub Repository Cloning
Clone and validate public GitHub repositories using GitPython.

## 🔹 AST-Based Code Parsing
Analyze source code structure using Python AST.

Extract:
- Functions
- Classes
- Imports
- Metadata

## 🔹 AI-Powered Code Review
Uses OpenAI GPT-4o-mini to analyze code quality, bugs, security issues, and performance concerns.

## 🔹 Confidence Scoring
Every review comment contains a confidence score (0–100%).

Low confidence reviews are labeled:

```text
Verify This
```

## 🔹 Severity Classification

Issues are categorized into:

- Low
- Medium
- High
- Critical

## 🔹 Interactive Dashboard

Built using Streamlit with:

- Severity filters
- Confidence filters
- Charts
- Metrics
- Downloadable reports

## 🔹 Modular Architecture
Clean scalable production-style architecture.

---

# 🧠 Tech Stack

| Category | Technology |
|---|---|
| Backend | Python |
| AI Model | OpenAI GPT-4o-mini |
| Repository Cloning | GitPython |
| Parsing | Python AST |
| UI | Streamlit |
| Data Validation | Pydantic |
| Charts | Plotly / Streamlit |
| Deployment | Streamlit Cloud |
| Containerization | Docker |

---

# 📂 Project Structure

```text
ai-code-review-agent/
│
├── app/
│   ├── main.py
│   ├── config.py
│   ├── constants.py
│   │
│   ├── ingestion/
│   │   ├── github_cloner.py
│   │   ├── repo_validator.py
│   │   └── file_scanner.py
│   │
│   ├── parser/
│   │   ├── ast_parser.py
│   │   ├── js_parser.py
│   │   ├── code_chunker.py
│   │   └── metadata_extractor.py
│   │
│   ├── llm/
│   │   ├── prompt_builder.py
│   │   ├── review_agent.py
│   │   ├── confidence_engine.py
│   │   └── schema_validator.py
│   │
│   ├── reviewer/
│   │   ├── issue_classifier.py
│   │   ├── severity_engine.py
│   │   └── review_formatter.py
│   │
│   ├── github/
│   │   ├── pr_commenter.py
│   │   └── github_api.py
│   │
│   ├── ui/
│   │   ├── dashboard.py
│   │   ├── filters.py
│   │   └── charts.py
│   │
│   ├── utils/
│   │   ├── logger.py
│   │   ├── helpers.py
│   │   ├── json_utils.py
│   │   └── cache.py
│   │
│   └── models/
│       ├── review_schema.py
│       └── response_models.py
│
├── repos/
├── outputs/
├── tests/
│
├── .env
├── requirements.txt
├── README.md
├── streamlit_app.py
└── Dockerfile
```

---

# ⚙️ Installation

## 1. Clone Repository

```bash
git clone YOUR_REPOSITORY_URL
cd ai-code-review-agent
```

---

## 2. Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux/Mac

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🔐 Environment Variables

Create a `.env` file in root directory.

```env
OPENAI_API_KEY=your_openai_api_key
GITHUB_TOKEN=your_github_token
MODEL_NAME=gpt-4o-mini
```

---

# ▶️ Run Application

## Start Streamlit App

```bash
streamlit run streamlit_app.py
```

Application will run at:

```text
http://localhost:8501
```

---

# 🧪 Test Pipeline

Create:

```text
test_pipeline.py
```

```python
from app.main import run_pipeline

repo = "https://github.com/pypa/sampleproject"

reviews = run_pipeline(repo)

print(reviews)
```

Run:

```bash
python test_pipeline.py
```

---

# 🔄 System Workflow

```text
User Inputs GitHub URL
          ↓
Repository Cloning
          ↓
File Scanning
          ↓
AST Parsing
          ↓
Code Chunking
          ↓
LLM Code Review
          ↓
Confidence Scoring
          ↓
Severity Classification
          ↓
Dashboard Visualization
```

---

# 🧩 AST Parsing

The system uses Python AST to extract:

- Function Definitions
- Class Definitions
- Imports
- Structural Metadata

Example:

```python
import ast

tree = ast.parse(code)

for node in ast.walk(tree):
    if isinstance(node, ast.FunctionDef):
        print(node.name)
```

---

# 🤖 LLM Review Engine

The review engine uses GPT-4o-mini to detect:

- Bugs
- Security vulnerabilities
- Code smells
- Performance issues
- Maintainability problems
- Bad coding practices

The LLM returns structured JSON reviews.

Example:

```json
{
  "line": 42,
  "category": "security",
  "severity": "high",
  "confidence": 91,
  "comment": "Potential SQL injection vulnerability."
}
```

---

# 📊 Confidence Scoring

Each AI-generated review contains a confidence score.

| Confidence | Meaning |
|---|---|
| 90–100 | Very High |
| 70–89 | High |
| 50–69 | Medium |
| Below 50 | Verify This |

This demonstrates responsible AI and epistemic uncertainty handling.

---

# 📈 Dashboard Features

The Streamlit dashboard provides:

- Repository input
- Review metrics
- Severity filters
- Confidence filters
- Interactive charts
- Review tables
- Downloadable reports

---

# 🐳 Docker Support

## Build Docker Image

```bash
docker build -t ai-review-agent .
```

## Run Container

```bash
docker run -p 8501:8501 ai-review-agent
```

---

# 🚀 Deployment

Recommended platforms:

- Streamlit Cloud
- HuggingFace Spaces

---

# 📌 Future Improvements

Future enhancements planned:

- Multi-agent review architecture
- PR inline commenting
- Cyclomatic complexity analysis
- Security scanning engine
- AI-generated fix suggestions
- Duplicate code detection
- Real-time streaming reviews
- Repository risk scoring

---

# ⚠️ Known Limitations

- Currently optimized for Python repositories
- Large repositories may increase API cost
- AI-generated reviews may occasionally require human verification
- Requires OpenAI API quota

---

# 📷 Demo

## Features Demonstrated

- Repository cloning
- AST extraction
- AI code analysis
- Confidence scoring
- Dashboard visualization

---

# 🧪 Example Test Repositories

```text
https://github.com/pypa/sampleproject
https://github.com/pallets/flask
https://github.com/psf/requests
```

---

# 🛡️ Responsible AI

This project includes confidence-aware review generation to reduce hallucinated recommendations and encourage human verification for uncertain suggestions.

---

# 👨‍💻 Author

Ashwin Vishwakarma

Final Year B.Tech CSE Student  
DevOps | AI Engineering | Backend Development

---

# 📄 License

This project is developed for educational and assignment purposes.

---

# ⭐ Final Notes

This project demonstrates:

- Agentic AI pipelines
- AST-based static analysis
- LLM orchestration
- Production-grade modular architecture
- Responsible AI engineering
- Real-world developer tooling

The goal was to build a practical AI-powered engineering assistant capable of reviewing real-world repositories autonomously.
