FROM alpine/git:latest

# Sur Alpine, "git daemon" est dans un paquet séparé
RUN apk add --no-cache git-daemon

COPY build_repo.sh /usr/local/bin/build_repo.sh
RUN chmod +x /usr/local/bin/build_repo.sh

ENV REPO_BASE=/srv/git

EXPOSE 9418
ENTRYPOINT ["sh", "-c", "build_repo.sh && git daemon --reuseaddr --base-path=$REPO_BASE --export-all --verbose $REPO_BASE"]
