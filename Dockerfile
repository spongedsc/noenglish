FROM python:3.12

WORKDIR /app

RUN pip install --upgrade pip
RUN pip install uv

COPY . .

CMD [ "uv", "run", "noenglish" ]
