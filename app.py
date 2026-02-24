from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse, FileResponse
from pydantic import ValidationError
import models
from typing import List

# Создание экземпляра приложения
# Обратите внимание: имя переменной "application", а не "app" (для проверки задания 1.1)
application = FastAPI(title="Контрольная работа FastAPI")

# --- База данных в памяти (списки) ---
# Для хранения отзывов (Задания 2.1 и 2.2)
feedback_db: List[dict] = []

# --- Задание 1.1: Корневой маршрут ---
@application.get("/")
async def read_root():
    """Возвращает приветственное сообщение."""
    # Попробуйте изменить это сообщение, не перезапуская сервер (--reload должен быть включен)
    return {"message": "Добро пожаловать в моё приложение FastAPI!"}

# --- Задание 1.2: Возврат HTML страницы ---
@application.get("/html")
async def get_html_page():
    """
    Возвращает HTML-страницу. Заменили корневой маршрут на /html,
    чтобы не конфликтовать с заданием 1.1.
    """
    return FileResponse("index.html", media_type="text/html")

# --- Задание 1.3: POST /calculate ---
@application.post("/calculate")
async def calculate_sum(num1: float, num2: float):
    """
    Принимает два числа через POST-запрос и возвращает их сумму.
    Пример запроса: /calculate?num1=5&num2=10
    """
    result = num1 + num2
    return {"result": result}

# --- Задание 1.4: GET /users ---
@application.get("/users")
async def get_user():
    """
    Возвращает данные пользователя, созданного из модели User.
    """
    # Создаем экземпляр модели User
    me = models.User(name="Шусталова Екатерина", id=1)
    # FastAPI автоматически преобразует Pydantic модель в JSON
    return me

# --- Задание 1.5*: POST /user (проверка на взрослого) ---
@application.post("/user")
async def check_adult(user: models.UserAge):
    """
    Принимает JSON с именем и возрастом.
    Возвращает те же данные + поле is_adult.
    """
    is_adult = user.age >= 18
    # Возвращаем словарь, добавляя новое поле
    return {
        "name": user.name,
        "age": user.age,
        "is_adult": is_adult
    }

# --- Задание 2.1: POST /feedback (простой) ---
@application.post("/feedback")
async def create_feedback(feedback: models.Feedback):
    """
    Принимает отзыв и сохраняет его в список.
    """
    # Сохраняем отзыв в "базу данных" (список)
    feedback_entry = feedback.model_dump() # Преобразуем модель в словарь
    feedback_db.append(feedback_entry)
    print(f"Сохраненные отзывы: {feedback_db}") # Для наглядности в консоли

    return {"message": f"Feedback received. Thank you, {feedback.name}."}

# --- Задание 2.2*: POST /feedback/v2 (с валидацией) ---
@application.post("/feedback/v2")
async def create_feedback_validated(feedback: models.FeedbackValidated):
    """
    Принимает отзыв, валидирует его (длина строк, запрещенные слова)
    и сохраняет.
    """
    # Валидация происходит автоматически, когда мы указываем тип параметра
    # feedback: models.FeedbackValidated. Если данные не пройдут валидацию,
    # FastAPI вернет ошибку 422, и код внутри функции не выполнится.
    feedback_entry = feedback.model_dump()
    feedback_db.append(feedback_entry)
    print(f"Сохраненные отзывы (с валидацией): {feedback_db}")

    return {"message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."}

# Для запуска: uvicorn app:application --reload
# Обратите внимание на "application" (имя переменной в этом файле)!