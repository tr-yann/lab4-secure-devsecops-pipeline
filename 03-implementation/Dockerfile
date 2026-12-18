FROM python:3.12-alpine AS builder

WORKDIR /build
COPY requirements.txt .
RUN python -m pip install --no-cache-dir --prefix=/install -r requirements.txt

FROM alpine:3.25

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/usr/local/lib/python3.12/site-packages

RUN apk upgrade --no-cache \
    && apk add --no-cache python3 ca-certificates \
    && adduser -D -u 10001 app

COPY --from=builder /install/lib/python3.12/site-packages/ /usr/local/lib/python3.12/site-packages/
COPY --chown=app:app secure_app.py wsgi.py /app/
WORKDIR /app

USER 10001:10001
EXPOSE 5000
CMD ["python3", "-m", "gunicorn", "--workers", "2", "--bind", "0.0.0.0:5000", "wsgi:app"]
