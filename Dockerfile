FROM docker.io/library/python:3.11-slim
WORKDIR /app
COPY batch_calculator.py .
COPY calculator.py .
COPY math_exam.py .
CMD ["python", "normal.csv"]
