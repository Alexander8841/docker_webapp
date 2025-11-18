# --- Stage 1: Builder ---
FROM python:3.12-slim AS builder

WORKDIR /app

COPY requirements.txt .
RUN pip install --upgrade pip && \
    pip install --no-cache-dir --prefix=/install -r requirements.txt


# --- Stage 2: Final image ---
FROM python:3.12-slim

# Создаём пользователя
RUN useradd -m appuser

WORKDIR /app

# Копируем зависимости из builder
COPY --from=builder /install /usr/local
# Копируем приложение
COPY . .

# Меняем владельца проекта на нового пользователя
RUN chown -R appuser:appuser /app
# Переключаемся на appuser
USER appuser

EXPOSE 5000

# Команда запуска приложения
CMD ["python", "app.py"]
