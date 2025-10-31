import os
from app import create_app

app = create_app()

if __name__ == "__main__":
    use_https = os.getenv("FLASK_USE_HTTPS", "0") == "1"
    ssl_context = "adhoc" if use_https else None
    host = os.getenv("FLASK_HOST", "127.0.0.1")
    port = int(os.getenv("FLASK_PORT", "5000"))
    app.run(host=host, port=port, ssl_context=ssl_context)
