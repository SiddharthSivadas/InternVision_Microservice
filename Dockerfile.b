# Dockerfile for Service B
FROM python:3.14
WORKDIR /app
COPY requirements.txt requirements.txt
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "serviceb.py"]
