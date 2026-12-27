# === Exceptions ===
class UserNotFound(Exception):
    """Пользователь не найден"""

    pass


class UserAlreadyExists(Exception):
    """Пользователь уже существует"""

    pass


class NeedIdOrUsername(Exception):
    """Нужен ID или Username"""
