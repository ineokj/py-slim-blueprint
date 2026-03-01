# syntax=docker/dockerfile:1
FROM mcr.microsoft.com/devcontainers/base:ubuntu AS dev

ENV DEBIAN_FRONTEND=noninteractive
ENV ZSH_THEME=starship

RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    fonts-powerline \
    && rm -rf /var/lib/apt/lists/*

RUN curl -fsSL https://starship.rs/install.sh | sh -s -- -y

RUN curl -fsSL https://github.com/atuinsh/atuin/releases/latest/download/atuin-x86_64-unknown-linux-musl.tar.gz | tar xz -C /usr/local/bin/

RUN printf 'eval "$(starship init zsh)"\neval "$(atuin init zsh)"\n' >> ~/.zshrc

FROM dev AS base

CMD ["zsh"]
