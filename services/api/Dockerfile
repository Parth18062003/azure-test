FROM python:3.12-slim
WORKDIR /app
COPY pyproject.toml .
RUN pip install --no-cache-dir .
COPY libs/common/src /app/libs/common/src
COPY services/api/src /app/services/api/src
ENV PYTHONPATH=/app/libs/common/src:/app/services/api/src
CMD ["uvicorn","migration_api.main:app","--host","0.0.0.0","--port","8000"]
