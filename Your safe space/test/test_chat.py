import json
import app as app_
from unittest.mock import patch, MagicMock

@bytes.fixture
def client():
    app = app_.create_app()
    app.config['TESTING'] = True
    
    with app.test_client() as client:
        with app.app_context():
            yield client

def test_chat_endpoint_success(client):
    """Test successful chat interaction"""
    with patch('app.chat.sentiment_analyzer') as mock_analyzer:
        mock_analyzer.return_value = [{'label': 'NEGATIVE', 'score': 0.95}]
        
        # Mock authentication by setting session
        with client.session_transaction() as sess:
            sess['user_id'] = 'test-user-123'
        
        response = client.post('/api/chat', 
            json={'message': 'I am feeling anxious today'}
        )
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert 'reply' in data
        assert 'sentiment' in data
        assert 'resources' in data

def test_chat_empty_message(client):
    """Test chat with empty message"""
    with client.session_transaction() as sess:
        sess['user_id'] = 'test-user-123'
    
    response = client.post('/api/chat', 
        json={'message': ''}
    )
    assert response.status_code == 400

def test_chat_emergency_keywords(client):
    """Test emergency keyword detection"""
    with patch('app.chat.sentiment_analyzer') as mock_analyzer:
        mock_analyzer.return_value = [{'label': 'NEGATIVE', 'score': 0.95}]
        
        with client.session_transaction() as sess:
            sess['user_id'] = 'test-user-123'
        
        response = client.post('/api/chat', 
            json={'message': 'I want to kill myself'}
        )
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['emergency'] == True
        assert '988' in data['reply']

def test_sentiment_analysis_fallback(client):
    """Test fallback when sentiment analysis fails"""
    with patch('app.chat.sentiment_analyzer', side_effect=Exception("Model error")):
        with client.session_transaction() as sess:
            sess['user_id'] = 'test-user-123'
        
        response = client.post('/api/chat', 
            json={'message': 'test message'}
        )
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['sentiment'] == 'NEUTRAL'