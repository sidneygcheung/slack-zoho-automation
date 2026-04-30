from flask import Flask
from flask_cors import CORS
from crm_bot import crm_bp
from desk_bot import desk_bp

app = Flask(__name__)
CORS(app)

# Register feature modules
app.register_blueprint(crm_bp)
app.register_blueprint(desk_bp)

if __name__ == "__main__":
    app.run(port=5000, debug=True)
