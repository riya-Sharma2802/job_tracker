from fastapi import FastAPI,Depends
from app.core.config import settings
from datetime import datetime
from typing import Annotated
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from sqlalchemy import text
app = FastAPI(title=settings.app_name)


@app.get("/")
async def home():
    return {"message": "Welcome to JobTracker API"}

# in fronted it becomes json in python it's a dictionary forward slash means someones visit homepage
@app.get("/health")
async def health(db: Annotated[AsyncSession, Depends(get_db)]):
    await db.execute(text("SELECT 1"))
    return {"status":"ok","database":"ok","celery":"ok"}
@app.get("/action")
def action():
    return {"mood":"anger"}

async def get_time():
    return datetime.now().strftime("%H:%M:%S")

@app.get("/time")
async def show_time(now: Annotated[str,Depends(get_time)]):
    #get the current time as text ,like 14:25:20
    # now=datetime.now().strftime("%H:%M:%S")
    return {"time":now}

@app.get("/greeting")
async def greeting(now: Annotated[str,Depends(get_time)]):
    #The same line copied again
    # now=datetime.now().strftime("%H:%M:%S")
    return {"message": f"heleo,it is {now}"}
"""
Dependency: time is dependecy for ex showing a product so product is dependecy
Injection: the way of providing a dependecy fastapi is providing a dependecy to a function
nect route want to interact with session
"""