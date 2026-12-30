
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from datetime import datetime

app = FastAPI(
    title="We-Will-Fart-All-Day",
    description="A Python recreation of wearentdevs.net",
    version="1.0.0"
)

@app.get("/", response_class=HTMLResponse)
async def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>We-Will-Fart-All-Day</title>
        <meta name="viewport" content="width=device-width, initial-scale=1">
    </head>
    <body style="
        background:#09090d;
        color:white;
        font-family:Arial,sans-serif;
        text-align:center;
        padding:80px 20px;
    ">
        <h1>WE ARENT DEVS</h1>
        <p style="color:#999">A little corner of the internet.</p>

        <div style="
            max-width:600px;
            margin:40px auto;
            padding:30px;
            background:#17171f;
            border:1px solid #292936;
            border-radius:16px;
        ">
            <h2>Welcome</h2>
            <p>Projects, scripts and more coming soon.</p>
            <a href="/docs" style="color:#a78bfa">API Documentation</a>
        </div>

        <p style="color:#666">
            Python powered • {datetime.now().year}
        </p>
    </body>
    </html>
    """

@app.get("/api/status")
async def status():
    return {
        "status": "online",
        "project": "We-Will-Fart-All-Day",
        "time": datetime.now().isoformat()
    }
