FROM nginx:alpine-slim
RUN rm -rf /usr/share/nginx/html/*
COPY index.html style.css main.py utils.py /usr/share/nginx/html/
COPY img /usr/share/nginx/html/img
COPY sound /usr/share/nginx/html/sound

HEALTHCHECK --interval=30s --timeout=3s CMD wget -qO- http://127.0.0.1/ >/dev/null || exit 1

CMD ["nginx", "-g", "daemon off;"]
