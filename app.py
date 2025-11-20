from flask import Flask, render_template, request
from movies_data import MOVIES

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/search")
def search():
    query = request.args.get("q", "").strip().lower()
    results = []

    if query:
        for m in MOVIES:
            title_match = query in m["title"].lower()
            genre_match = any(query in g.lower() for g in m["genres"])
            if title_match or genre_match:
                results.append(m)

    return render_template("results.html", query=query, movies=results)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

