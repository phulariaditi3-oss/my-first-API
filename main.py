from fastapi import FastAPI
app = FastAPI()

@app.get("/getdata")
def home():
    return {"message":"hello guys this is my first api based project"}

@app.get("/about")
def about():
    return {"name":"aditi","course":"diploma"}

@app.get("/contact")
def contact():
    return {"emial":"phulariaditi3@gmail.com"}

