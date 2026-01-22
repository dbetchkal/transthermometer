# transthermometer api

- provide basic api to get data from sqlite db
- provide basic json responses? htmx?
- pi code runner for data -> database
- fastapi runs (docker?) to provide local network access

## UV install Stuff
- use UV to handle versions / deps
	- [Managing Dependencies with uv](https://docs.astral.sh/uv/concepts/projects/dependencies/#adding-dependencies)
	- boils down to `uv add dependency-name`
- add `FastAPI`: [Using uv with FastAPI](https://docs.astral.sh/uv/guides/integration/fastapi/#migrating-an-existing-fastapi-project)
```bash
# starting from nothing
uv init --app
uv add fastapi --extra standard
uv run fastapi dev # must import FastAPI and create app instance in main.py
```

## Docker
```Dockerfile
FROM python:3.12-slim

# Install uv.
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

# Copy the application into the container.
COPY . /app

# Install the application dependencies.
WORKDIR /app
RUN uv sync --frozen --no-cache

# Run the application.
CMD ["/app/.venv/bin/fastapi", "run", "app/main.py", "--port", "80", "--host", "0.0.0.0"]
```

```bash
docker build -t fastapi-app .
docker run -p 8000:80 fastapi-app
```