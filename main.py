from fastapi import FastAPI

app = FastAPI()

@app.get("/students")
def get_students():
    students = [
        {"id": 1, "name": "An"},
        {"id": 2, "name": "Bình"},
        {"id": 3, "name": "Cường"}
    ]
    return students[0]