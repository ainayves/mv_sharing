# ---------- Builder ----------
FROM python:3.12-alpine AS builder

WORKDIR /code

RUN apk add --no-cache build-base libffi-dev openssl-dev

COPY ./requirements.txt /code/requirements.txt
RUN pip install --no-cache-dir --upgrade -r /code/requirements.txt --prefix=/install

# ---------- Runtime ----------
FROM python:3.12-alpine

WORKDIR /code

RUN apk add --no-cache ca-certificates && update-ca-certificates

RUN addgroup -S app && adduser -S app -G app

COPY --from=builder /install /usr/local
COPY ./app /code/app

USER app

EXPOSE 80

CMD ["fastapi", "run", "app/main.py", "--host", "0.0.0.0", "--port", "80"]
