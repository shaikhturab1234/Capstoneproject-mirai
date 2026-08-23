# 🎓 B.Tech Jargon Translator

AI-powered technical concept translator for non-technical people.

## Problem Statement
Computer Engineering students often use technical terminology that is difficult for parents and non-technical people to understand. This application uses Gemini AI to convert complex B.Tech concepts into simple explanations and everyday analogies.

## Features
- Gemini AI technical-jargon explanation
- Audience and difficulty selection
- Everyday analogy generation
- Real-world examples
- Technical image/diagram explanation
- Session-based explanation history
- KPI dashboard
- Pandas DataFrame history
- `st.form`, `st.session_state`, `st.metric`, and `st.data_editor`
- Downloadable explanations
- Streamlit Cloud deployment ready

## Architecture

```mermaid
flowchart TD
    A[User] --> B[Streamlit UI]
    B --> C[Technical Term]
    C --> D[Prompt Engineering]
    D --> E[Gemini API]
    E --> F[AI Explanation]
    F --> G[Simple Definition]
    F --> H[Everyday Analogy]
    F --> I[Real World Example]
    F --> J[Key Points]
    B --> K[Image Upload]
    K --> E
    F --> L[Session State]
    L --> M[Explanation History]
    M --> N[Data Editor]
```

## Technology Stack
- Python
- Streamlit
- Google Gemini API
- Pandas
- Pillow

## Project Structure
```text
btech-jargon-translator/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
└── .streamlit/
    └── secrets.toml
```

## Local Setup

```bash
python -m venv venv
```

Windows:
```bash
venv\Scripts\activate
```

Install:
```bash
pip install -r requirements.txt
```

Add your Gemini API key to `.streamlit/secrets.toml`.

Run:
```bash
streamlit run app.py
```

## Deployment
Deploy `app.py` from GitHub using Streamlit Community Cloud. Add `GEMINI_API_KEY` in the deployment Secrets settings.

## Security
Do not upload `.streamlit/secrets.toml` to GitHub.

## Author
B.Tech Computer Engineering Student  
MirAI School of Technology Capstone Project
