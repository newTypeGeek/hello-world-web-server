import fastapi

from schemas.probes import Health

router = fastapi.APIRouter(include_in_schema=False)


@router.get("/health")
def health_check() -> Health:
    return Health(status="ok")
