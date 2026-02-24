from pydantic import BaseModel, Field, field_validator
import re

# --- Задание 1.4 (Базовая модель пользователя) ---
class User(BaseModel):
    name: str
    id: int

# --- Задание 1.5 (Модель для проверки возраста) ---
class UserAge(BaseModel):
    name: str
    age: int

# --- Задание 2.1 (Модель для отзыва) ---
class Feedback(BaseModel):
    name: str
    message: str

# --- Задание 2.2* (Модель для отзыва с валидацией) ---
class FeedbackValidated(BaseModel):
    # Валидация длины строки через Field
    name: str = Field(..., min_length=2, max_length=50, description="Имя от 2 до 50 символов")
    message: str = Field(..., min_length=10, max_length=500, description="Сообщение от 10 до 500 символов")

    # Кастомный валидатор для поля 'message'
    @field_validator('message')
    def check_bad_words(cls, value):
        # Список запрещенных слов (в нижнем регистре)
        bad_words = ['кринж', 'рофл', 'вайб']
        value_lower = value.lower() # Приводим сообщение к нижнему регистру для проверки
        for word in bad_words:
            # Используем регулярное выражение для поиска слова как целого слова (не части другого слова)
            # \b обозначает границу слова
            if re.search(rf'\b{word}\b', value_lower):
                raise ValueError('Использование недопустимых слов')
        return value