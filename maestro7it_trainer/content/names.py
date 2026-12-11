"""Имена учеников в формулировках и примерах курса."""

STUDENT_NAMES: tuple[str, ...] = (
    "Аня",
    "Борис",
    "Вера",
    "Оля",
    "Коля",
    "Гриша",
    "Даша",
    "Соня",
    "Влад",
    "Илья",
)

# Имена, которые не подменяем (животные, авторские заглушки вне курса).
FIXED_NAMES: frozenset[str] = frozenset({"Рекс", "Джек"})

# Устаревшие имена в старом контенте → каноническое имя из STUDENT_NAMES (без коллизий).
LEGACY_ALIASES: dict[str, str] = {
    "Максим": "Влад",
    "Макс": "Коля",
    "Анна": "Аня",
    "Аркадий": "Гриша",
    "Ольга": "Оля",
    "Оксана": "Соня",
    "Юлия": "Даша",
    "Миша": "Илья",
}

LEGACY_NAMES: tuple[str, ...] = tuple(LEGACY_ALIASES.keys())
NAME_POOL: tuple[str, ...] = STUDENT_NAMES

# Параллельные пулы для переводов (тот же порядок слотов, что STUDENT_NAMES).
STUDENT_NAMES_EN: tuple[str, ...] = (
    "Anna",
    "Boris",
    "Vera",
    "Olya",
    "Kolya",
    "Grisha",
    "Dasha",
    "Sonya",
    "Vlad",
    "Ilya",
)

LEGACY_ALIASES_EN: dict[str, str] = {
    "Max": "Vlad",
    "Maxim": "Vlad",
    "Ann": "Anna",
    "Peter": "Boris",
    "Olga": "Olya",
    "Julia": "Dasha",
    "Mike": "Ilya",
    "Misha": "Ilya",
    "Arkady": "Grisha",
    "Arcadius": "Grisha",
    "Oksana": "Sonya",
}

STUDENT_NAMES_ZH: tuple[str, ...] = (
    "安雅",
    "鲍里斯",
    "薇拉",
    "奥莉",
    "科利亚",
    "格里沙",
    "达莎",
    "索妮娅",
    "弗拉德",
    "伊利亚",
)

LEGACY_ALIASES_ZH: dict[str, str] = {
    "马克斯": "弗拉德",
    "马克西姆": "弗拉德",
    "安娜": "安雅",
    "安德烈": "格里沙",
    "奥莉加": "奥莉",
    "尤利亚": "达莎",
    "米沙": "伊利亚",
}

RU_TO_EN: dict[str, str] = dict(zip(STUDENT_NAMES, STUDENT_NAMES_EN))
RU_TO_ZH: dict[str, str] = dict(zip(STUDENT_NAMES, STUDENT_NAMES_ZH))
