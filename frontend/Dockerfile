FROM node:20-alpine

WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci

# Source is bind-mounted by Compose; Vite serves the app and provides HMR.
COPY . .
EXPOSE 5173
