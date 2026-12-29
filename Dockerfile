FROM python:3.11-slim

WORKDIR /app

COPY . .

RUN pip install --no-cache-dir \
    flask \
    flask-cors \
    scikit-learn

EXPOSE 8085

CMD ["python", "app.py"]