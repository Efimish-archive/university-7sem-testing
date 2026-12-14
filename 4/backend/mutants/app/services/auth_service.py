"""Бизнес-логика аутентификации (FR-01, FR-02, FR-06)."""
from app.core.security import hash_password, verify_password
from app.db.memory import InMemoryStore
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute


class EmailAlreadyExistsError(Exception):
    """Пользователь с таким email уже зарегистрирован (FR-01 -> 400)."""


class InvalidCredentialsError(Exception):
    """Неверный email или пароль (FR-02 -> 401)."""
mutants_x_register_user__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_register_user__mutmut)
def register_user(store: InMemoryStore, email: str, password: str) -> dict:
    """Регистрация пользователя: email уникален, пароль сохраняется bcrypt-хешем."""
    if store.get_user_by_email(email) is not None:
        raise EmailAlreadyExistsError("Email already exists")
    user = {
        "id": store.next_user_id(),
        "email": email,
        "password": hash_password(password),
    }
    return store.add_user(user)


def x_register_user__mutmut_orig(store: InMemoryStore, email: str, password: str) -> dict:
    """Регистрация пользователя: email уникален, пароль сохраняется bcrypt-хешем."""
    if store.get_user_by_email(email) is not None:
        raise EmailAlreadyExistsError("Email already exists")
    user = {
        "id": store.next_user_id(),
        "email": email,
        "password": hash_password(password),
    }
    return store.add_user(user)


def x_register_user__mutmut_1(store: InMemoryStore, email: str, password: str) -> dict:
    """Регистрация пользователя: email уникален, пароль сохраняется bcrypt-хешем."""
    if store.get_user_by_email(None) is not None:
        raise EmailAlreadyExistsError("Email already exists")
    user = {
        "id": store.next_user_id(),
        "email": email,
        "password": hash_password(password),
    }
    return store.add_user(user)


def x_register_user__mutmut_2(store: InMemoryStore, email: str, password: str) -> dict:
    """Регистрация пользователя: email уникален, пароль сохраняется bcrypt-хешем."""
    if store.get_user_by_email(email) is None:
        raise EmailAlreadyExistsError("Email already exists")
    user = {
        "id": store.next_user_id(),
        "email": email,
        "password": hash_password(password),
    }
    return store.add_user(user)


def x_register_user__mutmut_3(store: InMemoryStore, email: str, password: str) -> dict:
    """Регистрация пользователя: email уникален, пароль сохраняется bcrypt-хешем."""
    if store.get_user_by_email(email) is not None:
        raise EmailAlreadyExistsError(None)
    user = {
        "id": store.next_user_id(),
        "email": email,
        "password": hash_password(password),
    }
    return store.add_user(user)


def x_register_user__mutmut_4(store: InMemoryStore, email: str, password: str) -> dict:
    """Регистрация пользователя: email уникален, пароль сохраняется bcrypt-хешем."""
    if store.get_user_by_email(email) is not None:
        raise EmailAlreadyExistsError("XXEmail already existsXX")
    user = {
        "id": store.next_user_id(),
        "email": email,
        "password": hash_password(password),
    }
    return store.add_user(user)


def x_register_user__mutmut_5(store: InMemoryStore, email: str, password: str) -> dict:
    """Регистрация пользователя: email уникален, пароль сохраняется bcrypt-хешем."""
    if store.get_user_by_email(email) is not None:
        raise EmailAlreadyExistsError("email already exists")
    user = {
        "id": store.next_user_id(),
        "email": email,
        "password": hash_password(password),
    }
    return store.add_user(user)


def x_register_user__mutmut_6(store: InMemoryStore, email: str, password: str) -> dict:
    """Регистрация пользователя: email уникален, пароль сохраняется bcrypt-хешем."""
    if store.get_user_by_email(email) is not None:
        raise EmailAlreadyExistsError("EMAIL ALREADY EXISTS")
    user = {
        "id": store.next_user_id(),
        "email": email,
        "password": hash_password(password),
    }
    return store.add_user(user)


