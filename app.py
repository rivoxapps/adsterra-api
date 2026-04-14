from flask import Flask, jsonify
import requests

app = Flask(__name__)

API_TOKEN = "a8758a86ce195032c8d83ad3e621b3c1"

@app.route('/api/earnings')
def earn():
    r = requests.get(
        "https://api.adsterra.com/v1/stats/publisher",
        headers={"Authorization": f"Bearer {API_TOKEN}"}
    )
    return jsonify(r.json())

app.run(host="0.0.0.0", port=10000)
