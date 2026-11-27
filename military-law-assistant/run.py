import os

from app import create_app

app = create_app()

if __name__ == '__main__':
    debug = os.getenv('FLASK_DEBUG', 'true').strip().lower() in {'1', 'true', 'yes', 'on'}
    host = os.getenv('HOST', '0.0.0.0').strip() or '0.0.0.0'
    port = int(os.getenv('PORT', '5000'))
    app.run(debug=debug, host=host, port=port, threaded=True)