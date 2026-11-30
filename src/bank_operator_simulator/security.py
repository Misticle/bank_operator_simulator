"""Access control decorators for privileged bank operations."""

import functools

from bank_operator_simulator import exceptions as exc

ADMIN_D = {'admin': '123'}


def require_admin(func):
    """Prompt for admin credentials and raise AdminAuthError on mismatch."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        admin_login = next(iter(ADMIN_D.keys()))
        admin_password = next(iter(ADMIN_D.values()))
        admin_list = [admin_login, admin_password]
        input_pass_list = [
            input('input admin login: '),
            input('input admin password: '),
        ]
        if admin_list != input_pass_list:
            raise exc.AdminAuthError()
        result = func(*args, **kwargs)
        return result

    return wrapper
