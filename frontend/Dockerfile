# FROM node:24-alpine

# WORKDIR /app

# # Copy package files
# COPY package.json package-lock.json* ./

# # Install dependencies
# RUN npm install

# # Copy source code
# COPY . .

# # Expose Vite dev server port
# EXPOSE 5173

# # Start development server with host flag to allow external access
# CMD ["npm", "run", "dev", "--", "--host"]

FROM --platform=linux/arm64 node:20-slim

WORKDIR /app

COPY package.json package-lock.json* ./

RUN npm install

COPY . .

EXPOSE 5173
CMD ["npm", "run", "dev", "--", "--host"]
