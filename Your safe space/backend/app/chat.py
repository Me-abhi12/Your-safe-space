from flask import Blueprint, request, jsonify
import transformers # type: ignore
import logging
from functools import wraps
from .auth import login_required

chat_bp = Blueprint('chat', __name__)

# Initialize sentiment analyzer
try:
    sentiment_analyzer = transformers.pipeline(
        "sentiment-analysis",
        model="distilbert-base-uncased-finetuned-sst-2-english"
    )
    logging.info("Sentiment analysis model loaded successfully")
except Exception as e:
    logging.error(f"Error loading sentiment model: {e}")
    sentiment_analyzer = None

# Emergency keyword detection
EMERGENCY_KEYWORDS = {
    'suicide', 'suicidal', 'kill myself', 'end it all', 'want to die',
    'harm myself', 'self harm', 'not worth living'
}

# Resource recommendations based on sentiment
RESOURCE_MAP = {
    'POSITIVE': [
        {"type": "affirmation", "title": "Daily Affirmations", "url": "/affirmations.html"},
        {"type": "article", "title": "Maintaining Positive Mindset", "url": "/blog.html#positive"}
    ],
    'NEGATIVE': [
        {"type": "meditation", "title": "5-min Grounding Exercise", "url": "/meditation.html"},
        {"type": "article", "title": "Coping with Difficult Emotions", "url": "/blog.html#coping"},
        {"type": "tool", "title": "Mood Tracker", "url": "/mood.html"}
    ],
    'NEUTRAL': [
        {"type": "journal", "title": "Reflective Writing", "url": "/journal.html"},
        {"type": "meditation", "title": "Mindfulness Session", "url": "/meditation.html"}
    ]
}

def analyze_sentiment(text):
    """Analyze text sentiment with fallback"""
    if not sentiment_analyzer:
        return {'label': 'NEUTRAL', 'score': 0.5}
    
    try:
        result = sentiment_analyzer(text[:512])[0]  # Limit input length
        return result
    except Exception as e:
        logging.error(f"Sentiment analysis error: {e}")
        return {'label': 'NEUTRAL', 'score': 0.5}

def check_emergency(text):
    """Check for emergency keywords"""
    text_lower = text.lower()
    return any(keyword in text_lower for keyword in EMERGENCY_KEYWORDS)

def generate_response(sentiment, user_message):
    """Generate appropriate response based on sentiment"""
    
    # Emergency response
    if check_emergency(user_message):
        return {
            'reply': "I'm really concerned about what you're sharing. Please reach out to emergency services or a crisis helpline immediately. You can call 988 (Suicide & Crisis Lifeline) or text HOME to 741741. Your life is precious and there are people who want to help.",
            'emergency': True,
            'resources': [
                {"type": "emergency", "title": "988 Suicide & Crisis Lifeline", "url": "tel:988"},
                {"type": "emergency", "title": "Crisis Text Line", "url": "sms:741741"}
            ]
        }
    
    # Normal responses based on sentiment
    responses = {
        'POSITIVE': [
            "I'm glad to hear you're feeling positive! 🌟 Would you like to explore some affirmations or uplifting content?",
            "That's wonderful! Maintaining a positive mindset is great for mental health. Want to try a gratitude exercise?",
            "It's great that you're feeling good! How about some positive reinforcement activities?"
        ],
        'NEGATIVE': [
            "I'm sorry you're feeling this way. It's okay to not be okay. Would you like to try a calming exercise or read about coping strategies?",
            "That sounds really difficult. Remember that these feelings are temporary. Would a guided meditation help right now?",
            "I hear you. It's brave to acknowledge these feelings. Let me suggest some resources that might help."
        ],
        'NEUTRAL': [
            "Thanks for sharing. Would you like to explore some mindfulness exercises or journaling prompts?",
            "I understand. Sometimes just putting feelings into words can help. Want to try some reflective writing?",
            "Thanks for checking in. How about exploring some tools to understand your emotions better?"
        ]
    }
    
    sentiment_key = sentiment['label']
    response_options = responses.get(sentiment_key, responses['NEUTRAL'])
    reply = response_options[hash(user_message) % len(response_options)]
    
    return {
        'reply': reply,
        'emergency': False,
        'resources': RESOURCE_MAP.get(sentiment_key, RESOURCE_MAP['NEUTRAL'])
    }

@chat_bp.route('/chat', methods=['POST'])
@login_required
def chat():
    """Main chatbot endpoint"""
    try:
        data = request.get_json()
        user_message = data.get('message', '').strip()
        
        if not user_message:
            return jsonify({'error': 'Message is required'}), 400
        
        if len(user_message) > 1000:
            return jsonify({'error': 'Message too long'}), 400
        
        # Analyze sentiment
        sentiment_result = analyze_sentiment(user_message)
        
        # Generate response
        response_data = generate_response(sentiment_result, user_message)
        
        # Log interaction (sanitized)
        logging.info(f"Chat interaction - Sentiment: {sentiment_result['label']}, Length: {len(user_message)}")
        
        return jsonify({
            'reply': response_data['reply'],
            'sentiment': sentiment_result['label'],
            'confidence': float(sentiment_result['score']),
            'resources': response_data['resources'],
            'emergency': response_data['emergency']
        }), 200
        
    except Exception as e:
        logging.error(f"Chat endpoint error: {e}")
        return jsonify({
            'reply': "I'm having trouble processing that right now. Please try again or explore our resources directly.",
            'sentiment': 'NEUTRAL',
            'confidence': 0.0,
            'resources': RESOURCE_MAP['NEUTRAL'],
            'emergency': False
        }), 500