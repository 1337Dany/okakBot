FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Env files
ENV TOKEN=8296995006:AAF-cLc5Sw9RWC2MdoaP8e6l2YK6cmP6VHM
COPY . .

CMD ["python", "Main.py"]
