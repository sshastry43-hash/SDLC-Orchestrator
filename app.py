from flask import Flask, jsonify, render_template, request
from src.dashboard import DashboardService
from src.orchestrator import SDLCOrchestrator

app = Flask(__name__, template_folder="templates")
engine = SDLCOrchestrator()
dashboard_service = DashboardService()


@app.get("/")
def home():
    return render_template("index.html")


@app.get("/health")
def health():
    return jsonify({"status": "ok", "message": "SDLC Orchestrator Engine is running"})


@app.post("/workflow/start")
def start_workflow():
    payload = request.get_json() or {}
    idea = payload.get("idea", "")
    state = engine.start_workflow(idea)
    return jsonify(state)


@app.get("/workflow/state")
def get_state():
    return jsonify(engine.state)


@app.get("/workflow/dashboard")
def get_dashboard():
    return jsonify(dashboard_service.build_dashboard(engine.state))


@app.post("/workflow/confirm")
def confirm_workflow():
    payload = request.get_json() or {}
    state = payload.get("state", {})
    feedback = payload.get("feedback", "")
    updated = engine.confirm_business_context(state, feedback)
    return jsonify(updated)


@app.post("/workflow/approve-design")
def approve_design():
    payload = request.get_json() or {}
    state = payload.get("state", {})
    decision = payload.get("decision", "")
    updated = engine.approve_solution_design(state, decision)
    return jsonify(updated)


@app.post("/workflow/confirm-tests")
def confirm_tests():
    payload = request.get_json() or {}
    state = payload.get("state", {})
    decision = payload.get("decision", "")
    updated = engine.confirm_test_cases(state, decision)
    return jsonify(updated)


@app.post("/workflow/go-live")
def go_live():
    payload = request.get_json() or {}
    state = payload.get("state", {})
    updated = engine.trigger_go_live(state)
    return jsonify(updated)


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
