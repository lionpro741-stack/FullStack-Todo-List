from datetime import datetime
from typing import Dict, Optional, List, Any
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from fastapi.middleware.cors import CORSMiddleware
from models import Task, engine, SessionLocal

Task.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
)


class CreateTask(BaseModel):
    description: str


@app.get('/tasks')
async def get_tasks():
    db = SessionLocal()
    get_all = db.query(Task).all()
    db.close()
    return {"tasks": get_all}


@app.get('/tasks/{task_name}')
async def get_task_by_name(task_name: str):
    db = SessionLocal()
    item_query = db.query(Task).filter(Task.description == task_name).first()
    db.close()
    if item_query:  # Исправлено: проверяем item_query, а не item_query in Task
        return {"Name": item_query}
    else:
        raise HTTPException(status_code=404, detail="Not found")


@app.post('/add_task')
async def add_task(t: CreateTask):
    db = SessionLocal()

    # Исправлено: создаем объект Task
    new_task = Task(description=t.description)
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    db.close()
    return {"NewTask": new_task}


@app.delete('/tasks/{task_name}')
async def delete_task_by_name(task_name: str):
    db = SessionLocal()

    task = db.query(Task).filter(Task.description == task_name).first()
    if task:  # Исправлено: проверяем task, а не task in Task
        db.delete(task)
        db.commit()  # Добавлено: нужен commit()
        db.close()
        return {"Delete": "Task was deleted"}
    else:
        db.close()  # Добавлено: закрываем сессию
        raise HTTPException(status_code=404, detail="Not found")


@app.delete('/tasks')
async def delete_all():
    db = SessionLocal()

    # Исправлено: удаляем все записи
    db.query(Task).delete()
    db.commit()  # Добавлено: нужен commit()
    db.close()
    return {"Task": "Empty"}