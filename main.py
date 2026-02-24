from fastapi import FastAPI

# Здесь имя переменной - "app"
app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Авторелоад действительно работает"}

# Для запуска: uvicorn main:app --reload