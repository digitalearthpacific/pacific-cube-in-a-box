FROM ghcr.io/osgeo/gdal:ubuntu-small-3.13.3 AS builder

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && \
    apt-get upgrade -y && \
    apt-get install -y --no-install-recommends \
        build-essential \
        libpq-dev \
        python3-dev \
        python3-pip \
        python3-venv && \
    rm -rf /var/lib/apt/lists/*

RUN python3 -m venv /opt/venv && \
    /opt/venv/bin/pip install --no-cache-dir --upgrade pip && \
    /opt/venv/bin/pip install --no-cache-dir \
        "datacube[postgres]==1.9.23" \
        "odc-stac==0.5.3" \
        "odc-geo==0.5.3" \
        "odc-apps-dc-tools==1.9.9" \
        "eodatasets3==1.9.9"

FROM ghcr.io/osgeo/gdal:ubuntu-small-3.13.3

ENV DEBIAN_FRONTEND=noninteractive \
    PATH="/opt/venv/bin:$PATH" \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

RUN apt-get update && \
    apt-get upgrade -y && \
    apt-get install -y --no-install-recommends \
        ca-certificates \
        curl \
        libpq5 \
        postgresql-client && \
    rm -rf /var/lib/apt/lists/*

COPY --from=builder --chown=ubuntu:ubuntu /opt/venv /opt/venv

USER ubuntu

RUN datacube --version && stac-to-dc --help > /dev/null && dc-sync-products --help > /dev/null
