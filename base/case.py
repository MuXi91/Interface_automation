from functools import wraps
import pytest
from base.request import *


def case(title, priority, *, groups=()):
    def decorator(func):
        @pytest.mark.title(title)
        @pytest.mark.priority(priority)
        @wraps(func)
        def wrapper(self, *args, **kwargs):
            rep = func(self, *args, **kwargs)
            log.info(f'{title}:{rep}')
            raise_for_response(rep)
            return rep

        for group in groups:
            wrapper = getattr(pytest.mark, group)(wrapper)
        return wrapper

    return decorator