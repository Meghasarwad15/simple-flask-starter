
from flask import Flask, request, jsonify, render_template
from app.handle_greeting import handle_greeting

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/test", methods=["POST"])
def test():
    content = request.get_json(silent=True)

    if not isinstance(content, dict):
        return jsonify({
            "success": False,
            "error": "Invalid request"
        }), 400

    greeting = handle_greeting(content)

    return jsonify(greeting)


if __name__ == "__main__":
    app.run(debug=True)
