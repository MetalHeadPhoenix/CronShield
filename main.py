from fastapi import FastAPI, Request, Depends, HTTPException
from fastapi.responses import HTMLResponse, Response
from fastapi.templating import Jinja2Templates
from scheduler import get_jobs
from database import Base, engine, SessionLocal
from models import JobLog


# Create database tables
Base.metadata.create_all(engine)

# Initialize FastAPI app
app = FastAPI(title="CronShield")

# Initialize Jinja2 templates
templates = Jinja2Templates(directory="templates")


# Define routes
@app.get("/", response_class=HTMLResponse)
def index(request: Request):
    session = SessionLocal()
    jobs = get_jobs()
    logs = JobLog.get_last_20(db=session)
    return templates.TemplateResponse(name="index.html", context={"request": request, "jobs": jobs, "logs": logs})


@app.get("/download-log/{log_id}")
def download_log(log_id: int):
    session = SessionLocal()
    log = JobLog.get_log_by_id(db=session, log_id=log_id)

    if not log:
        raise HTTPException(status_code=404, detail="Log not found")

    return Response(
        content=log.result or "",
        media_type="text/plain",
        headers={
            "Content-Disposition": f"attachment; filename=log_{log_id}.txt"
        }
    )
