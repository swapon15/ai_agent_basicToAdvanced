import httpx

def handler(request: httpx.Request) -> httpx.Response:
    print(request.url)
    print(request.url.path)
    return httpx.Response(200, json= {"ok": True})

transport = httpx.MockTransport(handler)

client = httpx.Client(
    transport=transport, 
    base_url="http://mock-ci"
)

resp = client.get(f"/build_id/")
print(resp.status_code, resp.json())