FROM python:3.7-slim
WORKDIR /app
COPY . .
RUN python -m pip install --no-cache-dir .
CMD ["python", "-m", "inventory.cli", "report"]
