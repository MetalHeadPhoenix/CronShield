import subprocess
from pathlib import Path
from models import JobLog
from datetime import datetime
from database import SessionLocal



def run_script(script_name: str, job_id: str):
    script_path = Path(__file__).parent.resolve() / "scripts" / script_name
    session = SessionLocal()
    job_run = JobLog(job_id=job_id, status="running", start_time=datetime.utcnow())
    session.add(job_run)
    session.commit()
    
    try:
        result = subprocess.run(
            ["bash", script_path],
            capture_output=True,
            text=True,
            check=True
        )
        print(f"[OK] {script_path}")
        print(result.stdout)
        job_run.status = "finished"
        
    except subprocess.CalledProcessError as e:
        print(f"[FAIL] {script_path}")
        print(e.stderr)
        job_run.status = "failed"
        
    finally:
        job_run.end_time = datetime.utcnow()
        session.add(job_run)
        session.commit()
        session.close()

    


