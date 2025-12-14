from contextvars import ContextVar

_current_user_id: ContextVar[str] = ContextVar("current_user_id")


def get_current_user_id():
    return _current_user_id.get()


def set_current_user_id(id: str):
    _current_user_id.set(id)
