import os

from flask import Blueprint, request, jsonify, session
import firebase_admin  # pyright: ignore[reportMissingImports]

import functools

auth_bp = Blueprint('auth', __name__)

# Initialize Firebase
try:
    if os.path.exists(os.environ.get('FIREBASE_CREDENTIALS_PATH', '')):
        cred = firebase_admin.credentials.Certificate(os.environ['FIREBASE_CREDENTIALS_PATH'])
        firebase_admin.initialize_app(cred)
    else:
        print("Warning: Firebase credentials not found. Auth will be mocked for development.")
except Exception as e:
    print(f"Firebase initialization error: {e}")

def login_required(f):
    @functools.wraps(f)
    def decorated_function(*args, **kwargs):
        # Check session or Firebase token
        firebase_token = request.headers.get('Authorization', '').replace('Bearer ', '')
        user_session = session.get('user_id')
        
        if not user_session and not firebase_token:
            return jsonify({'error': 'Authentication required'}), 401
            
        # Validate Firebase token
        if firebase_token:
            try:
                decoded_token = firebase_admin.auth.verify_id_token(firebase_token)
                request.user_id = decoded_token['uid']
            except Exception as e:
                return jsonify({'error': 'Invalid token'}), 401
        else:
            request.user_id = user_session
            
        return f(*args, **kwargs)
    return decorated_function

@auth_bp.route('/login', methods=['POST'])
def login():
    try:
        data = request.get_json()
        email = data.get('email', '').strip()
        password = data.get('password', '').strip()
        
        if not email or not password:
            return jsonify({'error': 'Email and password required'}), 400
        
        # Firebase authentication
        # In production, this would be handled by Firebase Auth SDK on frontend
        # This endpoint validates the Firebase token
        firebase_token = data.get('token')
        if not firebase_token:
            return jsonify({'error': 'Firebase token required'}), 400
            
        decoded_token = firebase_admin.auth.verify_id_token(firebase_token)
        user_id = decoded_token['uid']
        
        # Create session
        session['user_id'] = user_id
        session.modified = True
        
        return jsonify({
            'message': 'Login successful',
            'user': {
                'uid': user_id,
                'email': decoded_token.get('email', '')
            }
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 401

@auth_bp.route('/logout', methods=['POST'])
@login_required
def logout():
    try:
        session.clear()
        return jsonify({'message': 'Logout successful'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@auth_bp.route('/signup', methods=['POST'])
def signup():
    try:
        data = request.get_json()
        email = data.get('email', '').strip()
        password = data.get('password', '').strip()
        
        if not email or not password:
            return jsonify({'error': 'Email and password required'}), 400
        
        if len(password) < 6:
            return jsonify({'error': 'Password must be at least 6 characters'}), 400
        
        # Create user in Firebase
        user = firebase_admin.auth.create_user(
            email=email,
            password=password,
            email_verified=False
        )
        
        return jsonify({
            'message': 'User created successfully',
            'user': {
                'uid': user.uid,
                'email': user.email
            }
        }), 201
        
    except Exception as e:
        return jsonify({'error': str(e)}), 400