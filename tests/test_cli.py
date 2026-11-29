import contextlib
import io
import json
import unittest

from inventory import cli


class CliTests(unittest.TestCase):
    def test_report(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEquals(cli.main(["report"]), 0)
        self.assertEquals(json.loads(out.getvalue()), {"devices": 1, "parts": 2})
