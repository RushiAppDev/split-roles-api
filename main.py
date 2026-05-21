from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
import uvicorn
import os

app = FastAPI()

@app.get("/")
def health_check():
    return {"status": "ok"}

@app.post("/split-roles")
async def split_roles(req: Request):
    try:
        body = await req.json()
        values = []

        for record in body.get("values", []):
            record_id = record["recordId"]
            raw = record.get("data", {}).get("accessRolesRaw", "")

            # Split on comma and strip whitespace
            roles = [r.strip() for r in raw.split(",") if r.strip()]

            values.append({
                "recordId": record_id,
                "data": {
                    "accessRoles": roles
                },
                "errors": [],
                "warnings": []
            })

        return JSONResponse(content={"values": values}, status_code=200)

    except Exception as e:
        return JSONResponse(
            content={"error": str(e)},
            status_code=500
        )

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run("main:app", host="0.0.0.0", port=port)