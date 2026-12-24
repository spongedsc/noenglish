FROM python:3.12

WORKDIR /app

RUN pip install --upgrade pip
RUN pip install uv
RUN apt-get update && apt-get install wamerican  # necessary for words

COPY . .

CMD [ "uv", "run", "noenglish" ]
