import os
import shutil
from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.responses import FileResponse, HTMLResponse, JSONResponse
 
app = FastAPI()
 
@app.get("/")
def read_root():
    html_content = """<!DOCTYPE html>
<html>
<head>
    <title>GFG</title>
</head>
<body>
    <h2>Geeks for Geeks </h2>
    <form action="http://127.0.0.1:8000/upload" method="post" enctype="multipart/form-data">
        <!-- File input field -->
        <label for="file">Choosen file will be saved on server :</label>
        <input type="file" id="file" name="file" accept=".txt, .pdf, .jpg">

        <br><br>
        
        <!-- Submit button -->
        <input type="submit" value="Upload">
    </form>
</body>
</html>"""
    return HTMLResponse(content=html_content)

@app.post("/upload")
async def save_upload_file(file: UploadFile = File(...)):
    file_path = os.path.join("uploads", file.filename)
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    return {"info": "File saved successfully", "filename": file.filename}

@app.get("/list")
async def list_uploaded_files():
    try:
        files = os.listdir("uploads")
        return JSONResponse(content={"files": files})
    except FileNotFoundError:
        return JSONResponse(content={"files": []})
    
@app.get("/files/{filename}")
async def download_file(filename: str):
    filename = os.path.basename(filename)
    file_path = os.path.join("uploads", filename)
    
    if not os.path.isfile(file_path):
        raise HTTPException(status_code=404, detail="File not found")
    
    return FileResponse(file_path, media_type='application/octet-stream', filename=filename)