FROM ubuntu:latest

# Обновление пакетов и установка необходимых компонентов
RUN apt-get update && apt-get install -y \
    python3 \
    python3-tk \
    xauth \
    fonts-dejavu-core \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY digital_clock.py /app/

ENV DISPLAY=host.docker.internal:0

CMD ["python3", "digital_clock.py"]
