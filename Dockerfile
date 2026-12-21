FROM python:3.7-slim
WORKDIR /srv
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 5000
CMD ["sh", "-c", "python -m scripts.seed_db && gunicorn -b 0.0.0.0:5000 run:app"]
