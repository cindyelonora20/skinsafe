import sys, os
BASE = os.path.dirname(os.path.abspath(__file__))
os.environ.setdefault('APP_BASE', BASE)
sys.path.insert(0, BASE)
from app import create_app
app = create_app()
if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False, use_reloader=False)