def x_register_user__mutmut_7(store: InMemoryStore, email: str, password: str) -> dict:
    """Регистрация пользователя: email уникален, пароль сохраняется bcrypt-хешем."""
    if store.get_user_by_email(email) is not None:
        raise EmailAlreadyExistsError("Email already exists")
    user = None
    return store.add_user(user)


def x_register_user__mutmut_8(store: InMemoryStore, email: str, password: str) -> dict:
    """Регистрация пользователя: email уникален, пароль сохраняется bcrypt-хешем."""
    if store.get_user_by_email(email) is not None:
        raise EmailAlreadyExistsError("Email already exists")
    user = {
        "XXidXX": store.next_user_id(),
        "email": email,
        "password": hash_password(password),
    }
    return store.add_user(user)


def x_register_user__mutmut_9(store: InMemoryStore, email: str, password: str) -> dict:
    """Регистрация пользователя: email уникален, пароль сохраняется bcrypt-хешем."""
    if store.get_user_by_email(email) is not None:
        raise EmailAlreadyExistsError("Email already exists")
    user = {
        "ID": store.next_user_id(),
        "email": email,
        "password": hash_password(password),
    }
    return store.add_user(user)


def x_register_user__mutmut_10(store: InMemoryStore, email: str, password: str) -> dict:
    """Регистрация пользователя: email уникален, пароль сохраняется bcrypt-хешем."""
    if store.get_user_by_email(email) is not None:
        raise EmailAlreadyExistsError("Email already exists")
    user = {
        "id": store.next_user_id(),
        "XXemailXX": email,
        "password": hash_password(password),
    }
    return store.add_user(user)


def x_register_user__mutmut_11(store: InMemoryStore, email: str, password: str) -> dict:
    """Регистрация пользователя: email уникален, пароль сохраняется bcrypt-хешем."""
    if store.get_user_by_email(email) is not None:
        raise EmailAlreadyExistsError("Email already exists")
    user = {
        "id": store.next_user_id(),
        "EMAIL": email,
        "password": hash_password(password),
    }
    return store.add_user(user)


def x_register_user__mutmut_12(store: InMemoryStore, email: str, password: str) -> dict:
    """Регистрация пользователя: email уникален, пароль сохраняется bcrypt-хешем."""
    if store.get_user_by_email(email) is not None:
        raise EmailAlreadyExistsError("Email already exists")
    user = {
        "id": store.next_user_id(),
        "email": email,
        "XXpasswordXX": hash_password(password),
    }
    return store.add_user(user)


def x_register_user__mutmut_13(store: InMemoryStore, email: str, password: str) -> dict:
    """Регистрация пользователя: email уникален, пароль сохраняется bcrypt-хешем."""
    if store.get_user_by_email(email) is not None:
        raise EmailAlreadyExistsError("Email already exists")
    user = {
        "id": store.next_user_id(),
        "email": email,
        "PASSWORD": hash_password(password),
    }
    return store.add_user(user)


def x_register_user__mutmut_14(store: InMemoryStore, email: str, password: str) -> dict:
    """Регистрация пользователя: email уникален, пароль сохраняется bcrypt-хешем."""
    if store.get_user_by_email(email) is not None:
        raise EmailAlreadyExistsError("Email already exists")
    user = {
        "id": store.next_user_id(),
        "email": email,
        "password": hash_password(None),
    }
    return store.add_user(user)


def x_register_user__mutmut_15(store: InMemoryStore, email: str, password: str) -> dict:
    """Регистрация пользователя: email уникален, пароль сохраняется bcrypt-хешем."""
    if store.get_user_by_email(email) is not None:
        raise EmailAlreadyExistsError("Email already exists")
    user = {
        "id": store.next_user_id(),
        "email": email,
        "password": hash_password(password),
    }
    return store.add_user(None)

