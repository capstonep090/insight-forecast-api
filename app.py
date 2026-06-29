from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/get-forecast', methods=['GET'])
def get_forecast():
    # REPLACE THIS with your actual analysis logic
    # For now, it returns a sample prediction
    prediction = "Stable" 
    confidence = 85
    return jsonify({
        "status": "success",
        "prediction": prediction,
        "confidence_score": confidence
    })

if __name__ == '__main__':
    app.run()