# Built from the repo root (see railway.json) so the server can read published files.
FROM node:22-alpine
WORKDIR /app
COPY . .
USER node
CMD ["node", "serve/server.js"]
