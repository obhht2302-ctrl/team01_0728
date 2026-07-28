"""회원 관련 비즈니스 로직."""

from datetime import datetime, timezone

from backend.model.users_model import User, users


def create_user(
    email: str,
    username: str,
    password: str,
    is_active: bool = True,
) -> User:
    """새 회원을 저장하고 생성된 회원을 반환합니다."""
    email = email.strip().lower()
    username = username.strip()

    if not email:
        raise ValueError("이메일은 필수입니다.")
    if not username:
        raise ValueError("아이디는 필수입니다.")
    if not password:
        raise ValueError("비밀번호는 필수입니다.")
    if not isinstance(is_active, bool):
        raise ValueError("활성 상태는 Boolean 값이어야 합니다.")
    if get_user_by_email(email) is not None:
        raise ValueError("이미 사용 중인 이메일입니다.")
    if get_user_by_username(username) is not None:
        raise ValueError("이미 사용 중인 아이디입니다.")

    user_id = max(users.keys(), default=0) + 1
    user = User(
        id=user_id,
        email=email,
        username=username,
        # 교육용 프로젝트이므로 비밀번호를 평문으로 저장합니다.
        password=password,
        is_active=is_active,
        created_at=datetime.now(timezone.utc).isoformat(),
    )
    users[user_id] = user
    return user.copy()


def get_user(user_id: int) -> User | None:
    """ID에 해당하는 회원을 반환합니다."""
    user = users.get(user_id)
    return user.copy() if user else None


def get_users() -> list[User]:
    """저장된 모든 회원을 ID 순서로 반환합니다."""
    return [users[user_id].copy() for user_id in sorted(users)]


def get_user_by_email(email: str) -> User | None:
    """이메일에 해당하는 회원을 반환합니다."""
    normalized_email = email.strip().lower()
    for user in users.values():
        if user["email"] == normalized_email:
            return user.copy()
    return None


def get_user_by_username(username: str) -> User | None:
    """아이디에 해당하는 회원을 반환합니다."""
    normalized_username = username.strip()
    for user in users.values():
        if user["username"] == normalized_username:
            return user.copy()
    return None


def authenticate_user(login_id: str, password: str) -> User | None:
    """이메일 또는 아이디와 비밀번호가 일치하는 활성 회원을 반환합니다."""
    normalized_login_id = login_id.strip()
    user = get_user_by_email(normalized_login_id)
    if user is None:
        user = get_user_by_username(normalized_login_id)

    if user is None or not user["is_active"] or user["password"] != password:
        return None
    return user


def update_user(user_id: int, **changes: object) -> User | None:
    """회원의 전달된 필드만 수정합니다."""
    user = users.get(user_id)
    if user is None:
        return None

    editable_fields = {"email", "username", "password", "is_active"}
    unknown_fields = set(changes) - editable_fields
    if unknown_fields:
        fields = ", ".join(sorted(unknown_fields))
        raise ValueError(f"수정할 수 없는 필드입니다: {fields}")

    if "email" in changes:
        email = changes["email"]
        if not isinstance(email, str) or not email.strip():
            raise ValueError("이메일은 비어 있을 수 없습니다.")
        normalized_email = email.strip().lower()
        existing_user = get_user_by_email(normalized_email)
        if existing_user is not None and existing_user["id"] != user_id:
            raise ValueError("이미 사용 중인 이메일입니다.")
        changes["email"] = normalized_email

    if "username" in changes:
        username = changes["username"]
        if not isinstance(username, str) or not username.strip():
            raise ValueError("아이디는 비어 있을 수 없습니다.")
        normalized_username = username.strip()
        existing_user = get_user_by_username(normalized_username)
        if existing_user is not None and existing_user["id"] != user_id:
            raise ValueError("이미 사용 중인 아이디입니다.")
        changes["username"] = normalized_username

    if "password" in changes:
        password = changes["password"]
        if not isinstance(password, str) or not password:
            raise ValueError("비밀번호는 비어 있을 수 없습니다.")

    if "is_active" in changes and not isinstance(changes["is_active"], bool):
        raise ValueError("활성 상태는 Boolean 값이어야 합니다.")

    user.update(changes)  # type: ignore[typeddict-item]
    return user.copy()


def delete_user(user_id: int) -> bool:
    """회원을 삭제하고 삭제 여부를 반환합니다."""
    return users.pop(user_id, None) is not None
