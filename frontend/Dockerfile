# Build context: the repository root (docker build -f frontend/Dockerfile .), so that reports/ can be copied in.

# 1. Build the React app
FROM node:22-alpine AS build
WORKDIR /app
COPY frontend/package.json frontend/package-lock.json ./
RUN npm ci --no-audit --no-fund
COPY frontend/ ./
ARG PRISME_BASE=/prisme/
ENV PRISME_BASE=${PRISME_BASE}
RUN npm run build

# 2. Serve it with nginx
FROM nginx:1.27-alpine
RUN rm /etc/nginx/conf.d/default.conf
COPY frontend/nginx.conf /etc/nginx/conf.d/prisme.conf
COPY frontend/security-headers.conf frontend/report-files.conf /etc/nginx/snippets/
COPY --from=build /app/dist /usr/share/nginx/html/prisme
# Reports mounted at run time (docker-compose.yml); the API writes the history next to them.
EXPOSE 80
HEALTHCHECK --interval=30s --timeout=3s CMD wget -q -O /dev/null http://127.0.0.1/prisme/healthz || exit 1
