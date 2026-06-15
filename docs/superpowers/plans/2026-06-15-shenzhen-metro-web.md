# Shenzhen Metro Web Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a Python Flask website for Shenzhen metro route lookup that can be deployed to Render.

**Architecture:** The app separates metro data, route planning, Flask routes, templates, and static assets. Metro lines are stored in JSON, loaded into an in-memory graph, then queried by a route planner that prefers fewer stations and fewer transfers.

**Tech Stack:** Python 3, Flask, Jinja2, Gunicorn, JSON data, unittest.

---

### Task 1: Core Route Planner

**Files:**
- Create: `tests/test_route_planner.py`
- Create: `services/route_planner.py`
- Create: `services/__init__.py`

- [ ] **Step 1: Write failing tests**

Create tests for direct routes, transfer routes, same station validation, and unknown stations.

- [ ] **Step 2: Run tests and verify failure**

Run: `python -m unittest discover -s tests -v`
Expected: tests fail because `services.route_planner` does not exist yet.

- [ ] **Step 3: Implement minimal route planner**

Implement graph construction from line dictionaries and route search that returns station list, segments, station count, transfer count, and estimated minutes.

- [ ] **Step 4: Run tests and verify pass**

Run: `python -m unittest discover -s tests -v`
Expected: all route planner tests pass.

### Task 2: Flask App and Pages

**Files:**
- Create: `app.py`
- Create: `templates/base.html`
- Create: `templates/index.html`
- Create: `templates/lines.html`
- Create: `static/css/style.css`
- Create: `static/js/main.js`
- Create: `data/metro_lines.json`

- [ ] **Step 1: Add metro data**

Add a practical first dataset with Shenzhen metro lines 1, 2, 3, 4, 5, and 11 using shared station names for transfers.

- [ ] **Step 2: Implement Flask routes**

Implement `/`, `/lines`, `/api/stations`, `/api/lines`, `/api/route`, and `/healthz`.

- [ ] **Step 3: Implement templates and JavaScript**

Render a responsive route query UI and fetch API route results from the browser.

### Task 3: Deployment and Documentation

**Files:**
- Create: `requirements.txt`
- Create: `Procfile`
- Create: `README.md`

- [ ] **Step 1: Add dependencies**

Pin Flask and Gunicorn in `requirements.txt`.

- [ ] **Step 2: Add Render start command**

Create `Procfile` with `web: gunicorn app:app`.

- [ ] **Step 3: Add README**

Document local run, tests, and Render deployment settings.

### Task 4: Verification

**Files:**
- Read all created files.

- [ ] **Step 1: Run unit tests**

Run: `python -m unittest discover -s tests -v`
Expected: all tests pass.

- [ ] **Step 2: Validate app imports**

Run: `python -m py_compile app.py services/route_planner.py`
Expected: exit code 0.

- [ ] **Step 3: Confirm project files**

Run: `Get-ChildItem -Recurse -File`
Expected: all planned files exist.
