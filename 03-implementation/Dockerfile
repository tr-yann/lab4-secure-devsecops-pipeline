FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1
WORKDIR /app

# Refresh Debian security fixes before installing application dependencies.
RUN apt-get update \
    && apt-get upgrade -y --no-install-recommends \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN python -m pip install --no-cache-dir --upgrade pip \
    && python -m pip install --no-cache-dir -r requirements.txt \
    # Re-assert the patched version AFTER dependency resolution, because a
    # transitive dependency may otherwise downgrade setuptools.
    && python -m pip install --no-cache-dir --upgrade --force-reinstall "setuptools>=78.1.1" \
    && python -c "import setuptools; assert tuple(map(int, setuptools.__version__.split('.')[:2])) >= (78, 1)" \
    && python -m pip check \
    && useradd --system --uid 10001 --create-home app
COPY --chown=app:app secure_app.py wsgi.py ./

USER 10001:10001
EXPOSE 5000
CMD ["gunicorn", "--workers", "2", "--bind", "0.0.0.0:5000", "wsgi:app"]
