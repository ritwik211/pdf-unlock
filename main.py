import io
import tempfile
from pathlib import Path

import pikepdf
from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.responses import FileResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI(title="PDF Unlock")

app.mount("/static", StaticFiles(directory="static"), name="static")

MAX_FILE_SIZE = 50 * 1024 * 1024  # 50 MB


@app.get("/", response_class=HTMLResponse)
async def index():
    return Path("static/index.html").read_text()


@app.post("/unlock")
async def unlock_pdf(
    file: UploadFile = File(...),
    password: str = Form(...),
):
    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="File must be a PDF.")

    contents = await file.read()
    if len(contents) > MAX_FILE_SIZE:
        raise HTTPException(status_code=413, detail="File too large. Maximum size is 50 MB.")

    try:
        pdf = pikepdf.open(io.BytesIO(contents), password=password)
    except pikepdf.PasswordError:
        raise HTTPException(status_code=401, detail="Incorrect password.")
    except pikepdf.PdfError as e:
        raise HTTPException(status_code=422, detail=f"Could not read PDF: {e}")

    # Write unlocked PDF to a temp file and stream it back
    tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".pdf")
    try:
        pdf.save(tmp.name)
        pdf.close()

        stem = Path(file.filename).stem
        return FileResponse(
            path=tmp.name,
            media_type="application/pdf",
            filename=f"{stem}_unlocked.pdf",
            background=_cleanup(tmp.name),
        )
    except Exception:
        tmp.close()
        Path(tmp.name).unlink(missing_ok=True)
        raise


def _cleanup(path: str):
    """Return a background task that deletes the temp file after the response is sent."""
    from starlette.background import BackgroundTask

    return BackgroundTask(_delete_file, path)


def _delete_file(path: str):
    Path(path).unlink(missing_ok=True)
