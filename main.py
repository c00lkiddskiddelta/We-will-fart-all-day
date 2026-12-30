from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from datetime import datetime
from html import escape
import json

app = FastAPI(
    title="We-Will-Fart-All-Day",
    description="Scripts and projects showcase",
    version="2.1.0"
)
app.mount("/static", StaticFiles(directory="static"), name="static")
SCRIPTS = [
    {
        "name": "c00lkidd Morph",
        "description": "A character morph with animation support.",
        "version": "BETA 43",
        "status": "Updated",
        "category": "Avatar",
        "loader": 'loadstring(game:HttpGet("https://scriptblox.com/raw/Universal-Script-c00lkidd-morph-Beta-CLIENT-234701"))()'
    },
    {
        "name": "Quran Player V4",
        "description": "A Quran player with surah playback.",
        "version": "V4",
        "status": "Complete",
        "category": "Utility",
        "loader": 'loadstring(game:HttpGet("https://raw.githubusercontent.com/c00lkiddskiddelta/Quran-Obfuscated/refs/heads/main/Quran%20Obfuscated.lua"))()'
    },
    {
        "name": "Animation Logger",
        "description": "A tool for exploring character animations.",
        "version": "V1",
        "status": "Development",
        "category": "Tools",
        "loader": None
    }
]


@app.get("/", response_class=HTMLResponse)
async def home():
    cards = ""

    for script in SCRIPTS:
        name = escape(script["name"])
        description = escape(script["description"])
        version = escape(script["version"])
        category = escape(script["category"])
        status = escape(script["status"])

        if script["loader"]:
            button = f"""
            <button onclick='copyLoader({json.dumps(script["loader"])})'>
                Copy loadstring
            </button>
            """
        else:
            button = """
            <button onclick="copyName('Animation Logger')">
                Copy name
            </button>
            """

        cards += f"""
        <article class="script-card">
            <div class="card-top">
                <span class="category">{category}</span>
                <span class="status">{status}</span>
            </div>
            <h2>{name}</h2>
            <p>{description}</p>
            <div class="card-bottom">
                <span>{version}</span>
                {button}
            </div>
        </article>
        """

    return f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <link rel="stylesheet" href="/static/style.css">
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
            #toast {{
                position: fixed;
                bottom: 25px;
                left: 50%;
                transform: translateX(-50%);
                background: #242333;
                color: white;
                padding: 12px 20px;
                border-radius: 10px;
                opacity: 0;
                transition: opacity .2s;
                pointer-events: none;
            }}
            #toast.show {{ opacity: 1; }}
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

        <div id="toast">Copied to clipboard</div>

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

            async function copyText(text) {{
                try {{
                    await navigator.clipboard.writeText(text);
                    showToast("Copied to clipboard");
                }} catch (error) {{
                    const area = document.createElement("textarea");
                    area.value = text;
                    document.body.appendChild(area);
                    area.select();
                    const success = document.execCommand("copy");
                    area.remove();
                    showToast(success ? "Copied to clipboard" : "Copy failed");
                }}
            }}

            function copyLoader(loader) {{
                copyText(loader);
            }}

            function copyName(name) {{
                copyText(name);
            }}

            function showToast(message) {{
                const toast = document.getElementById("toast");
                toast.textContent = message;
                toast.classList.add("show");
                setTimeout(() => toast.classList.remove("show"), 1800);
            }}
        </script>
    </body>
    </html>
    """


@app.get("/api/scripts")
async def get_scripts():
    return {
        "scripts": SCRIPTS,
        "count": len(SCRIPTS)
    }


@app.get("/api/status")
async def status():
    return {
        "status": "online",
        "project": "We-Will-Fart-All-Day",
        "version": app.version,
        "time": datetime.now().isoformat()
    }
