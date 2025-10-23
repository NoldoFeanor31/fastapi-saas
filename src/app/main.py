# src/app/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import RedirectResponse, Response

from app.core.settings import settings
from app.api.routes.users import router as users_router

app = FastAPI(title=settings.APP_NAME, version="0.1.0", debug=settings.APP_DEBUG)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Health
@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}

# Root -> redirige a docs (opcional)
@app.get("/", include_in_schema=False)
async def root_redirect():
    return RedirectResponse(url="/docs")

# Evitar 404 del favicon (opcional)
@app.get("/favicon.ico", include_in_schema=False)
async def favicon():
    return Response(status_code=204)

# Rutas de negocio
app.include_router(users_router)
