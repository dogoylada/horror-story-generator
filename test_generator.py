import os
import json
import tempfile

# Простой тест без сложных импортов
def run_tests():
    print("🧪 Запуск тестов генератора историй...")
    
    # Тест 1: Проверка создания временного файла
    print("1. Тест создания JSON файла...")
    test_data = [{"title": "Тест", "story": "Тестовая история"}]
    
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
        json.dump(test_data, f)
        temp_file = f.name
    
    try:
        # Читка файла обратно
        with open(temp_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        assert len(data) == 1, "Файл должен содержать 1 историю"
        assert data[0]['title'] == 'Тест', "Название истории должно быть 'Тест'"
        print("✅ Тест 1 пройден!")
        
    except Exception as e:
        print(f"❌ Ошибка в тесте 1: {e}")
    finally:
        os.unlink(temp_file)
    
    # Тест 2: Проверка основного файла историй
    print("2. Тест основного файла stories.json...")
    try:
        with open('stories.json', 'r', encoding='utf-8') as f:
            stories = json.load(f)
        
        assert len(stories) > 0, "Файл историй не должен быть пустым"
        assert 'title' in stories[0], "У истории должен быть заголовок"
        assert 'story' in stories[0], "У истории должен быть текст"
        print("✅ Тест 2 пройден!")
        
    except Exception as e:
        print(f"❌ Ошибка в тесте 2: {e}")
    
    # Тест 3: Проверка случайного выбора
    print("3. Тест случайного выбора...")
    try:
        with open('stories.json', 'r', encoding='utf-8') as f:
            stories = json.load(f)
        
        import random
        random_story = random.choice(stories)
        assert random_story is not None, "Случайная история не должна быть None"
        print("✅ Тест 3 пройден!")
        
    except Exception as e:
        print(f"❌ Ошибка в тесте 3: {e}")
    
    print("\n🎉 Все тесты завершены!")

if __name__ == "__main__":
    run_tests()