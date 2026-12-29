FROM python:3.13-slim
RUN pip install uv==0.14.0
WORKDIR /app
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-dev
COPY . .
CMD ["uv", "run", "--no-sync", "fastapi", "run", "app/main.py", "--port", "8000"]