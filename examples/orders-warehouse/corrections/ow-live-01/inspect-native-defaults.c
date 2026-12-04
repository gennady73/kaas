#include <stdio.h>
#include "rdkafka.h"
int main(void) {
  const char *keys[] = {"message.max.bytes", "fetch.max.bytes", "fetch.message.max.bytes"};
  rd_kafka_conf_t *conf = rd_kafka_conf_new();
  if (!conf) return 2;
  for (int i=0; i<3; i++) {
    char value[80]; size_t size=sizeof(value);
    if (rd_kafka_conf_get(conf,keys[i],value,&size)!=RD_KAFKA_CONF_OK) return 3;
    printf("%s=%s\n", keys[i],value);
  }
  rd_kafka_conf_destroy(conf);
  return 0;
}
