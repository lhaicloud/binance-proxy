FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY proxy.py .
# Shell form so ${PORT} is expanded. Render injects PORT; default 8000 elsewhere.
CMD uvicorn proxy:app --host 0.0.0.0 --port ${PORT:-8000}
