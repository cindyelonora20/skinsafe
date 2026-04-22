from flask import Flask
from flask_cors import CORS
import pandas as pd, joblib, os

# Otomatis deteksi: Colab (pakai APP_BASE env) atau Render (pakai path relatif)
BASE = os.environ.get('APP_BASE',
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def create_app():
    app = Flask(__name__,
        template_folder=os.path.join(BASE,'templates'),
        static_folder=os.path.join(BASE,'static'),
        static_url_path='/static')
    CORS(app)
    print(f'[SkinSafe] Loading dari: {BASE}')
    app.rf_model = joblib.load(os.path.join(BASE,'model','rf_model.pkl'))
    app.mlb      = joblib.load(os.path.join(BASE,'model','mlb_encoder.pkl'))
    app.ing_db   = pd.read_csv(os.path.join(BASE,'data','ingredients_8000_final.csv'))
    app.prod_db  = pd.read_csv(os.path.join(BASE,'data','products_10000_clean.csv'))
    app.ing_db['inci_name'] = app.ing_db['inci_name'].str.upper().str.strip()
    print(f'[SkinSafe] Ready: {len(app.ing_db)} bahan, {len(app.prod_db)} produk')
    from app.routes import bp
    app.register_blueprint(bp)
    return app
