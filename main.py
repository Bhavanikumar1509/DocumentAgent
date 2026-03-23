import os
from fastapi import FastAPI, UploadFile, File
from fastapi.responses import JSONResponse
import shutil

from ingest import ingest
from agent import CompanyDocAgent

DATA_PATH = "./data"

app = FastAPI()

os.makedirs(DATA_PATH, exist_ok=True)

# Instantiate the agent once, reusing it for all requests
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
agent = CompanyDocAgent()

@app.post("/ingestion")
async def upload_file(file: UploadFile = File(...)):
    file_path = os.path.join(DATA_PATH, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    ingest()

    return JSONResponse({
        "message": f"{file.filename} ingested  successfully"
    })



@app.get("/ask")
def ask_question(q: str):
    response = agent.answer_question(q)  # <-- use the method
    return {"question": q, "answer": response}


@app.get("/")
def health():
    return {"status": "running"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=7017)