# Лабораторна робота №4. Обробка рядків та регулярні вирази
# Варіант: 13
# ПІБ: Юзков Дмитро Олександрович, група КН-25-2

import re
from collections import Counter


# Базові операції з рядками
def find_substring(text, substring):
    """Повертає індекс першого входження підрядка або -1."""
    return text.find(substring)


def replace_substring(text, old, new):
    """Замінює підрядок у тексті."""
    return text.replace(old, new)


def split_text(text, delimiter=' '):
    """Розділяє текст за роздільником."""
    return text.split(delimiter)


def format_string_f(name, age):
    """Форматує рядок через f-string."""
    return f"Мене звати {name} і мені {age} років."


def format_string_method(name, age):
    """Форматує рядок через метод .format()."""
    return "Мене звати {} і мені {} років.".format(name, age)


# Регулярні вирази
def extract_emails(text):
    """Витягує email адреси з тексту."""
    return re.findall(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b', text)


def validate_phone_number(number):
    """Перевіряє український номер у форматі +380xxxxxxxxx."""
    return bool(re.fullmatch(r'\+380\d{9}', number))


def extract_hashtags(text):
    """Витягує хештеги з тексту."""
    return re.findall(r'#\w+', text)


def extract_mentions(text):
    """Витягує згадування користувачів (@user)."""
    return re.findall(r'@\w+', text)


# Аналіз тексту
def count_words(text):
    """Рахує слова в тексті."""
    return len(re.findall(r'\w+', text))


def count_sentences(text):
    """Рахує речення в тексті."""
    return len(re.findall(r'[.!?]+(?:\s|$)', text))


def word_frequency(text):
    """Рахує частоту слів і повертає Counter."""
    return Counter(re.findall(r'\w+', text.lower()))


def analyze_text(text):
    """Робить комплексний аналіз тексту."""
    return {
        'word_count': count_words(text),
        'sentence_count': count_sentences(text),
        'word_frequency': word_frequency(text).most_common(5),
        'emails': extract_emails(text),
        'hashtags': extract_hashtags(text),
        'mentions': extract_mentions(text),
    }


def format_analysis_results(results):
    """Форматує результати аналізу для виведення."""
    lines = ["Результати аналізу тексту:", "",
             f"Кількість слів: {results['word_count']}",
             f"Кількість речень: {results['sentence_count']}", "",
             "Топ-5 найчастіших слів:"]
    lines += [f"  {word}: {count}" for word, count in results['word_frequency']]
    lines += ["",
              f"Email адреси: {', '.join(results['emails']) or 'не знайдено'}",
              f"Хештеги: {', '.join(results['hashtags']) or 'не знайдено'}",
              f"Згадування: {', '.join(results['mentions']) or 'не знайдено'}"]
    return "\n".join(lines)


# Дані за варіантом
def extract_variant_data(text, variant_pattern):
    """Знаходить усі збіги патерну в тексті."""
    return re.findall(variant_pattern, text)


def extract_crypto_names(text):
    """Витягує назви крипто-валют, наприклад NTCoin."""
    return extract_variant_data(text, r'\b[A-Z]{2,}[A-Za-z]*Coin\b')


def extract_temperatures(text):
    """Витягує температуру в градусах Цельсія."""
    return [float(t) for t in extract_variant_data(text, r'([+-]?\d+(?:\.\d+)?)\s*°C')]


def extract_humidity(text):
    """Витягує вологість у відсотках."""
    return [float(h) for h in extract_variant_data(text, r'вологість\s+(\d+(?:\.\d+)?)\s*%')]


def extract_wind_speed(text):
    """Витягує швидкість вітру і переводить її в м/с."""
    result = []
    for value, unit in extract_variant_data(text, r'вітер\s+(\d+(?:\.\d+)?)\s*(м/с|км/год)'):
        result.append(round(float(value) / 3.6, 1) if unit == 'км/год' else float(value))
    return result


def format_weather_report(text):
    """Формує підсумок за погодними даними."""
    temps = extract_temperatures(text)
    humidity = extract_humidity(text)
    wind = extract_wind_speed(text)
    return "\n".join([
        f"Температури: {temps}",
        f"Мінімум, максимум: {min(temps)}°C, {max(temps)}°C",
        f"Вологість, %: {humidity} (середня {sum(humidity) / len(humidity):.1f})",
        f"Вітер, м/с: {wind} (середній {sum(wind) / len(wind):.1f})",
    ])


# Головна частина
def read_file_content(filepath):
    """Читає вміст файлу."""
    try:
        with open(filepath, 'r', encoding='utf-8') as file:
            return file.read()
    except FileNotFoundError:
        print(f"Помилка: файл не знайдено за шляхом {filepath}")
        return None


def main():
    print("Ласкаво просимо до аналізатора тексту!")
    text_to_analyze = read_file_content('src/data/neoterra_text.txt')
    weather_text = read_file_content('src/data/weather_report.txt')
    if not text_to_analyze or not weather_text:
        return

    while True:
        try:
            print("\nОберіть опцію:")
            print("1. Аналіз тексту 'NeoTerra 3000'")
            print("2. Валідація телефонного номера")
            print("3. Вилучення назви крипто-валюти")
            print("4. Обробка погодних даних")
            print("5. Вихід")
            choice = input("Ваш вибір: ")

            if choice == '1':
                print(format_analysis_results(analyze_text(text_to_analyze)))
            elif choice == '2':
                phone = input("Введіть номер телефону для валідації: ")
                print("Номер телефону валідний." if validate_phone_number(phone)
                      else "Номер телефону невалідний.")
            elif choice == '3':
                names = extract_crypto_names(text_to_analyze)
                print(f"Знайдені крипто-валюти: {', '.join(names) or 'не знайдено'}")
            elif choice == '4':
                print(format_weather_report(weather_text))
            elif choice == '5':
                print("Дякуємо за використання аналізатора!")
                break
            else:
                print("Невірний вибір. Спробуйте ще раз.")
        except (KeyboardInterrupt, EOFError):
            break
        except Exception as e:
            print(f"Виникла помилка: {e}")


if __name__ == '__main__':
    main()
