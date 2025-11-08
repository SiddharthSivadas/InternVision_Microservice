from flask import Flask, jsonify
import requests   # lets one service call another

app = Flask(__name__)

@app.route('/')
def communicate():
    try:
        # call Service A running on port 5000
        response = requests.get('http://service_a:5000/info')
        data = response.json()
        return jsonify({
            "message": "Service B successfully talked to Service A!",
            "received_data": data
        })
    except Exception as e:
        return jsonify({"error": str(e)})

if __name__ == '__main__':
    app.run(host='0.0.0.0',port=5001,debug=False)