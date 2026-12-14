FROM ghcr.io/opendatacube/ows:1.9.20

COPY --chown=ubuntu:ubuntu ./ows_config /env/config/ows_config

USER ubuntu

RUN printf '[default]\n' > /tmp/datacube.conf
