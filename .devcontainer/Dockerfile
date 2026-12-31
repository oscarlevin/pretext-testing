FROM pretextbook/pretext-full:latest

# The base image can build every PreTeXt format, but ships Node 22 and no
# compilers. This adds what developing core, the CLI and pretext-tools needs.
# Node 24 matches pretext-tools CI. gh comes from GitHub's own repository, because
# Debian's version is too old for some of the fields that scripts ask it for.
ADD --chmod=644 https://cli.github.com/packages/githubcli-archive-keyring.gpg /etc/apt/keyrings/githubcli-archive-keyring.gpg
RUN sed -i 's/node_22\.x/node_24.x/' /etc/apt/sources.list.d/nodesource.list \
 && echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/githubcli-archive-keyring.gpg] https://cli.github.com/packages stable main" \
      > /etc/apt/sources.list.d/github-cli.list \
 && apt-get update \
 && apt-get install -y --no-install-recommends \
      nodejs \
      build-essential python3-dev pkg-config \
      xsltproc trang pandoc \
      gh jq ripgrep procps \
      xvfb libgtk-3-0t64 libsecret-1-0 libxss1 \
 && rm -rf /var/lib/apt/lists/* \
 && node -v | grep -q '^v24\.'

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /usr/local/bin/
