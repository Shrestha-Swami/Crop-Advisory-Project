from flask import Flask, render_template, jsonify, request
import csv
import os

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, 'static', 'data', 'raw')

STATE_DISTRICT_CSV = os.path.join(DATA_DIR, 'state_district_crop_map.csv')
SOIL_CSV = os.path.join(DATA_DIR, 'soil_data_raw.csv')
CROP_CSV = os.path.join(DATA_DIR, 'crop_requirements.csv')


def load_state_district_map():
    """
    Reads state_district_crop_map.csv and returns a dict:
      {
        "states": [
            {"name": "Rajasthan", "districts": ["Jaipur", "Ajmer", ...]},
            ...
        ]
      }
    Accepts either headers State/District or state/district.
    """
    states_dict = {}
    if not os.path.exists(STATE_DISTRICT_CSV):
        return {"states": []}

    with open(STATE_DISTRICT_CSV, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        # Be flexible with header names
        for row in reader:
            state = row.get('State') or row.get('state') or ''
            district = row.get('District') or row.get('district') or ''
            state = state.strip()
            district = district.strip()
            if not state or not district:
                continue
            if state not in states_dict:
                states_dict[state] = set()
            states_dict[state].add(district)

    result = {
        "states": [
            {"name": s, "districts": sorted(list(d))}
            for s, d in sorted(states_dict.items())
        ]
    }
    return result


def load_soils():
    """
    Reads soil_data_raw.csv and returns a list of unique soil types found in column 'Soil_Type'
    """
    soils = set()
    if not os.path.exists(SOIL_CSV):
        return []
    with open(SOIL_CSV, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            soil_type = row.get('Soil_Type')
            if soil_type:
                soils.add(soil_type.strip())
    return sorted(list(soils))


def load_crops():
    """
    Reads crop_requirements.csv and returns list of unique crop names from column 'Crop'
    """
    crops = set()
    if not os.path.exists(CROP_CSV):
        return []
    with open(CROP_CSV, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            crop = row.get('Crop')
            if crop and crop.strip():
                crops.add(crop.strip())
    return sorted(list(crops))


@app.route('/')
def index():
    # HTML page
    return render_template('index.html')


# -------- API endpoints for frontend (fetch) ----------

@app.route('/api/state-districts')
def api_state_districts():
    data = load_state_district_map()
    return jsonify(data)


@app.route('/api/soils')
def api_soils():
    data = load_soils()
    return jsonify({"soils": data})


@app.route('/api/crops')
def api_crops():
    data = load_crops()
    return jsonify({"crops": data})


@app.route('/api/submit-suitability', methods=['POST'])
def submit_suitability():
    """
    Receives data from the main form; here we only validate and echo back.
    Example JSON payload:
    {
      "state": "...",
      "district": "...",
      "season": "...",
      "land": 1.5,
      "irrigation": "yes/no",
      "soilType": "...",
      "mode": "Organic/Inorganic/Not Sure",
      "marketDistance": 12,
      "transport": "yes/no",
      "crops": [{"name":"Wheat","seedWeight":10}, ...]
    }
    """
    data = request.get_json(silent=True) or {}
    # Basic server-side checks (you also have client-side checks in JS)
    land = data.get("land")
    market_distance = data.get("marketDistance")

    if land is None or land < 0:
        return jsonify({"ok": False, "message": "Invalid land value"}), 400
    if market_distance is None or market_distance < 0:
        return jsonify({"ok": False, "message": "Invalid market distance"}), 400

    # You can store in DB / do analysis here. For now, just echo success.
    return jsonify({"ok": True, "message": "Form submitted successfully!"})


@app.route('/api/submit-trends', methods=['POST'])
def submit_trends():
    """
    Receives data from the trends form; here we just echo success.
    """
    data = request.get_json(silent=True) or {}
    # Could validate time range, selected crops, etc.
    return jsonify({"ok": True, "message": "Trends form submitted."})


if __name__ == '__main__':
    # Run the Flask server in debug mode
    app.run(debug=True)


# from flask import Flask, render_template, jsonify, request
# import csv
# import os

# # Google Translate safe import
# try:
#     from googletrans import Translator
# except ImportError:
#     from googletrans_temp import Translator

# app = Flask(__name__)

# BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# DATA_DIR = os.path.join(BASE_DIR, 'static', 'data', 'raw')

# STATE_DISTRICT_CSV = os.path.join(DATA_DIR, 'state_district_crop_map.csv')
# SOIL_CSV = os.path.join(DATA_DIR, 'soil_data_raw.csv')
# CROP_CSV = os.path.join(DATA_DIR, 'crop_requirements.csv')

# # ---------- CSV Loaders ----------
# def load_state_district_map():
#     states_dict = {}
#     if not os.path.exists(STATE_DISTRICT_CSV):
#         return {"states": []}
#     with open(STATE_DISTRICT_CSV, newline='', encoding='utf-8') as f:
#         reader = csv.DictReader(f)
#         for row in reader:
#             state = row.get('State') or row.get('state') or ''
#             district = row.get('District') or row.get('district') or ''
#             state, district = state.strip(), district.strip()
#             if not state or not district:
#                 continue
#             states_dict.setdefault(state, set()).add(district)
#     return {
#         "states": [
#             {"name": s, "districts": sorted(list(d))}
#             for s, d in sorted(states_dict.items())
#         ]
#     }

# def load_soils():
#     soils = set()
#     if not os.path.exists(SOIL_CSV):
#         return []
#     with open(SOIL_CSV, newline='', encoding='utf-8') as f:
#         reader = csv.DictReader(f)
#         for row in reader:
#             soil_type = row.get('Soil_Type')
#             if soil_type:
#                 soils.add(soil_type.strip())
#     return sorted(list(soils))

# def load_crops():
#     crops = set()
#     if not os.path.exists(CROP_CSV):
#         return []
#     with open(CROP_CSV, newline='', encoding='utf-8') as f:
#         reader = csv.DictReader(f)
#         for row in reader:
#             crop = row.get('Crop')
#             if crop and crop.strip():
#                 crops.add(crop.strip())
#     return sorted(list(crops))

# # ---------- Routes ----------
# @app.route('/')
# def index():
#     return render_template('index.html')

# @app.route('/api/state-districts')
# def api_state_districts():
#     return jsonify(load_state_district_map())

# @app.route('/api/soils')
# def api_soils():
#     return jsonify({"soils": load_soils()})

# @app.route('/api/crops')
# def api_crops():
#     return jsonify({"crops": load_crops()})

# @app.route('/api/submit-suitability', methods=['POST'])
# def submit_suitability():
#     data = request.get_json(silent=True) or {}
#     land = data.get("land")
#     market_distance = data.get("marketDistance")

#     if land is None or land < 0:
#         return jsonify({"ok": False, "message": "Invalid land value"}), 400
#     if market_distance is None or market_distance < 0:
#         return jsonify({"ok": False, "message": "Invalid market distance"}), 400

#     return jsonify({"ok": True, "message": "Form submitted successfully!"})

# @app.route('/api/submit-trends', methods=['POST'])
# def submit_trends():
#     return jsonify({"ok": True, "message": "Trends form submitted."})

# # ---------- Translation API ----------
# @app.route('/api/translate', methods=['POST'])
# def api_translate():
#     data = request.get_json(silent=True) or {}
#     text = data.get("text", "")
#     target = data.get("target", "en")
#     if not text.strip():
#         return jsonify({"ok": False, "message": "No text provided"}), 400
#     try:
#         translator = Translator()
#         translated = translator.translate(text, dest=target)
#         return jsonify({"ok": True, "translated_text": translated.text})
#     except Exception as e:
#         return jsonify({"ok": False, "message": str(e)}), 500

# if __name__ == '__main__':
#     app.run(debug=True)
