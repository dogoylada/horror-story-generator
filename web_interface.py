from flask import Flask, jsonify
import json
import random
import os

app = Flask(__name__)

class WebStoryGenerator:
    def __init__(self, data_file="stories.json"):
        self.data_file = data_file
        self.stories = self.load_stories()
    
    def load_stories(self):
        try:
            with open(self.data_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            print(f"Ошибка загрузки историй: {e}")
            return []
    
    def get_random_story(self):
        if self.stories:
            return random.choice(self.stories)
        return {"title": "Ошибка", "story": "Истории не загружены"}

generator = WebStoryGenerator()

# Простая HTML страница
html_page = """
<!DOCTYPE html>
<html>
<head>
    <title>🔮 Генератор Страшных Историй</title>
    <style>
        body { 
            font-family: Arial, sans-serif; 
            max-width: 800px; 
            margin: 0 auto; 
            padding: 20px; 
            background: #1a1a1a; 
            color: white; 
        }
        .container { 
            background: #2d2d2d; 
            padding: 30px; 
            border-radius: 15px; 
            box-shadow: 0 4px 15px rgba(0,0,0,0.3);
        }
        h1 { 
            color: #ff4444; 
            text-align: center; 
            text-shadow: 0 0 10px #ff0000;
        }
        .story { 
            background: #3d3d3d; 
            padding: 20px; 
            margin: 20px 0; 
            border-left: 5px solid #ff4444;
            border-radius: 5px;
        }
        button { 
            background: #ff4444; 
            color: white; 
            padding: 12px 25px; 
            border: none; 
            border-radius: 8px; 
            cursor: pointer;
            font-size: 16px;
            display: block;
            margin: 20px auto;
        }
        button:hover { 
            background: #ff6666; 
            transform: scale(1.05);
        }
        .count { 
            text-align: center; 
            color: #888;
            margin-top: 20px;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>🔮 Генератор Страшных Историй</h1>
        <div id="story-container">
            <div class="story">
                <h2>Добро пожаловать!</h2>
                <p>Нажмите кнопку ниже, чтобы получить случайную страшную историю...</p>
            </div>
        </div>
        <button onclick="getNewStory()">🎃 Получить страшную историю!</button>
        <div class="count" id="count">Загружено историй: ...</div>
    </div>

    <script>
        function getNewStory() {
            fetch('/api/random')
                .then(response => response.json())
                .then(data => {
                    document.getElementById('story-container').innerHTML = 
                        `<div class="story">
                            <h2>${data.title}</h2>
                            <p>${data.story}</p>
                         </div>`;
                });
        }
        
        // Загружаем количество историй при запуске
        fetch('/api/count')
            .then(response => response.json())
            .then(data => {
                document.getElementById('count').textContent = 
                    `Загружено историй: ${data.count}`;
            });
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    return html_page

@app.route('/api/random')
def api_random():
    story = generator.get_random_story()
    return jsonify(story)

@app.route('/api/count')
def api_count():
    return jsonify({'count': len(generator.stories)})

@app.route('/api/stories')
def api_stories():
    return jsonify({'stories': generator.stories})

if __name__ == '__main__':
    print("🌐 Запуск веб-сервера...")
    print("📖 Откройте в браузере: http://localhost:5000")
    print("⏹️  Для остановки нажмите Ctrl+C")
    app.run(host='0.0.0.0', port=5000, debug=True)