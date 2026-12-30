# IntentFlow AI

**IntentFlow AI – An Intelligent Personal Planning and Autonomous Task Execution System**

This repository contains the initial FastAPI project structure. Database tables and AI/task execution features are intentionally not part of this starter setup yet.

## Project structure

```text
intentflow_ai/
├── app/
│   ├── api/              # HTTP routes
│   ├── configurations/   # Application settings
│   ├── models/           # Database models (to be added later)
│   ├── schemas/          # Request and response schemas
│   ├── security/         # Authentication and authorization
│   ├── services/         # Application/business logic
│   ├── utils/            # Shared helpers
│   └── main.py           # FastAPI application entry point
├── .env.example          # Safe template for local environment settings
├── .gitignore
└── requirements.txt
```

## Setup

1. Open this `intentflow_ai` folder in PyCharm.
2. Configure a Python 3.10 or newer interpreter and create a virtual environment.
3. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the development server from this folder:

   ```bash
   uvicorn app.main:app --reload
   ```

5. Visit `http://127.0.0.1:8000/` for the welcome response, `/health` for the health check, and `/docs` for interactive API documentation.

## Git and GitHub

Initialize Git in this project folder, make an initial commit, create an empty GitHub repository named `intentflow_ai`, then connect and push it using the repository URL GitHub provides:

```bash
git init
git add .
git commit -m "Create initial FastAPI project structure"
git branch -M main
git remote add origin <your-github-repository-url>
git push -u origin main
```

Do not commit `.env` or real credentials. Copy `.env.example` to `.env` for local settings.

## Project notes

Update this README as the project grows. Record setup changes, new features, and how to run them. Database table designs can be documented and implemented when that part of the assignment begins.
