"""Тихий журнал сервера (18.12.2026): видно справжні помилки, а не відомий шум.

1. Попередження бібліотеки під час розрахунків (`quiet()`). Раніше кожен модуль сам робив
   logging.disable(WARNING) і NOTSET після себе. На сервері кілька відвідувачів рахують одночасно: перший, хто
   закінчив, вмикав журнал назад, поки другий ще рахував, — і попередження про крок для Місяця проскакувало.
   Тепер лічильник: журнал вмикається, лише коли закінчився останній розрахунок. Помилки (ERROR) видно завжди.
2. «Transit sampling step … Moon» — бібліотека нагадує, що добовий крок замалий для Місяця неба. Місяць неба ми
   з тих розрахунків не беремо, тож це повідомлення відсіюється завжди, навіть поза quiet().
3. Windows: ConnectionResetError у asyncio, коли браузер закрив вкладку чи перезавантажив сторінку. Це не помилка
   сайту (на Linux такого повідомлення немає) — відсіюємо (`install()` викликає server.main).
"""
import contextlib
import logging
import threading

_lock = threading.Lock()
_depth = 0
MOON_STEP = "Transit sampling step"


@contextlib.contextmanager
def quiet():
    """Без попереджень бібліотеки на час розрахунку; безпечно, коли розрахунків кілька одночасно."""
    global _depth
    with _lock:
        _depth += 1
        if _depth == 1:
            logging.disable(logging.WARNING)
    try:
        yield
    finally:
        with _lock:
            _depth -= 1
            if _depth == 0:
                logging.disable(logging.NOTSET)


class _MoonStep(logging.Filter):
    def filter(self, record):
        return not str(record.msg).startswith(MOON_STEP)


class _ConnectionReset(logging.Filter):
    def filter(self, record):
        exc = record.exc_info[1] if record.exc_info else None
        return not isinstance(exc, (ConnectionResetError, ConnectionAbortedError))


def install():
    """Фільтри журналу. Повторний виклик нічого не дублює."""
    for name, flt in (("", _MoonStep), ("kerykeion", _MoonStep), ("asyncio", _ConnectionReset)):
        logger = logging.getLogger(name)
        if not any(isinstance(f, flt) for f in logger.filters):
            logger.addFilter(flt())


install()
