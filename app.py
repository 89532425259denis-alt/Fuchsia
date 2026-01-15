import os
from flask import Flask, request, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)

KATE_USER_AGENT = "KateMobileAndroid/56 lite-633 (Android 4.4.2; SDK 19; x86; Google Nexus 5; ru)"

@app.route('/vk_search')
def vk_search():
    query = request.args.get('q')
    token = request.args.get('token')
    
    if not query or not token:
        return jsonify({"error": "Missing query or token"}), 400

    try:
        params = {
            "q": query,
            "access_token": token,
            "v": "5.131",
            "count": 1
        }
        headers = {"User-Agent": KATE_USER_AGENT}
        
        response = requests.get(
            "https://api.vk.com/method/audio.search", 
            params=params, 
            headers=headers
        )
        data = response.json()
        
        if "response" in data and data["response"]["items"]:
            item = data["response"]["items"][0]
            return jsonify({
                "url": item.get("url"),
                "title": item.get("title"),
                "artist": item.get("artist")
            })
        
        return jsonify({"error": "Track not found", "raw": data}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    # Render сам назначит порт через переменную окружения PORT
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
