FROM python:3.12-slim

WORKDIR /app
COPY application.py index.html ./

EXPOSE 8000
USER 10001:10001
CMD ["python", "-u", "application.py"]
