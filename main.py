from fastapi import FastAPI, HTTPException, Body
from fastapi.middleware.cors import CORSMiddleware
from pydantic import HttpUrl, BaseModel
import yt_dlp

app = FastAPI()

# Enable CORS for Jotform and testing
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_methods=["POST"],
    allow_headers=["*"],
)

class DownloadRequest(BaseModel):
    url: HttpUrl
    quality: str = "best"

@app.post("/download")
async def download_video(request: DownloadRequest):
    url = str(request.url)
    
    ydl_opts = {
        'format': 'best',
        'noplaylist': True,
    }
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            # Extract video info securely without downloading on server
            info = yt_dlp.YoutubeDL({'extract_flat': False, 'noplaylist': True}).extract_info(url, download=False)
            
            return {
                "success": True,
                "message": "Video processed successfully",
                "download_url": info.get('url'),
                "filename": f"{info.get('title', 'video')}.mp4",
                "format": info.get('ext', 'mp4')
            }
            
    except Exception as e:
        return {
            "success": False,
            "message": "Unable to process this video",
            "error": str(e)
        }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)