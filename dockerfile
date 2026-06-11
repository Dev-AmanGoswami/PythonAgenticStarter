FROM python

WORKDIR /developer/python-project/flask-app

COPY . .

EXPOSE 3000

RUN pip install --no-cache-dir flask

CMD ["python3", "app.py"]