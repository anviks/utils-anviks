import gc

import pytest


@pytest.fixture(autouse=True)
def _warm_freelists():
    """
    Fill CPython's complex freelist before each leak test is measured.

    CPython 3.15 added a 100-entry freelist for complex objects, but its
    ``complex()`` constructor still allocates through ``tp_alloc`` and only
    ever *feeds* the freelist on dealloc, never pops from it (made symmetric
    upstream in 3.16 by python/cpython#162429). While the freelist has room,
    complexes that go out of scope are parked in it instead of being freed,
    and pytest-memray reports that one-time ~3.2 KiB (100 * 32 bytes) against
    whichever test allocated them -- in practice ``test_complex``.

    This has to run per test, not once per session: ``gc.collect()`` empties
    the freelist, so any garbage collection between a session-scoped warm-up
    and ``test_complex`` would undo it and the retention would reappear.
    Collecting first makes the starting state deterministic, and also makes a
    collection *during* the test (which would drain the freelist again)
    unlikely.

    Fixtures run outside pytest-memray's tracking window (it wraps
    ``pytest_pyfunc_call``), so filling the freelist here keeps the retention
    off the tests. Once it is full, ``_Py_FREELIST_FREE`` falls through to
    ``PyObject_Free`` and every later complex is really freed.
    """
    gc.collect()
    objects = [complex(i, i) for i in range(200)]
    del objects
