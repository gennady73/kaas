FROM registry.redhat.io/amq-streams/kafka-42-rhel9@sha256:ce7dc91b664600c6f06e1df3d6b56a4684bb779865d9c28b4df648addd89189d
USER 0
COPY orders-warehouse /opt/kaas/orders-warehouse
COPY source-lock.json /opt/kaas/source-lock.json
RUN chmod 0555 /opt/kaas/orders-warehouse && chmod 0444 /opt/kaas/source-lock.json && printf '%s  %s\n' 'b218061568667aed340608fdc0db10876dd20c39b125f44d731d3f271e569047' /opt/kaas/orders-warehouse | sha256sum -c -
USER 1001:0
ENV HOME=/tmp
WORKDIR /tmp
ENTRYPOINT ["/opt/kaas/orders-warehouse"]
CMD []
