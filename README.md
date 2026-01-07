---
title: IP API
sdk: docker
app_port: 7860
---

提供一个简单的 IP 查询 API：

- `GET /ip` 返回 JSON：`{"ip":"x.x.x.x"}`

## 本地运行

Docker:

```bash
docker build -t ip-api .
docker run --rm -p 7860:7860 ip-api
curl http://127.0.0.1:7860/ip
```

docker-compose:

```bash
docker compose up --build
curl http://127.0.0.1:7860/ip
```

