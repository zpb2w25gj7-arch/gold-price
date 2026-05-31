from flask import Flask, jsonify, Response
import urllib.request, json, os

app = Flask(__name__)
API_KEY = "goldapi-057f7c9c16367c130b1edc8d2c2e5255-io"

@app.route("/")
def home():
    return Response(open("index.html").read(), mimetype="text/html")

@app.route("/api/gold")
def gold():
    req = urllib.request.Request(
        "https://www.goldapi.io/api/XAU/USD",
        headers={"x-access-token": API_KEY}
    )
    with urllib.request.urlopen(req, timeout=10) as r:
        d = json.loads(r.read())
    return jsonify({"price": d.get("price"), "high": d.get("high_price"),
        "low": d.get("low_price"), "open": d.get("open_price"),
        "ch": d.get("ch"), "chp": d.get("chp")})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8000)))
