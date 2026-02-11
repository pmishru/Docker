FROM python:latest

WORKDIR /myapp

COPY sql_demo.py .

# Install pymysql **and** cryptography
RUN pip install --no-cache-dir pymysql cryptography

CMD ["python", "sql_demo.py"]
