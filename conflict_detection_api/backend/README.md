# AI-Powered Architectural Decision Support Backend

FastAPI backend implementing a modular AI pipeline for architectural conflict detection and explainable recommendations.

## Structure

```
backend/
├── app/
│   ├── main.py
│   ├── core/config.py
│   ├── models/schemas.py
│   ├── routes/
│   │   ├── chat.py
│   │   ├── insights.py
│   │   ├── notifications.py
│   │   └── dashboard.py
│   └── services/
│       ├── nlp_service.py
│       ├── embedding_service.py
│       ├── similarity_service.py
│       ├── conflict_service.py
│       ├── scoring_service.py
│       ├── retrieval_service.py
│       ├── reasoning_service.py
│       └── explainability_service.py
├── data/
│   ├── data.json
│   └── dashboard_data.json
└── requirements.txt
```

## Install

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m spacy download en_core_web_sm
```

## Run

```bash
uvicorn app.main:app --reload
```

## Endpoints

- `POST /chat` -> runs strict pipeline:
  1. NLP
  2. Embeddings
  3. Similarity
  4. NLI (roberta-large-mnli)
  5. Scoring
  6. Retrieval (top 3)
  7. Reasoning
  8. Explainability
- `GET /insights` -> returns stored chatbot insights
- `GET /notifications?role=Project%20Owner` -> role-filtered conflict notifications
- `GET /dashboard` -> returns project, sustainability, progress, and calculated risk

## Example Chat Request

```json
{
  "role": "Architect",
  "message": "We want low cost and high sustainability"
}
```
