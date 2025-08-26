from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route("/")
def index():
    return "✅ GPT API sunucusu çalışıyor."

@app.route("/api/debug/getsession")
def getsession():
    return jsonify({
        "device_id": "example-device-id",
        "ip_used": request.remote_addr,
        "session_id": "example-session-id",
        "success": True
    })

@app.route("/api/satis-iade-ozeti", methods=["POST"])
def satis_iade_ozeti():
    data = request.get_json()
    start = data.get("startDate")
    end = data.get("endDate")

    if not start or not end:
        return jsonify({
            "error": "start_date/end_date eksik",
            "received": data,
            "success": False
        }), 400

    # Dummy veri örneği
    response_data = {
        "status": "OK",
        "startDate": start,
        "endDate": end,
        "totalSales": 18450,
        "totalRefunds": 2850,
        "netRevenue": 15600,
        "success": True
    }

    return jsonify(response_data)

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=10000)
