FROM registry.redhat.io/amq-streams/kafka-42-rhel9@sha256:ce7dc91b664600c6f06e1df3d6b56a4684bb779865d9c28b4df648addd89189d
USER 0
COPY orders-warehouse /opt/kaas/orders-warehouse
COPY source-lock.json /opt/kaas/source-lock.json
RUN chmod 0555 /opt/kaas/orders-warehouse && chmod 0444 /opt/kaas/source-lock.json && printf '%s  %s\n' '965b3a376a445b5762d1cc24ca4d23faf8127ec6cb9a48132283aee3dd16e0c7' /opt/kaas/orders-warehouse | sha256sum -c -
USER 1001:0
ENV HOME=/tmp
WORKDIR /tmp
ENTRYPOINT ["/opt/kaas/orders-warehouse"]
CMD []
