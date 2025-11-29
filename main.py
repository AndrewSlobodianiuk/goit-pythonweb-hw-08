from fastapi import FastAPI
from src.api.routes import router

app = FastAPI(
    title="GoIT Python Web HW-08",
    version="0.1.0",
    description="FastAPI server for GoIT Python Web homework assignment 08"
)

app.include_router(router, prefix="/api", tags=["main"])


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=3000)
