from fastapi import FastAPI, HTTPException
from fastapi.responses import Response
from pydantic import BaseModel
from playwright.async_api import async_playwright

app = FastAPI(title="PDF Export Microservice", description="Converts URLs to PDF files.")

class ExportRequest(BaseModel):
    url: str

@app.post("/api/v1/export")
async def export_pdf(request: ExportRequest):
    try:
        async with async_playwright() as p:
            # Launch a headless instance of Chromium
            browser = await p.chromium.launch(headless=True)
            page = await browser.new_page()
            
            # Navigate to the URL and wait for network activity to stop
            await page.goto(request.url, wait_until="networkidle")
            
            # Generate the PDF with backgrounds enabled
            pdf_bytes = await page.pdf(
                format="A4", 
                print_background=True,
                margin={"top": "0.5in", "right": "0.5in", "bottom": "0.5in", "left": "0.5in"}
            )
            
            await browser.close()
            
        # Return the raw PDF bytes with the correct MIME type
        return Response(content=pdf_bytes, media_type="application/pdf")
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to generate PDF: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)