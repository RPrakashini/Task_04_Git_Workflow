from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/api")
def get_data():
    return jsonify({
        "message": "API is working",
        "status": "success"
    })

if __name__ == "__main__":
    app.run(debug=True)
