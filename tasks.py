import subprocess
from pathlib import Path
from models import JobLog
from datetime import datetime
from database import SessionLocal



def run_script(script_name: str, job_id: str):
    script_path = Path(__file__).parent.resolve() / "scripts" / script_name
    session = SessionLocal()
    job_log = JobLog(job_id=job_id, status="running", start_time=datetime.utcnow())
    session.add(job_log)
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
        job_log.status = "finished"
        job_log.result = result.stdout
        
    except subprocess.CalledProcessError as e:
        print(f"[FAIL] {script_path}")
        print(e.stderr)
        job_log.status = "failed"
        job_log.result = e.stderr
        
    finally:
        job_log.end_time = datetime.utcnow()
        session.add(job_log)
        session.commit()
        session.close()

    


