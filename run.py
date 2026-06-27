from fastapi import FastAPI, HTTPException
import uvicorn

from api.employees import employees_router


app = FastAPI()
app.include_router(employees_router, prefix='/api')
uvicorn.run("run:app")