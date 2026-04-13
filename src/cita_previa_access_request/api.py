from __future__ import annotations

import tempfile
from pathlib import Path

from fastapi import APIRouter, FastAPI, HTTPException, Response

from cita_previa_access_request.models import RequestData
from cita_previa_access_request.render_annex import render_annex_pdf

router = APIRouter()


@router.get("/health", tags=["health"])
def health() -> dict[str, str]:
    return {"status": "ok"}


@router.post("/render/annex", response_class=Response, tags=["render"])
def render_annex(request: RequestData) -> Response:
    try:
        with tempfile.TemporaryDirectory(prefix="cita-previa-api-") as tmp_dir_str:
            output_path = Path(tmp_dir_str) / "annex.pdf"
            render_annex_pdf(request=request, output_path=output_path)
            pdf_bytes = output_path.read_bytes()
    except RuntimeError as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc

    return Response(
        content=pdf_bytes,
        media_type="application/pdf",
        headers={"Content-Disposition": 'attachment; filename="annex.pdf"'},
    )


def create_app() -> FastAPI:
    app = FastAPI(
        title="Cita Previa Access Request",
        version="0.1.0",
    )
    app.include_router(router)
    return app


app = create_app()
