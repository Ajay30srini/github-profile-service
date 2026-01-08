from fastapi import FastAPI
from app.routes.profiles import router as profiles_router

app = FastAPI(title="GitHub Profile Service")


@app.get("/")
def health_check():
    return {"status": "ok"}


# 🔥 THIS LINE CONNECTS /profiles TO FASTAPI
app.include_router(profiles_router)
