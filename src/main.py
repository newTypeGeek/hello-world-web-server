import fastapi
import uvicorn

import routers.probes
import routers.users

app = fastapi.FastAPI()

app.include_router(routers.probes.router, prefix="/probes", tags=["probes"])
app.include_router(routers.users.routers, prefix="/api/v1", tags=["users"])


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
