from fastapi import FastAPI, HTTPException
from fastapi.responses import Response
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from playwright.async_api import async_playwright

app = FastAPI()

# Enable CORS so your Flask app can talk to this service
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, restrict this to your Flask app's URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ExportRequest(BaseModel):
    url: str
    html: str  # Added to accept raw HTML

@app.post("/api/v1/export")
async def export_pdf(request: ExportRequest):
    try:
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=True)
            page = await browser.new_page()
            
            # 1. Go to the URL first just to establish the base domain (so images/CSS load)
            await page.goto(request.url)
            
            # 2. Overwrite the page with the authenticated HTML we sent from the browser
            await page.set_content(request.html, wait_until="networkidle")
            
            pdf_bytes = await page.pdf(
                format="A4", 
                print_background=True,
                margin={"top": "0.5in", "right": "0.5in", "bottom": "0.5in", "left": "0.5in"}
            )
            
            await browser.close()
            
        return Response(content=pdf_bytes, media_type="application/pdf")
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to generate PDF: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)