# Импорт load_dotenv.
from dotenv import load_dotenv 

# Импорт библиотеки для работы с окружением.
import os  

# Загрузка переменных из .env
load_dotenv()

def print_author():
# Читаем переменную AUTHOR из окружения
    author = os.getenv('AUTHOR')
    
    # Если переменной нет, можно вывести заглушку (опционально)
    if author is None:
        author = "Неизвестный автор"
    print(f"Автор проекта: {author}") 
    
# Вызываем функцию для проверки
if __name__ == "__main__":
    print_author()