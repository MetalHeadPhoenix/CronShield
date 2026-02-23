from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy import desc
from database import Base
from datetime import datetime

class JobLog(Base):
    __tablename__ = "job_logs"
    id = Column(Integer, primary_key=True, index=True)
    job_id = Column(Integer, nullable=False)
    status = Column(String, default="pending")
    start_time = Column(DateTime, default=datetime.utcnow)
    end_time = Column(DateTime)

    @classmethod
    def get_last_20(cls, db):
        return (
            db.query(cls)
            .order_by(desc(cls.id))
            .limit(20)
            .all()
        )