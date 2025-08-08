FROM python:3.12.3-slim
WORKDIR /python-docker

COPY . .
RUN rm -Rf venv
RUN apt-get update && apt-get install -y wkhtmltopdf build-essential libpq-dev

RUN python3 -m venv /venv
ENV PATH="/venv/bin:$PATH"
COPY requirements.txt requirements.txt
RUN pip3 install -r requirements.txt


EXPOSE 8080 80 443 22
ENV VIRTUAL_ENV=/opt/venv
ENV PATH="/venv/bin:$PATH"
CMD [ "python", "app.py"]