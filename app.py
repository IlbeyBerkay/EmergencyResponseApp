import os
from flask import Flask
from extensions import db, socketio
from routes import api

def create_app():
    app = Flask(__name__)

    # Mac/Windows compatible pathing for SQLite
    basedir = os.path.abspath(os.path.dirname(__file__))
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'emergency.db')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SECRET_KEY'] = 'dev-key-123' # for later

    # Extensions
    db.init_app(app)
    socketio.init_app(app)

    # Registering the routes
    app.register_blueprint(api, url_prefix='/api')

    # Create the database file automatically
    with app.app_context():
        db.create_all()

    return app

if __name__ == '__main__':
    app = create_app()
    socketio.run(app, debug=True, port=5000)