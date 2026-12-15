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
    && python -m pip install --no-cache-dir --upgrade --force-reinstall "setuptools>=78.1.1" \
    && python -c "import pathlib, setuptools, site, shutil; v=setuptools.__version__; [shutil.rmtree(p) for root in site.getsitepackages() for p in pathlib.Path(root).glob('setuptools-*.dist-info') if p.name != f'setuptools-{v}.dist-info']" \
    && python -c "import setuptools; assert tuple(map(int, setuptools.__version__.split('.')[:2])) >= (78, 1)" \
    && python -m pip check \
    && useradd --system --uid 10001 --create-home app
COPY --chown=app:app secure_app.py wsgi.py ./

USER 10001:10001
EXPOSE 5000
CMD ["gunicorn", "--workers", "2", "--bind", "0.0.0.0:5000", "wsgi:app"]