mutants_x_register_user__mutmut['_mutmut_orig'] = x_register_user__mutmut_orig # type: ignore # mutmut generated
mutants_x_register_user__mutmut['x_register_user__mutmut_1'] = x_register_user__mutmut_1 # type: ignore # mutmut generated
mutants_x_register_user__mutmut['x_register_user__mutmut_2'] = x_register_user__mutmut_2 # type: ignore # mutmut generated
mutants_x_register_user__mutmut['x_register_user__mutmut_3'] = x_register_user__mutmut_3 # type: ignore # mutmut generated
mutants_x_register_user__mutmut['x_register_user__mutmut_4'] = x_register_user__mutmut_4 # type: ignore # mutmut generated
mutants_x_register_user__mutmut['x_register_user__mutmut_5'] = x_register_user__mutmut_5 # type: ignore # mutmut generated
mutants_x_register_user__mutmut['x_register_user__mutmut_6'] = x_register_user__mutmut_6 # type: ignore # mutmut generated
mutants_x_register_user__mutmut['x_register_user__mutmut_7'] = x_register_user__mutmut_7 # type: ignore # mutmut generated
mutants_x_register_user__mutmut['x_register_user__mutmut_8'] = x_register_user__mutmut_8 # type: ignore # mutmut generated
mutants_x_register_user__mutmut['x_register_user__mutmut_9'] = x_register_user__mutmut_9 # type: ignore # mutmut generated
mutants_x_register_user__mutmut['x_register_user__mutmut_10'] = x_register_user__mutmut_10 # type: ignore # mutmut generated
mutants_x_register_user__mutmut['x_register_user__mutmut_11'] = x_register_user__mutmut_11 # type: ignore # mutmut generated
mutants_x_register_user__mutmut['x_register_user__mutmut_12'] = x_register_user__mutmut_12 # type: ignore # mutmut generated
mutants_x_register_user__mutmut['x_register_user__mutmut_13'] = x_register_user__mutmut_13 # type: ignore # mutmut generated
mutants_x_register_user__mutmut['x_register_user__mutmut_14'] = x_register_user__mutmut_14 # type: ignore # mutmut generated
mutants_x_register_user__mutmut['x_register_user__mutmut_15'] = x_register_user__mutmut_15 # type: ignore # mutmut generated
mutants_x_authenticate_user__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_authenticate_user__mutmut)
def authenticate_user(store: InMemoryStore, email: str, password: str) -> dict:
    """Проверка учетных данных. При успехе возвращает пользователя."""
    user = store.get_user_by_email(email)
    if user is None or not verify_password(password, user["password"]):
        raise InvalidCredentialsError("Invalid email or password")
    return user


def x_authenticate_user__mutmut_orig(store: InMemoryStore, email: str, password: str) -> dict:
    """Проверка учетных данных. При успехе возвращает пользователя."""
    user = store.get_user_by_email(email)
    if user is None or not verify_password(password, user["password"]):
        raise InvalidCredentialsError("Invalid email or password")
    return user


def x_authenticate_user__mutmut_1(store: InMemoryStore, email: str, password: str) -> dict:
    """Проверка учетных данных. При успехе возвращает пользователя."""
    user = None
    if user is None or not verify_password(password, user["password"]):
        raise InvalidCredentialsError("Invalid email or password")
    return user


def x_authenticate_user__mutmut_2(store: InMemoryStore, email: str, password: str) -> dict:
    """Проверка учетных данных. При успехе возвращает пользователя."""
    user = store.get_user_by_email(None)
    if user is None or not verify_password(password, user["password"]):
        raise InvalidCredentialsError("Invalid email or password")
    return user


def x_authenticate_user__mutmut_3(store: InMemoryStore, email: str, password: str) -> dict:
    """Проверка учетных данных. При успехе возвращает пользователя."""
    user = store.get_user_by_email(email)
    if user is None and not verify_password(password, user["password"]):
        raise InvalidCredentialsError("Invalid email or password")
    return user


def x_authenticate_user__mutmut_4(store: InMemoryStore, email: str, password: str) -> dict:
    """Проверка учетных данных. При успехе возвращает пользователя."""
    user = store.get_user_by_email(email)
    if user is not None or not verify_password(password, user["password"]):
        raise InvalidCredentialsError("Invalid email or password")
    return user


