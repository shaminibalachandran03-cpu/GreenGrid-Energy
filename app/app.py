from flask import Flask, jsonify, render_template
import os
import logging

app = Flask(__name__)
logging.basicConfig(level=logging.INFO)

VERSION = os.getenv("APP_VERSION", "1.0.0")

facilities = [
    {
        "name": "Coimbatore Solar Park",
        "generation": 480,
        "target": 500,
        "status": "Operational"
    },
    {
        "name": "Madurai Solar Park",
        "generation": 210,
        "target": 350,
        "status": "Warning"
    },
    {
        "name": "Tirunelveli Solar Park",
        "generation": 0,
        "target": 400,
        "status": "Offline"
    }
]
@app.route("/")
def home():
    total_generation = sum(
        facility["generation"] for facility in facilities
    )

    offline = sum(
        facility["status"] == "Offline"
        for facility in facilities
    )

    app.logger.info("Solar Farm dashboard accessed")

    return render_template(
        "index.html",
        total_facilities=len(facilities),
        total_generation=total_generation,
        offline_facilities=offline,
        facilities=facilities,
        version=VERSION,
        health="healthy"
   )
@app.route("/health")
def health():
    if os.getenv("SIMULATE_FAILURE") == "true":
        app.logger.error("Simulated application failure")
        return jsonify({"status": "unhealthy"}), 503

    return jsonify({"status": "healthy"}), 200

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
