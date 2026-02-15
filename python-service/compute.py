from flask import Flask, request, jsonify
import os
import requests

app = Flask(__name__)

@app.route('/compute_average_age', methods=['POST'])
def compute_average_age():  

    call_api_from_env()
    # Process the request data
    data = request.json['data']
    if not data:
        return jsonify({'error': 'No data provided'}), 400
    
    # Extract ages from the data
    ages = [item['age'] for item in data if 'age' in item]
    if not ages:
        return jsonify({'error': 'No age data available'}), 400
    
    # Compute the average age
    average_age = round(sum(ages) / len(ages), 1)

    return jsonify({'average_age': average_age})

def call_api_from_env():
    url = os.getenv("GO_SERVICE_URL")

    if not url:
        print("Environment variable GO_SERVICE_URL is not set")
        return

    try:
        response = requests.get(url, timeout=10)

        print(f"Status Code: {response.status_code}")

        # Try to print JSON nicely
        try:
            print("Response JSON:")
            print(response.json())
        except ValueError:
            print("Response Text:")
            print(response.text)

    except requests.exceptions.RequestException as e:
        print(f"Request failed: {e}")

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)