from flask import Flask, jsonify, request
from flask_cors import CORS

def create_app(initial_sum: float = 0) -> Flask:
    app = Flask(__name__)
    CORS(app)
    app.config["CUMULATIVE_SUM"] = initial_sum

    @app.post("/sum/add")
    def add_to_sum():
        data = request.get_json(silent=True) or {}
        if "value" not in data:
            return jsonify({"error": "Bad request: missing 'value'"}), 400

        raw_value = data["value"]
        # Reject booleans (since isinstance(True, int) is True in Python) and non-numeric values
        if isinstance(raw_value, bool) or not isinstance(raw_value, (int, float)):
            return jsonify({"error": "Bad request: 'value' must be a number"}), 400

        app.config["CUMULATIVE_SUM"] += raw_value
        return jsonify({"cumulative_sum": app.config["CUMULATIVE_SUM"]}), 200

    @app.get("/sum")
    def get_sum():
        return jsonify({"cumulative_sum": app.config["CUMULATIVE_SUM"]}), 200

    return app


app = create_app()