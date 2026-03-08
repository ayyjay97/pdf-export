# PDF Export Microservice

A lightweight, asynchronous microservice built with Python, FastAPI, and Playwright. This service takes a target URL and converts the fully rendered web page into a formatted PDF document.

## Features

* **Asynchronous Processing:** Built on FastAPI for high-performance concurrent requests.

* **Exact Visual Rendering:** Utilizes Playwright and headless Chromium to capture pages exactly as they are displayed, including CSS backgrounds and dynamic elements.

* **RESTful API:** Clean endpoint design accepting JSON payloads.

## Installation

1. Clone the repository.

2. Install the Python dependencies:

    ```bash
    pip install -r requirements.txt
    ```

3. Install the Playwright browser binaries:

    ```Bash
    playwright install chromium
    ```

## Usage

Start the development server:

```Bash
python pdf_service.py
```

Send a POST request to /api/v1/export with the following JSON body:

```JSON
{
  "url": "[https://example.com](https://example.com)"
}
```
