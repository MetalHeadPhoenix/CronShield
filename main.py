from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from scheduler import  get_jobs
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



