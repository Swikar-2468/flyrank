from fastapi import FastAPI, HTTPException, status

app = FastAPI()

task = [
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
def tasks():
    return task

@app.get("/tasks/{id}")
def tasks(id:int):
    for val in task:
        if id == val["id"]:
            return val
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"post with id:{id} doesnot exist!!!")
    

