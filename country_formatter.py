from colorama import Fore, Style, init

# Инициализация colorama (нужна для Windows, чтобы цвета работали корректно)
init(autoreset=True)

def display_country_info(country_data):
    """
    Принимает словарь с данными о стране и выводит их в консоль 
    с цветовым форматированием.
    """
    
    # Безопасное извлечение данных (используем .get, чтобы avoid ошибок, если поля нет)
    name = country_data.get('name', {})
    common_name = name.get('common', 'Неизвестно')
    official_name = name.get('official', 'Нет данных')
    
    capital_list = country_data.get('capital', ['Нет данных'])
    capital = capital_list[0] if capital_list else 'Нет данных'

    region = country_data.get('region', 'Нет данных')
    subregion = country_data.get('subregion', '-')
    
    population = country_data.get('population', 0)
    area = country_data.get('area', 0.0)
    
    # Обработка валют
    currencies_data = country_data.get('currencies', {})
    currencies = []
    if currencies_data:
        for code, info in currencies_data.items():
            symbol = info.get('symbol', '')
            name_curr = info.get('name', '')
            currencies.append(f"{name_curr} ({symbol})")
    currencies_str = ", ".join(currencies) if currencies else "Нет данных"
    
    # Обработка языков
    languages_data = country_data.get('languages', {})
    languages = ", ".join(languages_data.values()) if languages_data else "Нет данных"
    
    maps = country_data.get('maps', {}).get('googleMaps', 'Нет ссылки')

    # --- Форматированный вывод ---
    
    # Заголовок
    print("\n" + "=" * 50)
    print(f"{Fore.CYAN}{Style.BRIGHT}СТРАНА: {common_name}{Style.RESET_ALL}")
    print("=" * 50 + "\n")

    # Блок общей информации
    print(f"{Fore.YELLOW}Основное название:{Style.RESET_ALL} {official_name}")
    print(f"{Fore.YELLOW}Столица:{Style.RESET_ALL} {capital}")
    print(f"{Fore.YELLOW}Регион:{Style.RESET_ALL} {region}")
    print(f"{Fore.YELLOW}Субрегион:{Style.RESET_ALL} {subregion}\n")

    # Блок статистики
    print(f"{Fore.GREEN}Население:{Style.RESET_ALL} {population:,} чел.") # :&nbsp; добавляет разделители разрядов
    print(f"{Fore.GREEN}Площадь:{Style.RESET_ALL} {area:,} кв. км.\n")

    # Блок культуры
    print(f"{Fore.MAGENTA}Валюта:{Style.RESET_ALL} {currencies_str}")
    print(f"{Fore.MAGENTA}Языки:{Style.RESET_ALL} {languages}\n")
    
    # Ссылки
    print(f"{Fore.BLUE}Карта (Google Maps):{Style.RESET_ALL} {maps}")
    print("-" * 50 + "\n")