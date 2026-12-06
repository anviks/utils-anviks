import pytest


@pytest.fixture(scope="session", autouse=True)
def _warm_freelists():
    """
    Fill CPython's complex freelist before any leak test is measured.

    CPython 3.15 added a 100-entry freelist for complex objects, but its
    ``complex()`` constructor still allocates through ``tp_alloc`` and only
    ever *feeds* the freelist on dealloc, never pops from it (made symmetric
    upstream in 3.16 by python/cpython#162429). The first ~100 complexes a
    process builds therefore stay in the freelist rather than being freed,
    and pytest-memray reports that one-time ~3.2 KiB against whichever test
    allocated them -- in practice ``test_complex``.

    Fixtures run outside pytest-memray's tracking window (it wraps
    ``pytest_pyfunc_call``), so filling the freelist here keeps the
    retention off the tests. Once it is full, ``_Py_FREELIST_FREE`` falls
    through to ``PyObject_Free`` and every later complex is really freed.
    """
    objects = [complex(i, i) for i in range(200)]
    del objects
