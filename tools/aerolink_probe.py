import dotenv, os, httpx, sys

dotenv.load_dotenv()
key = os.getenv("AEROLINK_API_KEY")
print("AEROLINK_API_KEY present:", bool(key))
if not key:
    print("No AEROLINK_API_KEY found in .env")
    sys.exit(1)

headers = {"Authorization": f"Bearer {key}"}
paths = ["v1/health", "v1/models", "v1/responses"]
base = "https://capi.aerolink.lat/"

for p in paths:
    url = base + p
    try:
        r = httpx.get(url, headers=headers, timeout=15)
        print("->", url, r.status_code)
        body = r.text
        if len(body) > 2000:
            body = body[:2000] + "\n...[truncated]"
        print(body)
    except Exception as e:
        print("->", url, "ERROR", repr(e))
