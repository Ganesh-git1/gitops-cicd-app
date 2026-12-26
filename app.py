from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return "Hello Ganesh, GitOps CI/CD app v2 deployed by ArgoCD"


@app.route("/health")
def health():
    return jsonify(status="ok")


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
