from __future__ import annotations

import json
import os
from pathlib import Path

from flask import Flask, jsonify, render_template, request
from urllib.parse import unquote

from services.route_planner import RoutePlanner


BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "metro_lines.json"

app = Flask(__name__)


def load_lines() -> list[dict]:
    with DATA_PATH.open("r", encoding="utf-8") as file:
        payload = json.load(file)
    return payload["lines"]


planner = RoutePlanner(load_lines())


@app.get("/")
def index():
    return render_template("index.html", stations=planner.all_stations())


@app.get("/lines")
def lines():
    return render_template("lines.html", lines=planner.all_lines(), planner=planner)


@app.get("/map")
def metro_map():
    return render_template("map.html", lines=planner.all_lines(), planner=planner)


@app.get("/stations/<station_name>")
def station_page(station_name: str):
    try:
        detail = planner.station_detail(unquote(station_name))
    except ValueError as error:
        return render_template("station.html", error=str(error), station=None), 404
    return render_template("station.html", station=detail, error=None)


@app.get("/api/stations")
def api_stations():
    return jsonify({"stations": planner.all_stations()})


@app.get("/api/stations/<station_name>")
def api_station_detail(station_name: str):
    try:
        return jsonify(planner.station_detail(unquote(station_name)))
    except ValueError as error:
        return jsonify({"error": str(error)}), 404


@app.get("/api/lines")
def api_lines():
    return jsonify({"lines": planner.all_lines()})


@app.get("/api/route")
def api_route():
    start = request.args.get("start", "").strip()
    end = request.args.get("end", "").strip()

    if not start or not end:
        return jsonify({"error": "请选择起点站和终点站"}), 400

    try:
        return jsonify(planner.find_route(start, end))
    except ValueError as error:
        return jsonify({"error": str(error)}), 400


@app.get("/healthz")
def healthz():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    debug = os.environ.get("FLASK_DEBUG") == "1"
    app.run(host="0.0.0.0", port=port, debug=debug)
