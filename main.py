import fastapi
from fastapi import FastAPI #class
app = FastAPI() #object creation
@app.get("/api") #path
def Get_data():
    return "Welcome to fastAPT First App"