def x_authenticate_user__mutmut_5(store: InMemoryStore, email: str, password: str) -> dict:
    """Проверка учетных данных. При успехе возвращает пользователя."""
    user = store.get_user_by_email(email)
    if user is None or verify_password(password, user["password"]):
        raise InvalidCredentialsError("Invalid email or password")
    return user


def x_authenticate_user__mutmut_6(store: InMemoryStore, email: str, password: str) -> dict:
    """Проверка учетных данных. При успехе возвращает пользователя."""
    user = store.get_user_by_email(email)
    if user is None or not verify_password(None, user["password"]):
        raise InvalidCredentialsError("Invalid email or password")
    return user


def x_authenticate_user__mutmut_7(store: InMemoryStore, email: str, password: str) -> dict:
    """Проверка учетных данных. При успехе возвращает пользователя."""
    user = store.get_user_by_email(email)
    if user is None or not verify_password(password, None):
        raise InvalidCredentialsError("Invalid email or password")
    return user


def x_authenticate_user__mutmut_8(store: InMemoryStore, email: str, password: str) -> dict:
    """Проверка учетных данных. При успехе возвращает пользователя."""
    user = store.get_user_by_email(email)
    if user is None or not verify_password(user["password"]):
        raise InvalidCredentialsError("Invalid email or password")
    return user


def x_authenticate_user__mutmut_9(store: InMemoryStore, email: str, password: str) -> dict:
    """Проверка учетных данных. При успехе возвращает пользователя."""
    user = store.get_user_by_email(email)
    if user is None or not verify_password(password, ):
        raise InvalidCredentialsError("Invalid email or password")
    return user


def x_authenticate_user__mutmut_10(store: InMemoryStore, email: str, password: str) -> dict:
    """Проверка учетных данных. При успехе возвращает пользователя."""
    user = store.get_user_by_email(email)
    if user is None or not verify_password(password, user["XXpasswordXX"]):
        raise InvalidCredentialsError("Invalid email or password")
    return user


def x_authenticate_user__mutmut_11(store: InMemoryStore, email: str, password: str) -> dict:
    """Проверка учетных данных. При успехе возвращает пользователя."""
    user = store.get_user_by_email(email)
    if user is None or not verify_password(password, user["PASSWORD"]):
        raise InvalidCredentialsError("Invalid email or password")
    return user


def x_authenticate_user__mutmut_12(store: InMemoryStore, email: str, password: str) -> dict:
    """Проверка учетных данных. При успехе возвращает пользователя."""
    user = store.get_user_by_email(email)
    if user is None or not verify_password(password, user["password"]):
        raise InvalidCredentialsError(None)
    return user


def x_authenticate_user__mutmut_13(store: InMemoryStore, email: str, password: str) -> dict:
    """Проверка учетных данных. При успехе возвращает пользователя."""
    user = store.get_user_by_email(email)
    if user is None or not verify_password(password, user["password"]):
        raise InvalidCredentialsError("XXInvalid email or passwordXX")
    return user


def x_authenticate_user__mutmut_14(store: InMemoryStore, email: str, password: str) -> dict:
    """Проверка учетных данных. При успехе возвращает пользователя."""
    user = store.get_user_by_email(email)
    if user is None or not verify_password(password, user["password"]):
        raise InvalidCredentialsError("invalid email or password")
    return user


def x_authenticate_user__mutmut_15(store: InMemoryStore, email: str, password: str) -> dict:
    """Проверка учетных данных. При успехе возвращает пользователя."""
    user = store.get_user_by_email(email)
    if user is None or not verify_password(password, user["password"]):
        raise InvalidCredentialsError("INVALID EMAIL OR PASSWORD")
    return user

