from flask import Flask, request, jsonify, render_template_string
from flask_cors import CORS
import requests
from groq import Groq

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Replace with your actual API endpoint and key
YOUR_API_KEY = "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"

@app.route('/')
def index():
    # Read the HTML file
    with open('chatbot.html', 'r', encoding='utf-8') as f:
        html_content = f.read()
    return render_template_string(html_content)

@app.route('/api/chat', methods=['POST'])
def chat():
    try:
        # Get message from request
        data = request.get_json()
        user_message = data.get('message', '')
        
        if not user_message:
            return jsonify({'error': 'No message provided'}), 400
        
        client = Groq(api_key=YOUR_API_KEY)

        completion = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {
                    "role": "user",
                    "content": user_message
                }
            ],
            temperature=1,
            max_completion_tokens=8192,
            top_p=1,
            reasoning_effort="medium",
            stream=False
        )

        answer = completion.choices[0].message.content
        
        if answer:
            return jsonify({'response': answer})
        else:
            return jsonify({'error': f'API error: 400'}), 500
            
    except requests.exceptions.Timeout:
        return jsonify({'error': 'Request timed out'}), 504
    except requests.exceptions.RequestException as e:
        return jsonify({'error': f'Request failed: {str(e)}'}), 500
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'}), 500

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'healthy'}), 200

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
