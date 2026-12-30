from fastapi import FastAPI

app = FastAPI(
    title="IntentFlow AI",
    description="An Intelligent Personal Planning and Autonomous Task Execution System",
    version="0.1.0",
)


@app.get("/", tags=["status"])
def read_root() -> dict[str, str]:
    return {"message": "Welcome to IntentFlow AI"}


@app.get("/health", tags=["status"])
def health_check() -> dict[str, str]:
    return {"status": "ok"}
