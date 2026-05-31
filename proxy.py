import httpx
from fastapi import FastAPI, Request, Response

app = FastAPI()
BINANCE_BASE = "https://fapi.binance.com"

@app.api_route("/{path:path}", methods=["GET", "POST", "PUT", "DELETE"])
async def proxy(path: str, request: Request):
    url = f"{BINANCE_BASE}/{path}"
    if request.query_params:
        url += "?" + str(request.query_params)

    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.request(
            method=request.method,
            url=url,
            headers={k: v for k, v in request.headers.items() if k.lower() != "host"},
            content=await request.body(),
        )

    return Response(
        content=resp.content,
        status_code=resp.status_code,
        headers=dict(resp.headers),
    )
