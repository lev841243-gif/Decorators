import os
import requests
from bs4 import BeautifulSoup
from datetime import datetime


# Копируем декоратор сюда
def logger_path(path):
    """Декоратор с параметром пути к файлу (копия из main.py)"""

    def __logger(old_function):
        def new_function(*args, **kwargs):
            call_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            func_name = old_function.__name__

            # Выполняем оригинальную функцию
            result = old_function(*args, **kwargs)

            # Логируем вызов и результат
            with open(path, 'a', encoding='utf-8') as f:
                f.write(f"{call_time} - функция: {func_name}\n")
                f.write(f"    аргументы: {args}, {kwargs}\n")
                f.write(f"    результат: {result}\n")
                f.write("-" * 50 + "\n")

            return result

        return new_function

    return __logger


# Конец копии декоратора


# Применяем логгер к скраперу
@logger_path('habr_scraper.log')
def fetch_habr_articles():
    """Основная функция скрапера с логированием"""
    KEYWORDS = ['дизайн', 'фото', 'web', 'python']

    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        'Accept-Language': 'ru-RU,ru;q=0.9'
    }

    print("Загружаем страницу Habr...")
    response = requests.get('https://habr.com/ru/articles/', headers=headers)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, 'html.parser')

    # Ищем статьи
    articles = soup.find_all('article', class_='tm-articles-list__item')
    if not articles:
        articles = soup.find_all('div', class_='tm-article-snippet')
    if not articles:
        articles = soup.find_all('article')

    print(f"Найдено статей: {len(articles)}")

    found_count = 0

    for article in articles:
        # Извлекаем данные
        title_tag = article.find('h2') or article.find('h3') or article.find('a', class_='tm-title__link')
        if not title_tag:
            continue

        title = title_tag.text.strip()

        # Ссылка
        link_tag = title_tag.find('a') if title_tag.name != 'a' else title_tag
        if not link_tag or 'href' not in link_tag.attrs:
            continue

        link = link_tag['href']
        if link.startswith('/'):
            link = 'https://habr.com' + link

        # Дата
        time_tag = article.find('time')
        date = time_tag['title'] if time_tag and time_tag.has_attr('title') else ''
        if not date and time_tag:
            date = time_tag.text.strip()

        # Текст превью
        preview = article.find('div', class_='article-formatted-body')
        if not preview:
            preview = article.find('div', class_='tm-article-body')
        if not preview:
            preview = article

        preview_text = preview.text.lower()

        # Проверяем ключевые слова
        if any(keyword in preview_text for keyword in KEYWORDS):
            found_count += 1
            print(f'{date} – {title} – {link}')

    result = {
        'total_articles': len(articles),
        'found_articles': found_count,
        'status': 'success'
    }

    print(f"\nИтоги: найдено {found_count} статей из {len(articles)} по ключевым словам")
    return result


if __name__ == '__main__':
    # Очищаем предыдущий лог-файл
    if os.path.exists('habr_scraper.log'):
        os.remove('habr_scraper.log')

    print("=" * 60)
    print("Задание 3: Применение логгера к скраперу Habr")
    print("=" * 60)

    # Запускаем скрапер
    result = fetch_habr_articles()

    print("\n" + "=" * 60)
    print(f"Создан лог-файл: habr_scraper.log")
    print(f"Все вызовы функций записаны в лог")
    print("=" * 60)