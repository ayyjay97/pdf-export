# PDF Export Microservice

A lightweight, asynchronous microservice built with Python, FastAPI, and Playwright. This service generates formatted PDF documents from web applications by accepting raw HTML payloads and rendering them via a headless Chromium browser.

## Features

* **Asynchronous Processing:** Built on FastAPI for high-performance concurrent requests.

* **Authenticated Context Support:** Accepts raw HTML strings alongside a base URL to bypass login screens and capture session-specific views accurately.

* **Exact Visual Rendering:** Utilizes Playwright to capture pages exactly as they are displayed, preserving CSS backgrounds, grid layouts, and dynamic elements.

* **Cross-Origin Resource Sharing (CORS):** Includes pre-configured middleware to accept secure POST requests from external frontend applications like Flask or React.

## Requirements

* Python 3.x
* FastAPI
* Uvicorn
* Playwright
* Pydantic

## Installation

1. Clone the repository and navigate to the microservice directory.
2. Install the required Python dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Install the Playwright Chromium binaries:

    ```Bash
    playwright install chromium
    ```

## Usage

Start the local development server:

```Bash
python main.py
```

The service will run on `http://0.0.0.0:8000`.

### API Reference

**Endpoint**: `POST /api/v1/export`

### Required Headers

* `Content-Type: application/json`

* `Accept: application/pdf`

### Request Body (JSON)

The endpoint requires both the base URL (to properly load relative assets like images or stylesheets) and the fully rendered HTML string.

```JSON
{
  "url": "http://localhost:5000/my_weekly_plan",
  "html": "<!DOCTYPE html><html><head>...</head><body>...</body></html>"
}
```

### Response

Returns a raw binary PDF file (`application/pdf`) styled with A4 dimensions and half-inch margins.