mutants_x_authenticate_user__mutmut['_mutmut_orig'] = x_authenticate_user__mutmut_orig # type: ignore # mutmut generated
mutants_x_authenticate_user__mutmut['x_authenticate_user__mutmut_1'] = x_authenticate_user__mutmut_1 # type: ignore # mutmut generated
mutants_x_authenticate_user__mutmut['x_authenticate_user__mutmut_2'] = x_authenticate_user__mutmut_2 # type: ignore # mutmut generated
mutants_x_authenticate_user__mutmut['x_authenticate_user__mutmut_3'] = x_authenticate_user__mutmut_3 # type: ignore # mutmut generated
mutants_x_authenticate_user__mutmut['x_authenticate_user__mutmut_4'] = x_authenticate_user__mutmut_4 # type: ignore # mutmut generated
mutants_x_authenticate_user__mutmut['x_authenticate_user__mutmut_5'] = x_authenticate_user__mutmut_5 # type: ignore # mutmut generated
mutants_x_authenticate_user__mutmut['x_authenticate_user__mutmut_6'] = x_authenticate_user__mutmut_6 # type: ignore # mutmut generated
mutants_x_authenticate_user__mutmut['x_authenticate_user__mutmut_7'] = x_authenticate_user__mutmut_7 # type: ignore # mutmut generated
mutants_x_authenticate_user__mutmut['x_authenticate_user__mutmut_8'] = x_authenticate_user__mutmut_8 # type: ignore # mutmut generated
mutants_x_authenticate_user__mutmut['x_authenticate_user__mutmut_9'] = x_authenticate_user__mutmut_9 # type: ignore # mutmut generated
mutants_x_authenticate_user__mutmut['x_authenticate_user__mutmut_10'] = x_authenticate_user__mutmut_10 # type: ignore # mutmut generated
mutants_x_authenticate_user__mutmut['x_authenticate_user__mutmut_11'] = x_authenticate_user__mutmut_11 # type: ignore # mutmut generated
mutants_x_authenticate_user__mutmut['x_authenticate_user__mutmut_12'] = x_authenticate_user__mutmut_12 # type: ignore # mutmut generated
mutants_x_authenticate_user__mutmut['x_authenticate_user__mutmut_13'] = x_authenticate_user__mutmut_13 # type: ignore # mutmut generated
mutants_x_authenticate_user__mutmut['x_authenticate_user__mutmut_14'] = x_authenticate_user__mutmut_14 # type: ignore # mutmut generated
mutants_x_authenticate_user__mutmut['x_authenticate_user__mutmut_15'] = x_authenticate_user__mutmut_15 # type: ignore # mutmut generated
mutants_x_revoke_token__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_revoke_token__mutmut)
def revoke_token(store: InMemoryStore, jti: str) -> None:
    """Отзыв токена при выходе пользователя (FR-06)."""
    store.revoke_token(jti)


def x_revoke_token__mutmut_orig(store: InMemoryStore, jti: str) -> None:
    """Отзыв токена при выходе пользователя (FR-06)."""
    store.revoke_token(jti)


def x_revoke_token__mutmut_1(store: InMemoryStore, jti: str) -> None:
    """Отзыв токена при выходе пользователя (FR-06)."""
    store.revoke_token(None)

mutants_x_revoke_token__mutmut['_mutmut_orig'] = x_revoke_token__mutmut_orig # type: ignore # mutmut generated
mutants_x_revoke_token__mutmut['x_revoke_token__mutmut_1'] = x_revoke_token__mutmut_1 # type: ignore # mutmut generated
mutants_x_is_token_revoked__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_is_token_revoked__mutmut)
def is_token_revoked(store: InMemoryStore, jti: str) -> bool:
    """Проверка, был ли токен отозван (FR-06)."""
    return store.is_token_revoked(jti)


def x_is_token_revoked__mutmut_orig(store: InMemoryStore, jti: str) -> bool:
    """Проверка, был ли токен отозван (FR-06)."""
    return store.is_token_revoked(jti)


def x_is_token_revoked__mutmut_1(store: InMemoryStore, jti: str) -> bool:
    """Проверка, был ли токен отозван (FR-06)."""
    return store.is_token_revoked(None)

mutants_x_is_token_revoked__mutmut['_mutmut_orig'] = x_is_token_revoked__mutmut_orig # type: ignore # mutmut generated
mutants_x_is_token_revoked__mutmut['x_is_token_revoked__mutmut_1'] = x_is_token_revoked__mutmut_1 # type: ignore # mutmut generated
