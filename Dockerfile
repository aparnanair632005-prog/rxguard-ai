FROM python:3.12-slim

WORKDIR /app

COPY . .

CMD ["python", "tests/test_expiry_check.py"]