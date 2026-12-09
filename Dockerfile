from python:3.14-slim

workdir /app

copy requirements/prod.txt requirements.txt

run pip install --no-cache-dir -r requirements.txt

copy app/ app/ 
copy artifacts/ artifacts/

expose 8080

cmd ["python", "-m", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8080"]