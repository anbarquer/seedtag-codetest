FROM python:3.11-slim as builder

ENV PYTHONUNBUFFERED=1 \
    APP_HOME=seedtag_codetest \
    PIP_NO_CACHE_DIR=off \
    PIP_DISABLE_PIP_VERSION_CHECK=on \
    PIP_DEFAULT_TIMEOUT=100 \
    POETRY_NO_INTERACTION=1 \
    POETRY_HOME="/opt/poetry" \
    PATH="/opt/poetry/bin:$PATH"

RUN apt-get update && \
    apt-get install -y curl git openssl build-essential && \
    mkdir $APP_HOME && useradd -m -s $(which bash) python && \
    chown -R python $APP_HOME

WORKDIR $APP_HOME
COPY poetry.lock pyproject.toml ./

RUN python3 -m pip install --upgrade pip && \
    python3 -m pip install poetry && \
    poetry export --without-hashes --only main --format=requirements.txt > requirements.txt

FROM python:3.11-slim

ENV PYTHONUNBUFFERED=1 \
    APP_HOME=seedtag_codetest \
    PIP_NO_CACHE_DIR=off \
    PIP_DISABLE_PIP_VERSION_CHECK=on \
    PIP_DEFAULT_TIMEOUT=100

WORKDIR $APP_HOME

COPY --from=builder seedtag_codetest/requirements.txt /seedtag_codetest

RUN apt-get update && \
    apt-get install -y build-essential && \
    useradd -m -s $(which bash) python && \
    chown -R python /seedtag_codetest

USER python

RUN python3 -m pip install --no-cache-dir -r requirements.txt

ADD . /seedtag_codetest

EXPOSE 8888

CMD ["python3", "-m", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8888", "--workers", "1"]
