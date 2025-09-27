import json
import random
import argparse
import os
from datetime import datetime

class HorrorStoryGenerator:
    def __init__(self, data_file="stories.json"):
        self.data_file = data_file
        self.stories = []
        self.load_stories()
    
    def load_stories(self):
        try:
            if not os.path.exists(self.data_file):
                print(f"Ошибка: Файл {self.data_file} не найден.")
                return False
            
            with open(self.data_file, "r", encoding="utf-8") as file:
                self.stories = json.load(file)
            
            if not self.stories:
                print("Ошибка: Файл историй пуст.")
                return False
            
            print(f"Загружено историй: {len(self.stories)}")
            return True
            
        except json.JSONDecodeError as e:
            print(f"Ошибка чтения JSON: {e}")
            return False
        except Exception as e:
            print(f"Неожиданная ошибка: {e}")
            return False
    
    def get_random_story(self):
        if not self.stories:
            return None
        return random.choice(self.stories)
    
    def display_story(self, story):
        if not story:
            return False
        
        print("\n" + "="*50)
        print(f"🎃 {story.get('title', 'Без названия')} 🎃")
        print("="*50)
        print(story.get('story', 'Текст истории отсутствует'))
        print("="*50)
        return True
    
    def get_stories_count(self):
        return len(self.stories)

def main():
    parser = argparse.ArgumentParser(description="Генератор страшных историй")
    parser.add_argument("-c", "--count", type=int, default=1, help="Количество историй")
    parser.add_argument("-i", "--interactive", action="store_true", help="Интерактивный режим")
    args = parser.parse_args()
    
    generator = HorrorStoryGenerator("stories.json")
    
    if generator.get_stories_count() == 0:
        print("Не удалось загрузить истории!")
        return
    
    if args.interactive:
        print("\n🔮 Генератор Страшных Историй! 🔮")
        print("Нажми Enter для новой истории, 'q' для выхода")
        
        while True:
            user_input = input("\n>>> ").strip().lower()
            if user_input in ['q', 'quit', 'exit']:
                print("Спокойной ночи! 👻")
                break
            story = generator.get_random_story()
            if story:
                generator.display_story(story)
    else:
        print(f"\n🦇 Случайная страшная история:")
        for i in range(args.count):
            story = generator.get_random_story()
            if story:
                generator.display_story(story)

if __name__ == "__main__":
    main()