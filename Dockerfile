FROM python:3.12

WORKDIR /app

RUN pip install --default-timeout=300 --retries 10 matplotlib numpy scipy imageio

COPY . .

CMD ["python", "main.py"]




