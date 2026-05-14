FROM python:3.14

WORKDIR /goit-pyweb-hw-02

RUN python -m pip install poetry==2.4.1

COPY pyproject.toml poetry.lock ./

RUN poetry install --no-root

COPY . .

EXPOSE 5000

CMD ["pip", "RUN", "pythom", "main.py"]

