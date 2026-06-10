"""Mille API — upload an invoice, get structured data + VAT treatment."""

from __future__ import annotations

import json
from pathlib import Path

from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.responses import HTMLResponse, JSONResponse

from . import __version__, vat
from .extractor import MockExtractor, get_extractor

app = FastAPI(title="Mille", version=__version__)

_STATIC = Path(__file__).resolve().parent.parent / "static"

_ALLOWED = {
    "application/pdf",
    "image/png",
    "image/jpeg",
    "image/webp",
}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (_STATIC / "index.html").read_text(encoding="utf-8")


@app.get("/api/health")
def health() -> dict:
    extractor = get_extractor()
    return {
        "status": "ok",
        "version": __version__,
        "extractor": "mock" if isinstance(extractor, MockExtractor) else "claude",
    }


@app.post("/api/extract")
async def extract(file: UploadFile = File(...)) -> JSONResponse:
    media_type = file.content_type or "application/octet-stream"
    if media_type not in _ALLOWED:
        raise HTTPException(
            status_code=415,
            detail=f"Unsupported media type {media_type!r}. "
            f"Send a PDF or image.",
        )

    data = await file.read()
    if not data:
        raise HTTPException(status_code=400, detail="Empty file.")

    extractor = get_extractor()
    try:
        invoice = extractor.extract(data=data, media_type=media_type)
    except Exception as exc:  # surface extraction failures cleanly
        raise HTTPException(status_code=422, detail=f"Extraction failed: {exc}")

    assessment = vat.assess(invoice)

    return JSONResponse(
        {
            "invoice": json.loads(invoice.model_dump_json()),
            "vat": {
                "treatment": assessment.treatment,
                "rate": str(assessment.rate),
                "net": str(assessment.net),
                "vat": str(assessment.vat),
                "gross": str(assessment.gross),
                "reverse_charge": assessment.reverse_charge,
                "note": assessment.note,
                "reconciles_with_document": assessment.reconciles,
            },
        }
    )
