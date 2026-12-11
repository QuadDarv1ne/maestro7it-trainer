"""Подсказки к задачам курса: короткие направления мысли, не готовый ответ.

Подсказка не пишет код за ученика, а называет нужную функцию, метод
или приём. Ключ — идентификатор задачи из ``content``.

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

from typing import Dict, Optional

HINTS: Dict[str, str] = {
    # ------------------------------------------------------------ урок 1
    "l01t1": 'Одна команда print с текстом в кавычках: print("Привет, Maestro!").',
    "l01t2": "Три отдельных вызова print — каждый выводит свою строку.",
    "l01t3": 'Строку можно умножать: print("*" * 5). Повторите три раза.',
    # ------------------------------------------------------------ урок 2
    "l02t1": "Обмен значений одной строкой: a, b = b, a.",
    "l02t2": 'Соберите f-строку: f"Меня зовут {name}, мне {age} лет".',
    "l02t3": "Периметр — 2 * (width + height), площадь — width * height.",
    # ------------------------------------------------------------ урок 3
    "l03t1": "Целочисленное деление: seconds // 60 — минуты, seconds % 60 — секунды.",
    "l03t2": "Каждому достанется n // k конфет, а остаток — это n % k.",
    "l03t3": "Квадрат — n ** 2, куб — n ** 3; каждый print выводит свою строку.",
    # ------------------------------------------------------------ урок 4
    "l04t1": "Длину строки считает len(text).",
    "l04t2": "Метод upper() переводит строку в верхний регистр.",
    "l04t3": "Умножение работает и со строками: word * 3.",
    # ------------------------------------------------------------ урок 5
    "l05t1": "Оберните каждый input() в int() и сложите.",
    "l05t2": "Среднее: (a + b) / 2 — здесь нужно обычное деление, не целочисленное.",
    "l05t3": "Возраст превратите в число через int(); вывод — f-строка с именем и возрастом + 1.",
    # ------------------------------------------------------------ урок 6
    "l06t1": "Чётность проверяет остаток: n % 2 == 0.",
    "l06t2": "Сравнение на равенство: if code == 777: ... else: ...",
    "l06t3": "Самое простое — max(a, b, c); классика — цепочка сравнений if/elif.",
    # ------------------------------------------------------------ урок 7
    "l07t1": "Идите сверху вниз: if score >= 85, затем elif score >= 70 и так далее.",
    "l07t2": "Условие високосности: (y % 4 == 0 and y % 100 != 0) or y % 400 == 0.",
    "l07t3": "Бесплатный вход: age < 6 or age >= 70 — не забудьте про or.",
    # ------------------------------------------------------------ урок 8
    "l08t1": 'while n > 0: печатайте n и уменьшайте счётчик (n -= 1), после цикла — "Старт!".',
    "l08t2": "Заведите переменную-сумму; читайте числа в цикле while, пока input не даст 0.",
    "l08t3": "Множитель: power = 1, в цикле печатайте и умножайте на 2, пока power <= n.",
    # ------------------------------------------------------------ урок 9
    "l09t1": "Сумма накапливается в цикле по range(1, n + 1) или через sum(range(...)).",
    "l09t2": 'for i in range(1, 11) плюс f-строка: f"{n} x {i} = {n * i}".',
    "l09t3": 'В строке i-й ступени символ # повторяется i раз: "#" * i.',
    # ----------------------------------------------------------- урок 10
    "l10t1": "Первый элемент — numbers[0], последний — numbers[-1].",
    "l10t2": "Количество — len(numbers), сумма — sum(numbers).",
    "l10t3": "Проверка принадлежности: if name in names:.",
    # ----------------------------------------------------------- урок 11
    "l11t1": 'Три вызова skills.append("...") по очереди.',
    "l11t2": "sorted(nums) — по возрастанию, sorted(nums, reverse=True) — по убыванию.",
    "l11t3": "nums.remove(3) убирает число, nums.append(99) добавляет в конец.",
    # ----------------------------------------------------------- урок 12
    "l12t1": "Срез с начала: numbers[:3].",
    "l12t2": "Срез с шагом: numbers[::2].",
    "l12t3": "Перевернуть строку можно срезом с отрицательным шагом: word[::-1].",
    # ----------------------------------------------------------- урок 13
    "l13t1": "Распаковка кортежа: x, y = point.",
    "l13t2": "Обмен через распаковку: a, b = b, a.",
    "l13t3": "min(temps) и max(temps) возвращают минимум и максимум.",
    # ----------------------------------------------------------- урок 14
    "l14t1": 'Проверьте if name in phones: и достаньте phones[name]; иначе — "Нет контакта".',
    "l14t2": 'Новый контакт — присваивание: phones["Гриша"] = "303".',
    "l14t3": "Количество — len(grades), лучший балл — max(grades.values()).",
    # ----------------------------------------------------------- урок 15
    "l15t1": "set(langs) убирает повторы, а len() считает уникальные.",
    "l15t2": "Пересечение множеств — first & second; отсортируйте sorted(...).",
    "l15t3": "Разница множеств — first - second; результат отсортируйте.",
    # ----------------------------------------------------------- урок 16
    "l16t1": 'Внутри функции верните f"Привет, {name}!" — именно return, не print.',
    "l16t2": "Одна строка: return width * height.",
    "l16t3": "Выражение n % 2 == 0 уже равно True или False — верните его.",
    # ----------------------------------------------------------- урок 17
    "l17t1": "Значение по умолчанию пишется прямо в параметре: def power(n, p=2), затем n ** p.",
    "l17t2": "Сначала проверьте пустой список (return 0), затем верните sum(grades) / len(grades).",
    "l17t3": "Храните текущий максимум в переменной и сравнивайте каждый элемент; пустой список — None.",
    # ----------------------------------------------------------- урок 18
    "l18t1": "sorted(words, key=len) сортирует по длине и сохраняет порядок равных.",
    "l18t2": "Генератор списка: [x ** 2 for x in nums].",
    "l18t3": "Генератор с условием: [w for w in words if len(w) > n].",
    # ----------------------------------------------------------- урок 19
    "l19t1": "Импортируйте math и верните math.sqrt(a ** 2 + b ** 2).",
    "l19t2": "Формула: math.pi * r ** 2.",
    "l19t3": "Сначала random.seed(seed), затем random.randint(1, 6) — порядок важен.",
    # ----------------------------------------------------------- урок 20
    "l20t1": "Оберните деление в try, а в except ZeroDivisionError верните None.",
    "l20t2": "try: return int(text) — except ValueError: return None.",
    "l20t3": "Перехватывайте IndexError при обращении items[index].",
    # ----------------------------------------------------------- урок 21
    "l21t1": 'Откройте файл в режиме "w", запишите каждую строку с "\\n", затем прочитайте файл заново и верните его содержимое.',
    "l21t2": "try: open и read — except FileNotFoundError: return None.",
    "l21t3": "Разбейте содержимое на строки и посчитайте те, где line.strip() непусто; нет файла — 0.",
    # ----------------------------------------------------------- урок 22
    "l22t1": 'В __init__ сохраните self.name = name; в bark верните f"Гав! Меня зовут {self.name}".',
    "l22t2": "В increment увеличьте self.value на 1 и верните его.",
    "l22t3": "area — width * height, perimeter — 2 * (width + height).",
    # ----------------------------------------------------------- урок 23
    "l23t1": "class Dog(Animal) наследует info(); переопределите только speak.",
    "l23t2": "В withdraw сравните amount <= self.balance: снимите деньги и верните True, иначе False.",
    "l23t3": 'Метод __str__ возвращает f"({self.x}, {self.y})".',
    # ----------------------------------------------------------- урок 24
    "l24t1": "text.lower().split(), затем counts.get(word, 0) + 1 для каждого слова.",
    "l24t2": "Собирайте в новый список и добавляйте только if item not in seen.",
    "l24t3": "Сначала проверьте делимость на 15, потом на 3, потом на 5 — порядок важен.",
    # ----------------------------------------------------------- урок 25
    "l25t1": "round(sum(grades) / len(grades), 1).",
    "l25t2": "Переберите journal.items() и храните лучшее имя и среднее в переменных.",
    "l25t3": 'Идите по sorted(journal) и добавляйте f"{name}: {avg}" с округлением до 1 знака.',
    # ----------------------------------------------------- урок 26 (SQL)
    "l26t1": 'sqlite3.connect(":memory:"), CREATE TABLE, INSERT через executemany с ?, commit, затем SELECT COUNT(*).',
    "l26t2": "SELECT grade ... WHERE name = ?; fetchone() вернёт кортеж или None.",
    "l26t3": 'WHERE name LIKE ? с шаблоном letter + "%" и ORDER BY name; имена — первый столбец каждой строки.',
    "l26t4": "SELECT grade FROM students GROUP BY grade ORDER BY COUNT(*) DESC, grade ASC LIMIT 1 — частота в ORDER BY, а меньшая оценка при равенстве даст ASC.",
    "l26t5": "SUM(grade) по пустой таблице даёт NULL (None в Python) — этот случай верните как 0.",
    "l26t6": 'SELECT COUNT(*) FROM students WHERE name LIKE ? с шаблоном letter + "%".',
    # ----------------------------------------------------- урок 27 (SQL)
    "l27t1": "SELECT name FROM students ORDER BY grade DESC LIMIT ? — и соберите первые столбцы строк.",
    "l27t2": "AVG(grade) по пустой таблице даёт NULL (None в Python) — этот случай верните как 0.",
    "l27t3": "SELECT COUNT(*) FROM students WHERE grade >= ?.",
    "l27t4": "Один запрос вернёт оба значения сразу: SELECT MIN(grade), MAX(grade) FROM students — они придут кортежем.",
    "l27t5": "SELECT DISTINCT grade FROM students ORDER BY grade DESC — DISTINCT уберёт дубликаты, ORDER BY задаст порядок.",
    "l27t6": "Посчитайте строки с WHERE grade > (SELECT AVG(grade) FROM students) — подзапрос сравнит каждую оценку со средней.",
    # ----------------------------------------------------- урок 28 (SQL)
    "l28t1": "UPDATE students SET grade = grade + ? WHERE name = ?, потом SELECT grade ORDER BY id.",
    "l28t2": "DELETE FROM students WHERE grade < ?, затем SELECT name ORDER BY id.",
    "l28t3": "UPDATE ... SET grade = ? WHERE name = ?, а список пар даст SELECT name, grade ORDER BY id.",
    "l28t4": "UPDATE без WHERE меняет все строки: SET grade = MIN(grade + ?, 5) — SQL-функция MIN вернёт меньшее из двух значений.",
    "l28t5": "UPDATE students SET name = ? WHERE name = ? — если старого имени нет, ни одна строка не изменится.",
    "l28t6": 'Соберите плейсхолдеры: ",".join("?" for _ in names), затем DELETE FROM students WHERE name IN (...) и передайте names параметром.',
    # ----------------------------------------------- урок 29 (алгоритмы)
    "l29t1": "Переберите enumerate(items) и сразу возвращайте индекс при совпадении; после цикла — -1.",
    "l29t2": "Держите low и high, mid = (low + high) // 2: равенство — return mid, середина меньше — low = mid + 1, иначе high = mid - 1.",
    "l29t3": "while low < high: если items[mid] < target, то low = mid + 1, иначе high = mid; в конце верните low.",
    "l29t4": "При items[mid] == target запомните answer = mid и продолжите вправо (low = mid + 1): правее могут быть ещё копии.",
    # ----------------------------------------------- урок 30 (алгоритмы)
    "l30t1": "result = list(nums); двойной цикл по соседям: если левый больше — обменяйте местами.",
    "l30t2": "На каждом шаге ищите индекс минимального элемента в остатке и обменяйте его с result[i].",
    "l30t3": "Два курсора i и j: добавляйте меньший из a[i], b[j] и сдвигайте его курсор; хвосты добавьте extend-ом.",
    "l30t4": "Для каждого result[i] храните current, сдвигайте большие элементы вправо (while j > 0 and result[j - 1] > current) и вставляйте current на место j.",
    # ----------------------------------------------- урок 31 (алгоритмы)
    "l31t1": "Базовый случай: if n <= 1: return 1; шаг: return n * factorial(n - 1).",
    "l31t2": "Базовый случай: if n < 2: return n; шаг: сумма fibonacci(n - 1) и fibonacci(n - 2).",
    "l31t3": "if exp == 0: return 1; half = quick_pow(base, exp // 2); чётная степень — half * half, нечётная — half * half * base.",
    "l31t4": "База: if n < 10: return n; шаг: digit_sum(n // 10) + n % 10 — остальное число плюс последняя цифра.",
    "l31t5": "База: len(text) <= 1 — True; крайние символы не равны — False, иначе рекурсия на text[1:-1].",
    # ----------------------------------------------- урок 32 (сети)
    "l32t1": 'split("."), проверьте len(parts) == 4, каждый part.isdigit() и int(part) <= 255; любое нарушение — None.',
    "l32t2": "isinstance(port, bool) или не int — False; иначе 1 <= port <= 65535.",
    "l32t3": 'ip = socket.gethostbyname(host) в try/except socket.gaierror: return None; loopback — ip.startswith("127.").',
    "l32t4": 'Списковое включение: "ECHO: " + message.upper() для каждого message.',
    # ----------------------------------------------- урок 33 (HTTP)
    "l33t1": 'if not params: return base; for key in sorted(params): pairs.append(str(key) + "=" + quote(str(params[key]))); base + "?" + "&".join(pairs).',
    "l33t2": 'for pair in query.split("&"): if "=" not in pair: continue; key, value = pair.split("=", 1); result[key] = unquote(value).',
    "l33t3": 'Цепочка if 200 <= code < 300: "ok"; 300–399: "redirect"; 400–499: "client_error"; 500–599: "server_error"; иначе "unknown".',
    "l33t4": 'if ":" not in line: continue; name, value = line.split(":", 1); headers[name.strip().lower()] = value.strip().',
    # ----------------------------------------------- урок 34 (ОС)
    "l34t1": 'filename = name + "." + ext; folder непуст — (Path(folder) / filename).as_posix(), иначе Path(filename).as_posix().',
    "l34t2": "value = env.get(name); None — вернуть default, иначе value.lower().",
    "l34t3": 'format_day: datetime(year, month, day).strftime("%Y-%m-%d"); parse_day: strptime(text, "%Y-%m-%d") в try/except ValueError -> None, вернуть (parsed.year, parsed.month, parsed.day).',
    "l34t4": "start = time.perf_counter(); action(); elapsed = (time.perf_counter() - start) * 1000; return elapsed < limit_ms.",
    # --------------------------------------- урок 35 (JSON: основы)
    "l35t1": "json.dumps(data) — разделители и порядок по умолчанию; пустые словарь/список дадут '{}' и '[]'.",
    "l35t2": "try: return json.loads(text) — except ValueError: return None (JSONDecodeError — наследник ValueError).",
    "l35t3": "json.dumps(data, indent=2, ensure_ascii=False) — отступы в 2 пробела и настоящие буквы.",
    "l35t4": "return json.loads(json.dumps(data)) == data — упаковали и распаковали, сравнили.",
    # --------------------------------------- урок 36 (JSON: практика)
    "l36t1": "for record in records: if key in record: result[record[key]] = record — повторяющиеся ключи сами перезапишутся последней записью.",
    "l36t2": "Списковое включение с условием: [record[key] for record in records if key in record].",
    "l36t3": "try: data = json.loads(text) except ValueError: return 0.0; scores = data.get('scores', []); пусто — 0.0, иначе round(sum(scores) / len(scores), 2).",
    "l36t4": 'save_config: open("w") + json.dump(settings, f, indent=2, ensure_ascii=False), затем open("r") + json.load(f); load_config: try/except (FileNotFoundError, ValueError) -> None.',
    # --------------------------------------- урок 37 (CSV)
    "l37t1": '",".join(str(cell) for cell in cells) + "\\n" — join сам вставит запятые.',
    "l37t2": '[cell.strip() for cell in line.split(",")] — split по запятой, пробелы убрать.',
    "l37t3": "record = dict(zip(header, row)), затем for name in header: record.setdefault(name, None) — недостающие ключи получат None.",
    "l37t4": "value.strip() пуст — continue; try: total += float(value) except ValueError: continue; вернуть total.",
    # --------------------------------------- урок 38 (декораторы)
    "l38t1": "Обёртка увеличивает wrapper.calls += 1 и возвращает func(*args, **kwargs); не забудьте wrapper.calls = 0 перед return wrapper.",
    "l38t2": "result = func(...); if isinstance(result, str): return result.upper() — иначе вернуть result как есть.",
    "l38t3": 'wrapper.log = [] заранее; в обёртке entry = func.__name__ + ": " + ", ".join(str(a) for a in args), append и вернуть результат func.',
    "l38t4": "wrapper.cache = {}; ключ — кортеж args: если args not in wrapper.cache — вычислить и сохранить; вернуть из кеша.",
    # --------------------------------------- урок 39 (генераторы)
    "l39t1": "while n >= 1: yield n; n -= 1 — генератор заканчивается, когда цикл кончился.",
    "l39t2": "a, b = 1, 1; while True: yield a; a, b = b, a + b — бесконечный генератор; обёртка first_fibs через itertools.islice.",
    "l39t3": "for item in items: if item % 2 == 0: yield item — yield внутри цикла делает функцию генератором.",
    "l39t4": "if size < 1: return; for start in range(0, len(items), size): yield items[start:start + size].",
    # --------------------------------------- урок 40 (контекст-менеджеры)
    "l40t1": "__enter__: count += 1, return self; __exit__: count -= 1, return False. nested_counts: рекурсия с with counter внутри — на каждом уровне append(counter.count).",
    "l40t2": "add возвращает False при not self.active; __enter__ ставит active = True, __exit__ — False и items = []. collect_two вернёт [inside, collector.add(b)] после блока.",
    "l40t3": "try: yield except Exception: pass под @contextmanager. safe_divide: with suppress_errors(): return a / b; после блока return 'ошибка'.",
    "l40t4": "json.loads в try/except ValueError; sorted(scores, reverse=True)[:3]; пусто или битый JSON — 'Топ-3: -', иначе 'Топ-3: ' + ', '.join(str(s) ...).",
    # ----------------------------------------------------------- урок 41
    "l41t1": "Словарь списков: journal.setdefault(name, []).append(grade) в цикле по records.",
    "l41t2": "Множество имён с grade >= min_grade, затем return sorted(names).",
    "l41t3": "Строки f'{name},{grade}', join через '\\n' и добавьте '\\n' в конце, если список не пуст.",
    "l41t4": (
        "Пустой список — None. totals и counts по имени (или один словарь списков "
        "оценок). Лидер: max среднего; при равенстве имя раньше в алфавите — "
        "удобно min(names, key=lambda n: (-среднее, n))."
    ),
    "l41t5": (
        "if not text or not text.strip(): return []. for line in text.splitlines(): "
        "if not line.strip(): continue. name, t = line.split(',', 1); (name, int(t)). "
        "Обратно к export_grades: одна запятая на строку."
    ),
    "l42t1": "Если total <= 0 или used < 0 — None, иначе round(used * 100 / total).",
    "l42t2": "Вне 0…100 — None; < 20 idle, < 80 normal, иначе busy.",
    "l42t3": "Сумма по модулю 256: total = (total + item) % 256, сравните с checksum.",
    "l42t4": "not up — вернуть 'down', иначе f'up {speed_mbps} Mbit/s'.",
    "l42t5": "Сложите второй элемент каждой пары; пустой список даёт 0.",
    "l42t6": (
        "sorted(readings) сортирует по имени (первый элемент пары). "
        "Список comprehension с f'{name}={value}', join(', '); [] → ''."
    ),
    "l42t7": (
        "Сначала отклоните cpu или mem вне 0…100 (None). Иначе: если хотя бы "
        "один ≥90 — critical; иначе если ≥70 — warn; иначе ok. 69 и 69 — ещё ok."
    ),
    "l42t8": (
        "percent is None или вне 0…100, либо width < 1 → None. "
        "filled = max(0, min(width, round(percent * width / 100))). "
        "Склейка '[' + '#' * filled + '-' * (width - filled) + f'] {percent}%'. "
        "В подписи справа — тот же percent, что передали."
    ),
    "l42t9": (
        "Для n < 0 или None → None. Цикл по Б/КБ/МБ/ГБ/ТБ делит на "
        "1024, пока значение ≥1024 и единица не ТБ."
    ),
    "l42t10": "При total ≤ 0, used < 0 или used > total → None; percent округлите и примените пороги 70/90.",
    "l42t11": "Ниже -273.15 → None; меньше 40 cool, меньше 80 warm, иначе hot.",
    "l42t12": "Вне 0…100 → None; charging — ternary 'charging'/'battery', затем f'{state} {percent}%'.",
    "l42t13": "Отрицательное или None → None; d=seconds//86400, h=(seconds%86400)//3600, m=(seconds%3600)//60.",
    "l42t14": "split('.') даст части; len == 4, each.isdigit(), а число через int должно быть ≤255.",
    "l42t15": "Проверка total ≤ 0, free < 0 или free > total; иначе round(free*100/total).",
    "l42t16": "str(text or '') и длина >=8; первые 8 символов разбейте на text[0:4], text[4:6], text[6:8].",
    "l42t17": "active=sum(1 for _name, connected in devices if connected); total=len(devices).",
}


def hint_for(task_id: str) -> Optional[str]:
    """Подсказка по идентификатору задачи (или None, если её нет)."""
    return HINTS.get(task_id)


__all__ = ["HINTS", "hint_for"]
