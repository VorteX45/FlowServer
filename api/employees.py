from fastapi import APIRouter
from sqlalchemy import select
from database import session

from schemas import EmployeeFull
from models import Employee


employees_router = APIRouter()


@employees_router.get(path="/employees", tags=["Сотрудники"], summary="Получить всех сотрудников")
def GetAllEmployees() -> list[EmployeeFull]:
    db = session()
    try:
        return db.query(Employee)
    finally:
        db.close()