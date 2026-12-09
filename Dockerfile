FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY src ./src
ENV PORT=8000
EXPOSE 8000
CMD gunicorn --chdir src -b 0.0.0.0:${PORT} "webapp:create_app()"
