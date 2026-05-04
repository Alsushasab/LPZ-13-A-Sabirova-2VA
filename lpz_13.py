import re

# ========== ФУНКЦИИ ВАЛИДАЦИИ ==========

def validate_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if re.match(pattern, email):
        return True, "✅ Email корректный"
    return False, "❌ Неправильный email! Пример: name@mail.ru"

def validate_phone(phone):
    phone = phone.strip()
    patterns = [
        r'^\+7-\d{3}-\d{3}-\d{2}-\d{2}$',
        r'^\+7 \d{3} \d{3} \d{2} \d{2}$',
        r'^\+7\d{10}$',
        r'^8-\d{3}-\d{3}-\d{4}$',
        r'^8 \d{3} \d{3} \d{4}$',
        r'^8\d{10}$'
    ]
    for pattern in patterns:
        if re.match(pattern, phone):
            clean = re.sub(r'\D', '', phone)
            if clean.startswith('8'):
                clean = '+7' + clean[1:]
            elif clean.startswith('7'):
                clean = '+' + clean
            return True, "✅ Телефон корректный", clean
    return False, "❌ Неправильный телефон! Пример: +7-999-123-45-67", None

def validate_inn(inn):
    inn = inn.strip()
    if not inn.isdigit():
        return False, "❌ ИНН должен содержать только цифры!"
    if len(inn) == 10:
        return True, "✅ ИНН организации (10 цифр)"
    elif len(inn) == 12:
        return True, "✅ ИНН физ. лица (12 цифр)"
    return False, "❌ ИНН должен содержать 10 или 12 цифр!"

# Задание 1: Проверка паспорта
def validate_passport(passport):
    pattern = r'^\d{2} \d{2} \d{6}$'
    if re.match(pattern, passport.strip()):
        return True, "✅ Серия и номер паспорта корректны"
    return False, "❌ Неверный формат! Пример: 45 03 123456"

# ========== ФУНКЦИИ ПОИСКА ==========

def find_emails(text):
    pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    return re.findall(pattern, text)

def find_phones(text):
    pattern = r'\+7[- ]?\d{3}[- ]?\d{3}[- ]?\d{2}[- ]?\d{2}|8[- ]?\d{3}[- ]?\d{3}[- ]?\d{4}'
    return re.findall(pattern, text)

def find_dates(text):
    pattern = r'\d{2}[./]\d{2}[./]\d{4}'
    return re.findall(pattern, text)

def find_prices(text):
    pattern = r'\d+(?:[.,]\d+)?\s?(?:руб|₽|\$|€)'
    return re.findall(pattern, text)

def find_urls(text):
    pattern = r'https?://[a-zA-Z0-9./?=_-]+|www\.[a-zA-Z0-9./?=_-]+'
    return re.findall(pattern, text)

# Задание 2: Поиск IP-адресов
def find_ips(text):
    pattern = r'\b(?:\d{1,3}\.){3}\d{1,3}\b'
    found = re.findall(pattern, text)
    valid_ips = []
    for ip in found:
        if all(0 <= int(part) <= 255 for part in ip.split('.')):
            valid_ips.append(ip)
    return valid_ips

# Задание 3: Поиск хэштегов
def find_hashtags(text):
    pattern = r'#[a-zA-Zа-яА-Я0-9_]+'
    return re.findall(pattern, text)

# ========== ГЛАВНАЯ ПРОГРАММА ==========

def main():
    print("=" * 50)
    print("ПРОГРАММА ВАЛИДАЦИИ И ПОИСКА ДАННЫХ (+ ДОП. ЗАДАНИЯ)")
    print("=" * 50)
    
    while True:
        print("\nМеню:")
        print("1. Проверить email")
        print("2. Проверить телефон")
        print("3. Проверить ИНН")
        print("4. Проверить паспорт (доп)")
        print("5. Поиск данных в тексте (вкл. IP и хэштеги)")
        print("0. Выход")
        
        choice = input("\nВыберите действие: ")
        
        if choice == "0":
            print("До свидания!")
            break
        
        elif choice == "1":
            email = input("Введите email: ")
            _, msg = validate_email(email)
            print(msg)
        
        elif choice == "2":
            phone = input("Введите телефон: ")
            valid, msg, clean = validate_phone(phone)
            print(msg)
            if valid:
                print(f"Очищенный номер: {clean}")
        
        elif choice == "3":
            inn = input("Введите ИНН: ")
            _, msg = validate_inn(inn)
            print(msg)

        elif choice == "4":
            passport = input("Введите паспорт (45 03 123456): ")
            _, msg = validate_passport(passport)
            print(msg)
        
        elif choice == "5":
            print("\nВведите текст (Enter дважды для завершения):")
            lines = []
            while True:
                line = input()
                if line == "" and (not lines or lines[-1] == ""):
                    break
                lines.append(line)
            
            text = "\n".join(lines)
            
            print("\n" + "=" * 50)
            print("РЕЗУЛЬТАТЫ ПОИСКА:")
            print("=" * 50)
            
            # Сбор всех результатов
            results = {
                "📧 Email": find_emails(text),
                "📞 Телефоны": find_phones(text),
                "📅 Даты": find_dates(text),
                "💰 Цены": find_prices(text),
                "🔗 Ссылки": find_urls(text),
                "🌐 IP-адреса": find_ips(text),
                "🏷️ Хэштеги": find_hashtags(text)
            }
            
            found_any = False
            for label, found_items in results.items():
                if found_items:
                    print(f"{label}: {found_items}")
                    found_any = True
            
            if not found_any:
                print("Ничего не найдено")
        
        else:
            print("Неверный выбор!")

if __name__ == "__main__":
    main()