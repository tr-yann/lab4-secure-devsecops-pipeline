FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1
WORKDIR /app

# Refresh Debian security fixes and remove the distro setuptools package if
# present; Trivy scans both OS and Python package databases independently.
RUN apt-get update \
    && apt-get upgrade -y --no-install-recommends \
    && for package in python3-setuptools python3-pkg-resources; do \
        if dpkg-query -W -f='${Status}' "$package" 2>/dev/null | grep -q 'install ok installed'; then apt-get purge -y "$package"; fi; \
    done \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN python -m pip install --no-cache-dir --upgrade pip \
    && python -m pip install --no-cache-dir -r requirements.txt \
    # setuptools is a build-time utility and is not required by this runtime app.
    # Remove it entirely so no stale base-image metadata remains detectable.
    && python -m pip uninstall -y setuptools \
    && find /usr -type d \\( -name 'setuptools-*.dist-info' -o -name 'setuptools.egg-info' \\) -prune -exec rm -rf {} + \
    && python -m pip check \
    && useradd --system --uid 10001 --create-home app
COPY --chown=app:app secure_app.py wsgi.py ./

USER 10001:10001
EXPOSE 5000
CMD ["gunicorn", "--workers", "2", "--bind", "0.0.0.0:5000", "wsgi:app"]
