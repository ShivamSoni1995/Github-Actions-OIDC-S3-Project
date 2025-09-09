FROM python:3.12-alpine AS builder

# Use the latest stable Python and Alpine version to reduce vulnerabilities

RUN apk update && apk add --no-cache build-base curl

RUN pip install --upgrade pip uv
WORKDIR /app
COPY pyproject.toml ./

RUN uv pip compile pyproject.toml > requirements.txt
RUN uv pip install --system -r requirements.txt

COPY . .

RUN python -m venv .venv
RUN . .venv/bin/activate && uv pip install -r requirements.txt

EXPOSE 8002

CMD ["uv", "run", "python", "app.py"]