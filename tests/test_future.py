import faulthandler
import unittest

from asyncio_types.test import CSubFuture
from test.test_asyncio.test_futures import BaseFutureTests
from test.test_asyncio.utils import TestCase


class TestCFutureExtension(BaseFutureTests, TestCase):
    cls = CSubFuture


# 3.11 and 3.12 have the same fields and structure however
# 3.12 misbehaves and segfaults under random or unknown conditions.
# 3.11 runs correctly.

if __name__ == "__main__":
    # track segfaults...
    faulthandler.enable()
    unittest.main()