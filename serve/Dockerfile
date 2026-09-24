# Built from the repo root (Railway service setting: Dockerfile path = serve/Dockerfile) so the server can read published files.
FROM node:22-alpine
WORKDIR /app
COPY . .
USER node
CMD ["node", "serve/server.js"]
