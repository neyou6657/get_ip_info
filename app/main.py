from fastapi import FastAPI, Request

app = FastAPI(title="IP API")


def _extract_client_ip(request: Request) -> str | None:
    x_forwarded_for = request.headers.get("x-forwarded-for")
    if x_forwarded_for:
        first = x_forwarded_for.split(",")[0].strip()
        if first:
            return first

    x_real_ip = request.headers.get("x-real-ip")
    if x_real_ip:
        return x_real_ip.strip()

    if request.client:
        return request.client.host

    return None


@app.get("/")
async def root() -> dict:
    return {"ok": True}


@app.get("/ip")
async def ip(request: Request) -> dict:
    return {"ip": _extract_client_ip(request)}

