FROM python:3.12-slim

WORKDIR /app
COPY mcp-server/sitepulse_mcp.py /app/sitepulse_mcp.py

ENV PYTHONUNBUFFERED=1

ENTRYPOINT ["python3", "/app/sitepulse_mcp.py"]
