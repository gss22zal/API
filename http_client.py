import requests

def get(url, params=None, timeout=10):
    """
    Выполняет GET-запрос по указанному URL.
    Возвращает JSON-ответ или None в случае ошибки.
    """
    try:
        response = requests.get(url, params=params, timeout=timeout)
        
        # Базовая проверка статуса
        if response.status_code == 200:
            # Пытаемся вернуть JSON, если это возможно
            try:
                return response.json()
            except ValueError:
                # Если ответ не JSON, возвращаем текст
                return response.text
        else:
            print(f"Ошибка HTTP: Статус код {response.status_code}")
            return None
            
    except requests.exceptions.RequestException as e:
        print(f"Ошибка сети: {e}")
        return None

def post(url, data=None, json=None, timeout=10):
    """
    Выполняет POST-запрос по указанному URL.
    Возвращает JSON-ответ или None в случае ошибки.
    """
    try:
        response = requests.post(url, data=data, json=json, timeout=timeout)
        
        # Базовая проверка статуса (считаем 200 и 201 успешными)
        if response.status_code in (200, 201):
            try:
                return response.json()
            except ValueError:
                return response.text
        else:
            print(f"Ошибка HTTP: Статус код {response.status_code}")
            return None
            
    except requests.exceptions.RequestException as e:
        print(f"Ошибка сети: {e}")
        return None