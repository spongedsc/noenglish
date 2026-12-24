# SPDX-License-Identifier: MIT
# Copyright(c) 2024-2026 spongedsc contributors

FROM python:3.12

WORKDIR /app

RUN pip install --upgrade pip
RUN pip install uv
RUN apt-get update && apt-get install wamerican  # necessary for words

COPY . .

CMD [ "uv", "run", "noenglish" ]
