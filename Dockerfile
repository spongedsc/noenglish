FROM python:3.12

WORKDIR /app

COPY ["requirements.txt", "./"]
RUN pip install --upgrade pip
RUN pip install uv

COPY . .

CMD [ "uv", "run", "noenglish" ]
