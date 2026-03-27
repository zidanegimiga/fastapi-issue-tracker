from fastapi import FastAPI
from app.routes.issues import router as issues_router

app = FastAPI()

# routes
app.include_router(issues_router)


@app.get("/health")
async def health():
    return {"status": "ok"}
