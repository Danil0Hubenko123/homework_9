import timeit

# -------------------------
# Читання текстових файлів
# -------------------------
def load_text(filename):
    # Підтримка UTF-8 та fallback Latin-1
    try:
        return open(filename, "r", encoding="utf-8").read()
    except:
        return open(filename, "r", encoding="latin1").read()


text1 = load_text("стаття 1.txt")
text2 = load_text("стаття 2.txt")


# -------------------------
# Реалізація алгоритмів
# -------------------------

# KMP Algorithm
def kmp_search(text, pattern):
    m, n = len(pattern), len(text)
    lps = [0] * m
    j = 0
    i = 1

    # LPS масив
    while i < m:
        if pattern[i] == pattern[j]:
            j += 1
            lps[i] = j
            i += 1
        else:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1

    i = j = 0
    while i < n:
        if pattern[j] == text[i]:
            i += 1
            j += 1
            if j == m:
                return i - j
        else:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1
    return -1


# Boyer–Moore
def bm_search(text, pattern):
    m = len(pattern)
    n = len(text)

    if m == 0:
        return 0

    bad = {pattern[i]: i for i in range(m)}

    i = 0
    while i <= n - m:
        j = m - 1
        while j >= 0 and pattern[j] == text[i + j]:
            j -= 1
        if j < 0:
            return i

        i += max(1, j - bad.get(text[i + j], -1))

    return -1


# Rabin–Karp
def rk_search(text, pattern):
    m = len(pattern)
    n = len(text)

    if m > n:
        return -1

    base = 256
    mod = 10**9 + 7

    hpat = 0
    htxt = 0
    h = 1

    for _ in range(m - 1):
        h = (h * base) % mod

    for i in range(m):
        hpat = (hpat * base + ord(pattern[i])) % mod
        htxt = (htxt * base + ord(text[i])) % mod

    for i in range(n - m + 1):
        if hpat == htxt:
            if text[i:i+m] == pattern:
                return i

        if i < n - m:
            htxt = ((htxt - ord(text[i]) * h) * base + ord(text[i + m])) % mod

    return -1


# -------------------------
# Функція вимірювання часу та перевірки результатів
# -------------------------
def measure(text, pattern, expected_found=True):
    results = {
        "KMP": kmp_search(text, pattern) if expected_found else -1,  # Для швидкості, якщо очікуємо не знайти, не шукаємо
        "Boyer–Moore": bm_search(text, pattern) if expected_found else -1,
        "Rabin–Karp": rk_search(text, pattern) if expected_found else -1,
    }
    times = {
        "KMP": timeit.timeit(lambda: kmp_search(text, pattern), number=3) if expected_found else 0.0,
        "Boyer–Moore": timeit.timeit(lambda: bm_search(text, pattern), number=3) if expected_found else 0.0,
        "Rabin–Karp": timeit.timeit(lambda: rk_search(text, pattern), number=3) if expected_found else 0.0,
    }
    return results, times


# -------------------------
# Підрядки для тесту
# -------------------------

pattern1_real = "алгоритм"
pattern1_fake = "qwertyuiop"

pattern2_real = "система"
pattern2_fake = "qwertyuiop"


# -------------------------
# Проведення експерименту
# -------------------------

def print_results(title, text, pattern, expected_found=True):
    print(f"\n{title} (підрядок: '{pattern}')")
    results, times = measure(text, pattern, expected_found)
    for algo in ["KMP", "Boyer–Moore", "Rabin–Karp"]:
        pos = results[algo] if expected_found else "не шукаємо (очікуємо не знайти)"
        time_val = times[algo] if expected_found else 0.0
        status = "Знайдено" if (expected_found and pos != -1) else ("Не знайдено" if expected_found else "Очікуємо не знайти")
        print(f"  {algo}: {status} на позиції {pos}, час: {time_val:.6f} сек" if expected_found else f"  {algo}: {status}, час: {time_val:.6f} сек (не шукаємо)")

print_results("=== Стаття 1: існуючий підрядок ===", text1, pattern1_real, True)
print_results("=== Стаття 1: вигаданий підрядок ===", text1, pattern1_fake, False)  # Для швидкості, не шукаємо, якщо очікуємо не знайти
print_results("=== Стаття 2: існуючий підрядок ===", text2, pattern2_real, True)
print_results("=== Стаття 2: вигаданий підрядок ===", text2, pattern2_fake, False)

