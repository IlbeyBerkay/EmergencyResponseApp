from flask import Blueprint, request, jsonify
from models import db, User, Emergency


api = Blueprint('api', __name__)

@api.route('/register', methods=['POST'])
def register_user():
    # Hirad: Skeleton | Berkay: Logic
    return jsonify({"message": "User registered"}), 201

@api.route('/emergency/trigger', methods=['POST'])
def trigger_emergency():
    # Hirad: Skeleton | Berkay: Logic + Socket broadcast
    return jsonify({"message": "Emergency triggered"}), 200

@api.route('/contacts', methods=['GET', 'POST'])
def handle_contacts():
    return jsonify({"message": "Contacts fetched/added"}), 200