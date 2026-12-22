FROM python:3.12-slim-trixie

# ffmpeg: encode video dan audio; libcairo2: menggambar frame (dipakai cairocffi)
RUN apt-get update && apt-get install -y --no-install-recommends \
        ffmpeg \
        libcairo2 \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt /tmp/requirements.txt
RUN pip install --no-cache-dir -r /tmp/requirements.txt

# kode di-mount dari repo; jangan tinggalkan __pycache__ di sana
ENV PYTHONDONTWRITEBYTECODE=1

WORKDIR /data
ENTRYPOINT []
