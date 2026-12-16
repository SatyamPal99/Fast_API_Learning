from fastapi import FastAPI
import json

app=FastAPI()

def load_data():
    with open('patients.json','r') as f:
        data=json.load(f)
    return data

@app.get("/") # endpoint is "/"
def hello():
    return {"message": "Patient Management System API"}

@app.get("/about") # second endpoint is "/about"
def about():
    return {"message": "A fully functioned API to manage your patient records."}

@app.get("/view") # third endpoint is "/view"
def view():
    data=load_data()

    return data

