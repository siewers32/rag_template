FROM --platform=$BUILDPLATFORM python:3.13-slim-bullseye

# Voorkom de CPU vendor waarschuwing in productie
ENV ORT_LOGGING_LEVEL=3

ENV DEBIAN_FRONTEND=noninteractive
ENV EXIFTOOL_PATH=/usr/bin/exiftool
ENV FFMPEG_PATH=/usr/bin/ffmpeg

# Runtime dependency
RUN apt-get update && apt-get install -y --no-install-recommends \
    ffmpeg \
    exiftool

# Cleanup
RUN rm -rf /var/lib/apt/lists/*

RUN useradd -m appuser

# Stel de werkmap in
WORKDIR /home/appuser/app

USER appuser
# Kopieer de requirements file en installeer de afhankelijkheden
COPY ./requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt


