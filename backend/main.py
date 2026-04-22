from fastapi import FastAPI
from routes.food import router as food_router

app = FastAPI()

app.include_router(food_router)

@app.get("/")
def read_root():
  return{"message":"Hello, smart Nutrition App !"}


