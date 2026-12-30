
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from datetime import datetime
from html import escape

app = FastAPI(
    title="We-Will-Fart-All-Day",
    description="Scripts and projects showcase",
    version="2.0.0"
)

SCRIPTS = [
    {
        "name": "c00lkidd Morph",
        "description": "A character morph with animation support.",
        "version": "BETA 43",
        "status": "Updated",
        "category": "Avatar"
    },
    {
        "name": "Quran Player V4",
        "description": "A Quran player with surah playback.",
        "version": "V4",
        "status": "Complete",
        "category": "Utility"
    },
    {
        "name": "Animation Logger",
        "description": "A tool for exploring character animations.",
        "version": "V1",
        "status": "Development",
        "category": "Tools"
    }
]


@app.get("/", response_class=HTMLResponse)
async def home():
    cards = ""

    for script in SCRIPTS:
        cards += f"""
        <article class="script-card">
            <div class="card-top">
                <span class="category">{escape(script['category'])}</span>
                <span class="status">{escape(script['status'])}</span>
            </div>
            <h2>{escape(script['name'])}</h2>
            <p>{escape(script['description'])}</p>
            <div class="card-bottom">
                <span>{escape(script['version'])}</span>
                <button onclick="copyName('{escape(script['name'])}')">
                    Copy name
                </button>
            </div>
        </article>
        """

    return f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <title>WE ARENT DEVS</title>
        <style>
            * {{ box-sizing: border-box; }}
            body {{
                margin: 0;
                background: #09090d;
                color: #f5f5f7;
                font-family: Arial, sans-serif;
            }}
            header {{
                padding: 22px 8%;
                border-bottom: 1px solid #252530;
                display: flex;
                justify-content: space-between;
                align-items: center;
            }}
            header h2 {{ font-size: 18px; letter-spacing: 2px; }}
            nav a {{
                color: #aaa;
                text-decoration: none;
                margin-left: 22px;
            }}
            .hero {{
                padding: 75px 8% 45px;
                text-align: center;
            }}
            .hero h1 {{
                font-size: clamp(38px, 7vw, 68px);
                margin: 0;
                letter-spacing: -3px;
            }}
            .hero p {{ color: #92929e; }}
            .scripts {{
                max-width: 1100px;
                margin: auto;
                padding: 35px 20px 80px;
            }}
            .section-heading {{
                display: flex;
                justify-content: space-between;
                align-items: center;
                flex-wrap: wrap;
                gap: 15px;
            }}
            input {{
                background: #171720;
                border: 1px solid #30303d;
                padding: 12px 16px;
                border-radius: 9px;
                color: white;
                outline: none;
            }}
            .grid {{
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
                gap: 18px;
                margin-top: 25px;
            }}
            .script-card {{
                background: #14141c;
                border: 1px solid #292936;
                border-radius: 15px;
                padding: 22px;
                transition: .2s;
            }}
            .script-card:hover {{
                transform: translateY(-4px);
                border-color: #8b5cf6;
            }}
            .card-top, .card-bottom {{
                display: flex;
                justify-content: space-between;
                align-items: center;
                gap: 10px;
            }}
            .category {{ color: #a78bfa; font-size: 12px; }}
            .status {{
                color: #86efac;
                font-size: 11px;
                background: #123020;
                padding: 5px 9px;
                border-radius: 20px;
            }}
            .script-card h2 {{ margin-top: 25px; font-size: 20px; }}
            .script-card p {{
                color: #9999a5;
                min-height: 40px;
                line-height: 1.5;
            }}
            .card-bottom {{
                border-top: 1px solid #292936;
                padding-top: 16px;
                margin-top: 20px;
                color: #aaa;
                font-size: 12px;
            }}
            button {{
                background: #252333;
                border: 1px solid #39354d;
                color: white;
                padding: 9px 13px;
                border-radius: 8px;
                cursor: pointer;
            }}
            button:hover {{ background: #6d48c5; }}
            footer {{
                text-align: center;
                padding: 30px;
                color: #666;
                border-top: 1px solid #252530;
            }}
        </style>
    </head>
    <body>
        <header>
            <h2>WE ARENT DEVS</h2>
            <nav>
                <a href="/">Home</a>
                <a href="#scripts">Scripts</a>
                <a href="/docs">API</a>
            </nav>
        </header>

        <section class="hero">
            <h1>Scripts & Projects</h1>
            <p>A collection of tools, experiments and projects.</p>
        </section>

        <main class="scripts" id="scripts">
            <div class="section-heading">
                <h2>Featured Scripts</h2>
                <input id="search" placeholder="Search scripts..."
                       oninput="filterScripts()">
            </div>

            <div class="grid" id="scriptGrid">
                {cards}
            </div>
        </main>

        <footer>
            Python powered • {datetime.now().year}
        </footer>

        <script>
            function filterScripts() {{
                const query = document.getElementById("search").value.toLowerCase();
                document.querySelectorAll(".script-card").forEach(card => {{
                    card.style.display = card.innerText.toLowerCase().includes(query)
                        ? "block" : "none";
                }});
            }}

            function copyName(name) {{
                navigator.clipboard.writeText(name);
            }}
        </script>
    </body>
    </html>
    """


@app.get("/api/scripts")
async def get_scripts():
    return {"scripts": SCRIPTS, "count": len(SCRIPTS)}


@app.get("/api/status")
async def status():
    return {
        "status": "online",
        "project": "We-Will-Fart-All-Day",
        "time": datetime.now().isoformat()
    }
