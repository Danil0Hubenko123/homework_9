class HashTable:
    def __init__(self, capacity=10):
        self.capacity = capacity
        self.buckets = [[] for _ in range(self.capacity)]

    def _hash(self, key):
        return hash(key) % self.capacity

    def insert(self, key, value):
        index = self._hash(key)
        bucket = self.buckets[index]
        
        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return
        
        bucket.append((key, value))

    def get(self, key):
        index = self._hash(key)
        bucket = self.buckets[index]
        
        for k, v in bucket:
            if k == key:
                return v
        
        # Оновлений текст помилки
        raise KeyError(f"Ключ '{key}' (тварина) не знайдено")

    def delete(self, key):
        index = self._hash(key)
        bucket = self.buckets[index]
        
        for i, (k, v) in enumerate(bucket):
            if k == key:
                del bucket[i] 
                return
        
        # Оновлений текст помилки
        raise KeyError(f"Ключ '{key}' (тварина) не знайдено для видалення")

# --- Приклад використання ---
hash_table = HashTable(capacity=5)

# Вставка (Ключ = Назва тварини, Значення = Характеристика)
hash_table.insert("Лев", "Хижак")
hash_table.insert("Слон", "Травоїдна тварина")
hash_table.insert("Дельфін", "Морський ссавець")
hash_table.insert("Орел", "Хижий птах")
hash_table.insert("Панда", "Всеїдна (переважно бамбук)")

print("Після вставки 'Лев', 'Слон', 'Дельфін', 'Орел', 'Панда':")

# Отримання
print(f"Характеристика 'Слон': {hash_table.get('Слон')}")
print(f"Характеристика 'Панда': {hash_table.get('Панда')}")

# Оновлення значення
hash_table.insert("Панда", "Вразливий вид")
print(f"Оновлена характеристика 'Панда': {hash_table.get('Панда')}")

# Видалення
print("\nВидалення 'Дельфін'...")
hash_table.delete("Дельфін")

# Перевірка після видалення
try:
    hash_table.get("Дельфін")
except KeyError as e:
    print(e) 

print("\nВидалення 'Лев'...")
hash_table.delete("Лев")

# Спроба видалити неіснуючий ключ
try:
    hash_table.delete("Жирафа")
except KeyError as e:
    print(e)
    
    