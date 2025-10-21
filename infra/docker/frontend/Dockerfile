# build stage
FROM node:20-alpine AS build
WORKDIR /app
COPY . /app
RUN npm ci && npm run build

# serve with nginx
FROM nginx:1.27-alpine
COPY --from=build /app/dist /usr/share/nginx/html
# Basic hardening
RUN rm /etc/nginx/conf.d/default.conf || true
EXPOSE 3000
CMD ["nginx", "-g", "daemon off;"]
