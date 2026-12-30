FROM node:24-slim
RUN npm install -g @qiita/qiita-cli@1.14.0 \
  && mkdir -p /home/node/.config/qiita-cli && chown -R node:node /home/node/.config
COPY guard.js qiita.config.json /app/
WORKDIR /app
USER node
ENV NODE_OPTIONS="--require /app/guard.js" QIITA_CLI_ITEMS_ROOT=/work
CMD ["qiita", "preview"]
