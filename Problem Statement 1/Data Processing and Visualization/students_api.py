from fastapi import FastAPI
app=FastAPI(title="Students Scores API")
@app.get("/students")
def get_students():
    return[
        {"name":"Alice","score":85},
        {"name":"Bob","score":78},
        {"name":"Charlie","score":92},
        {"name":"David","score":88},
        {"name":"Eva","score":74}
    ]
    