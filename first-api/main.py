from fastapi import FastAPI, HTTPException, Depends, status
from sqlalchemy.orm import Session
from database import Base, engine, SessionLocal, get_db
from models import Task

app = FastAPI()

Base.metadata.create_all(bind=engine)

task_list= [
    {
        "id" : 1,
        "title" : "flyrank assignment 1",
        "done" : True
    },
    {
        "id" : 2,
        "title" : "flyrank assignment 2",
        "done" : False
    },
    {
        "id" : 3,
        "title" : "flyrank assignment 3",
        "done" : False
    }
]







@app.get("/")
def home():
    return {
        "name" : "Task API",
        "version" : "1.0",
        "endpoints" : ["/tasks"]
    }


@app.get("/health")
def health():
    return {
        "status" : "ok"
    }

@app.get("/tasks")
def get_all_tasks(db:Session = Depends(get_db)):
    tasks = db.query(Task).all()
    if not tasks:
        db.add_all([Task(**task) for task in task_list])
        db.commit()
        return db.query(Task).all()

    
    return tasks    

@app.get("/tasks/{id}")
def get_tasks_with_id(id:int, db:Session = Depends(get_db)):
    task = db.query(Task).filter(Task.id == id).first()
    
    if task:
        return task
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"post with id:{id} doesnot exist!!!")
    


@app.post("/tasks", status_code=status.HTTP_201_CREATED)
def post_tasks(post:dict, db:Session = Depends(get_db)):
    if 'title' not in post.keys():
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail = 'key error')
    
    # tasks.append(new_post)

    task = Task(
        title=post["title"],
        done=False
    )

    db.add(task)
    db.commit()
    db.refresh(task)
    return task

@app.put("/tasks/{id}", status_code=status.HTTP_200_OK)
def put_tasks(post:dict, id:int):
    id_found = 0
    updated = False
    for task in tasks:
        if id == task['id']:
            id_found = 1
            if 'title' in post.keys():
                task['title'] = post['title']
                updated = True
            if 'done' in post.keys():
                task['done'] = post['done']
                updated = True

            if updated:
                return tasks
            
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail = 'Empty or Invalid Request')
        
    if id_found == 0:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail = f"id:{id} not found")
    
@app.delete("/tasks/{id}")
def delete_task(id:int):
    for task in tasks:
        if id == task['id']:
            tasks.remove(task)
            raise HTTPException(status_code=status.HTTP_204_NO_CONTENT, detail = f"Successfully deleted todo with id:{id}")
    
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail = f"id:{id} not found")