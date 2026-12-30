from datetime import UTC, datetime
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas import URLCreate, URLResponse
from app.shortener import (
    CodeGenerationError,
    InvalidUrlError,
)
from app.url_service import resolve, shorten

app = FastAPI(title="Scalable URL Shortener")

DBSession = Annotated[Session, Depends(get_db)]


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post(
    "/urls",
    response_model=URLResponse,
    status_code=201
)
def create_url(
    payload: URLCreate,
    db: DBSession
):
    try:
        return shorten(
            db,
            payload.url,
            payload.expires_at
        )

    except InvalidUrlError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        ) from error

    except CodeGenerationError as error:
        raise HTTPException(
            status_code=503,
            detail=str(error)
        ) from error


@app.get("/{code}")
def redirect_url(code: str, db: DBSession):

    link = resolve(db, code)

    if link is None:
        raise HTTPException(
            status_code=404,
            detail="Short URL not found",
        )

    if (
        link.expires_at is not None
        and link.expires_at <= datetime.now(UTC)
    ):
        raise HTTPException(
            status_code=410,
            detail="Short URL has expired",
        )

    return RedirectResponse(
        url=link.original_url,
        status_code=302,
        headers={"Cache-Control": "no-store"},
    )