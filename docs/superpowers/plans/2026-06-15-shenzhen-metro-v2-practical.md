# Shenzhen Metro Practical V2 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Extend the first version with fuller Shenzhen metro data, schematic line visualization, fare estimation, line colors, transfer labels, and station detail pages.

**Architecture:** Keep the Flask app simple and server-rendered. The route planner remains the shared service for station metadata, transfers, route output, and fare estimates. Templates render the query page, line list, schematic map, and station detail pages from the same JSON data.

**Tech Stack:** Python 3, Flask, Jinja2, JSON data, unittest, CSS/JS.

---

### Task 1: Planner Metadata and Fare Tests

**Files:**
- Modify: `tests/test_route_planner.py`
- Modify: `services/route_planner.py`

- [ ] Add tests for line colors in route segments, fare estimate output, transfer station metadata, station details, and unknown station detail validation.
- [ ] Run `.\.venv\Scripts\python.exe -m unittest discover -s tests -v` and verify expected failures.
- [ ] Implement planner metadata helpers and fare calculation.
- [ ] Run tests and verify pass.

### Task 2: Flask API and Page Tests

**Files:**
- Modify: `tests/test_app.py`
- Modify: `app.py`

- [ ] Add tests for `/map`, `/stations/<station_name>`, `/api/stations/<station_name>`, and route fare output.
- [ ] Run tests and verify expected failures.
- [ ] Implement new routes and API responses.
- [ ] Run tests and verify pass.

### Task 3: Data Expansion

**Files:**
- Modify: `data/metro_lines.json`

- [ ] Replace the starter data with a broader operating-line dataset covering lines 1, 2/8, 3, 4, 5, 6, 6支线, 7, 9, 10, 11, 12, 13, 14, 16, and 20.
- [ ] Preserve consistent transfer station names across lines.
- [ ] Keep line colors in data for visual tags and route segments.

### Task 4: UI Expansion

**Files:**
- Modify: `templates/base.html`
- Modify: `templates/index.html`
- Modify: `templates/lines.html`
- Create: `templates/map.html`
- Create: `templates/station.html`
- Modify: `static/css/style.css`
- Modify: `static/js/main.js`

- [ ] Add navigation links for route query, schematic map, and line browsing.
- [ ] Add line-color pills, transfer tags, fare output, and station links.
- [ ] Add schematic map page with one colored row per line.
- [ ] Add station detail page showing lines, transfer status, and adjacent stations.

### Task 5: Documentation and Verification

**Files:**
- Modify: `README.md`
- Read: all changed files

- [ ] Document V2 features and data scope.
- [ ] Run `.\.venv\Scripts\python.exe -m unittest discover -s tests -v`.
- [ ] Run `.\.venv\Scripts\python.exe -m py_compile app.py services\route_planner.py tests\test_app.py tests\test_route_planner.py`.
