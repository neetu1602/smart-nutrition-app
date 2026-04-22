from fastapi import APIRouter, UploadFile, File

router = APIRouter()

@router.post("/detect-food")
async def detect_food(image: UploadFile = File(...)):
  return {
    "filename": image.filename,
    "content_type": image.content_type
  }