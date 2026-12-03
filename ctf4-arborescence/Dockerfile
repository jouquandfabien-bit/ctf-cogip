FROM debian:12-slim

RUN apt-get update \
    && apt-get install -y --no-install-recommends openssh-server \
    && rm -rf /var/lib/apt/lists/* \
    && useradd -m -s /bin/bash bob \
    && echo "bob:ctf_password" | chpasswd \
    && mkdir -p /run/sshd

COPY build_tree.sh /usr/local/bin/build_tree.sh
RUN chmod +x /usr/local/bin/build_tree.sh

ENV BASE=/home/bob/Documents

EXPOSE 22
ENTRYPOINT ["bash", "-c", "build_tree.sh && chown -R bob:bob /home/bob && /usr/sbin/sshd -D"]
