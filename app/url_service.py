from datetime import datetime

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models import ShortURL
from app.validators import is_valid_url
from app.shortener import (
    generate_code,
    InvalidUrlError,
    CodeGenerationError,
)


def shorten(
    db: Session,
    url: str,
    expires_at: datetime | None = None,
) -> ShortURL:

    if not is_valid_url(url):
        raise InvalidUrlError("Invalid URL")

    for _ in range(5):

        link = ShortURL(
            code=generate_code(),
            original_url=url,
            expires_at=expires_at
        )

        try:
            db.add(link)
            db.commit()
            db.refresh(link)

            return link

        except IntegrityError as error:
            db.rollback()

            constraint = getattr(
                getattr(error.orig, "diag", None),
                "constraint_name",
                None
            )

            if constraint != "uq_short_urls_code":
                raise

    raise CodeGenerationError(
        "Failed to generate a unique code."
    )


def resolve(
    db: Session,
    code: str
) -> ShortURL | None:

    statement = select(ShortURL).where(
        ShortURL.code == code
    )

    return db.scalar(statement)