from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify(message="Hello from Flask on AWS!")

@app.route('/health')
def health():
    return jsonify(status="ok")

@app.route('/about')
def about():
    return jsonify(
        app="Flask DevOps Demo",
        version="1.0",
        author="Misbah"
    )

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
