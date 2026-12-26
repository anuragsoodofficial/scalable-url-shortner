from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse

from app.schemas import URLCreate, URLResponse
from app.shortener import CodeGenerationError, InvalidUrlError, URLShortener

app = FastAPI(title="Scalable URl Shortener")

shortener = URLShortener()

@app.post("/urls", response_model=URLResponse, status_code=201)
def create_url(payload: URLCreate):
    try:
        link = shortener.shorten(payload.url)
        return URLResponse(code=link.code, original_url=link.original_url)
    except InvalidUrlError as error:
        raise HTTPException(status_code=400, detail=str(error))
    except CodeGenerationError as error:
        raise HTTPException(status_code=503, detail=str(error))

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.get("/{code}")
def redirect_url(code: str):
    original_url = shortener.resolve(code)

    if original_url is None:
        raise HTTPException(status_code=404, detail="Short URL not found")

    return RedirectResponse(url=original_url, status_code=302)

@app.get("/")
def home():
    return {"message": "URL Shortener API"}