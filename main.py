import json
from http_client import get
# Импортируем нашу новую функцию для красивого вывода
from country_formatter import display_country_info

def print_dog():
    """Получает ссылку на случайную собаку."""
    url = "https://dog.ceo/api/breeds/image/random"
    print("\n--- Запрос случайной собаки ---")
    response = get(url)
    
    # Добавляем isinstance(response, dict). Это говорит IDE: "Только если это словарь, идем дальше".
    if isinstance(response, dict) and 'message' in response:
        print(f"Ссылка на изображение: {response['message']}")
    else:
        print("Не удалось получить данные о собаке.")

def get_country_info(country):
    """Получает информацию о стране и выводит её красиво."""
    url = f"https://restcountries.com/v3.1/name/{country}"
    print(f"\n--- Поиск информации о стране: {country} ---")
    
    response = get(url)
    
    if response:
        # API возвращает список стран, берем первую
        country_data = response[0]
        
        # ВМЕСТО json.dumps используем наш новый форматтер
        display_country_info(country_data)
        
    else:
        print("Страна не найдена или произошла ошибка.")

def manual_get_request():
    """Выполняет GET запрос к URL, введенному пользователем."""
    url = input("\nВведите полный URL (включая http:// или https://): ")
    print(f"--- Выполнение GET запроса к {url} ---")
    
    response = get(url)
    
    if response:
        print("Ответ сервера:")
        if isinstance(response, (dict, list)):
            print(json.dumps(response, indent=4, ensure_ascii=False))
        else:
            print(response)

def main():
    """Главная функция с циклом меню."""
    while True:
        print("\n" + "="*40)
        print(" МЕНЮ ТЕСТИРОВАНИЯ HTTP ЗАПРОСОВ")
        print("="*40)
        print("1 — GET по произвольному URL")
        print("2 — Поиск информации о стране")
        print("3 — Случайная собака")
        print("0 — Выход")
        
        choice = input("Выберите пункт меню: ")

        if choice == '1':
            manual_get_request()
        elif choice == '2':
            country_name = input("Введите название страны (на английском, например, Germany): ")
            get_country_info(country_name)
        elif choice == '3':
            print_dog()
        elif choice == '0':
            print("Завершение работы.")
            break
        else:
            print("Некорректный ввод, попробуйте снова.")

if __name__ == "__main__":
    main()