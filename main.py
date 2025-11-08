from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({"message": " InternWorld Flask Microservice running successfully!"})

@app.route('/info')
def info():
    return jsonify({
        "project": "InternWorld Task 1",
        "developer": "Siddharth Sivadas",
        "status": "Active",
        "language": "Python (Flask)"
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
