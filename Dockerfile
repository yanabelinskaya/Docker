FROM ubuntu:latest

# Обновление пакетов и установка необходимых компонентов
RUN apt-get update && apt-get install -y \
    x11-apps \
    xauth \
    && rm -rf /var/lib/apt/lists/*

# Переменная окружения для подключения к X11 серверу хоста
ENV DISPLAY=host.docker.internal:0

CMD ["xeyes"]
