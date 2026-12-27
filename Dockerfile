FROM python:3.11

# Install Node.js and npm.
RUN apt-get update \
  && apt-get install -y --no-install-recommends nodejs npm \
  && rm -rf /var/lib/apt/lists/*

# Use the official uv binaries.
COPY --from=ghcr.io/astral-sh/uv:0.9.26 /uv /uvx /bin/

WORKDIR /app

# Cache dependencies independently of source changes.
COPY package.json package-lock.json ./
COPY frontend/package.json frontend/package-lock.json ./frontend/
COPY backend/pyproject.toml backend/uv.lock ./backend/

# Install Node.js and Python dependencies.
RUN npm ci \
  && npm ci --prefix frontend \
  && cd backend && uv sync --frozen

# Copy the application source.
COPY . .

EXPOSE 3000 5001

# Start the frontend and backend development servers.
CMD ["npm", "run", "dev"]