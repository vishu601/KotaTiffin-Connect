FROM python:3.12-slim

WORKDIR /app

# Pehle requirements copy karo
COPY requirements.txt .

# Phir pip install chalao
RUN pip install --no-cache-dir -r requirements.txt

# Baaki code copy karo
COPY . .

EXPOSE 8000
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]