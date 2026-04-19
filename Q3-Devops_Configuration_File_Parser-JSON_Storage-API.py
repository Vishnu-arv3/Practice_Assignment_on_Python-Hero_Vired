import configparser
import json
from flask import Flask, jsonify

app = Flask(__name__)

def parse_config(file_path):
    """
    Reads config file and returns dictionary.
    """

    config = configparser.ConfigParser()

    try:
        config.read(file_path)

        data = {}

        for section in config.sections():
            data[section] = {}
            for key, value in config.items(section):
                data[section][key] = value

        return data

    except Exception as e:
        print(f"❌ Error reading config file: {e}")
        return None


def save_to_json(data, filename="config.json"):
    """
    Saves dictionary data to JSON file.
    """

    try:
        with open(filename, "w") as f:
            json.dump(data, f, indent=4)
        print("✅ Data saved to JSON file")
    except Exception as e:
        print(f"❌ Error saving JSON: {e}")


# Load and store config at startup
config_data = parse_config("config.ini")

if config_data:
    save_to_json(config_data)


# 🔹 API Endpoint (GET request)
@app.route("/config", methods=["GET"])
def get_config():
    if config_data:
        return jsonify(config_data)
    else:
        return jsonify({"error": "No data found"}), 500


if __name__ == "__main__":
    app.run(debug=True)