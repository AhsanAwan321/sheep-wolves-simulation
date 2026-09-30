import sys

import mesa


def test_python_is_3_12():
    assert sys.version_info[:2] == (3, 12)


def test_mesa_is_3_5_or_later():
    major, minor = (int(part) for part in mesa.__version__.split(".")[:2])
    assert major == 3 and minor >= 5
