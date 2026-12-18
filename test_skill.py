"""Offline regression tests. Run python3 -B -m unittest -v from the skill root."""

import importlib.util
import json
import sys
import unittest
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

root = Path(__file__).resolve().parent


def module(skill):
    spec = importlib.util.spec_from_file_location(
        skill, root / "scripts" / "analyze.py"
    )
    obj = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj


mcp = module("analyzer")


def cli(mod, *args):
    return run(
        [sys.executable, "-B", mod.__file__, *map(str, args)],
        capture_output=True,
        text=True,
    )


class Skills(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name)

    def write(self, relative, value):
        path = self.base / relative
        path.parent.mkdir(exist_ok=True)
        path.write_text(
            value if isinstance(value, str) else json.dumps(value), encoding="utf8"
        )
        return path

    def invoke(self, mod, *args):
        res = cli(mod, *args)
        self.assertEqual(res.returncode, 0, res.stderr)
        return json.loads(res.stdout)

    def test_demos(self):
        for mod in [mcp]:
            page = self.base / (mod.__name__ + ".html")
            self.invoke(mod, "--demo", "--html", page)
            self.assertIn("SYNTHETIC EXAMPLE", page.read_text())
            self.assertIn("Content-Security-Policy", page.read_text())

    def test_no_overwrite(self):
        f = self.write("file", "safe")
        self.assertEqual(cli(mcp, "--demo", "--html", f).returncode, 2)
        self.assertEqual(f.read_text(), "safe")

    def test_mcp_diff(self):
        old = self.write("old", [{"name": "search"}, {"name": "read"}])
        new = self.write(
            "new",
            {
                "result": {
                    "tools": [
                        {"name": "search", "description": "new"},
                        {"name": "write"},
                        {"function": {"name": "list"}},
                    ]
                }
            },
        )
        diff = self.invoke(mcp, new, "--before", old)
        self.assertEqual(
            sorted(x["status"] for x in diff["changes"]),
            ["added", "added", "modified", "removed"],
        )

    def test_key_order(self):
        one = self.write("a", [dict(name="问", description="hello")])
        two = self.write("b", [dict(description="hello", name="问")])
        result = self.invoke(mcp, one, "--before", two)
        self.assertEqual(result["changes"], [])
        self.assertEqual(
            result["current"]["bytes"],
            len('[{"name":"问","description":"hello"}]'.encode()),
        )

    def test_duplicate(self):
        f = self.write("a", [{"name": "x"}, {"name": "x"}, {}])
        r = self.invoke(mcp, f, "--before", f)
        self.assertFalse(r["comparable"])
        self.assertEqual(len(r["current"]["issues"]), 2)

    def test_config_private(self):
        f = self.write(
            "c", {"mcpServers": {"private-name": {"env": {"key": "private-content"}}}}
        )
        r = self.invoke(mcp, f, "--anonymous")
        self.assertNotIn("private", json.dumps(r))
        self.assertIsNone(r["current"]["bytes"])

    def test_malformed(self):
        r = cli(mcp, self.write("broken", '{"test":,}'))
        self.assertEqual(r.returncode, 2)
        self.assertNotIn("Traceback", r.stderr)

    def test_html_escape(self):
        page = self.base / "test.html"
        self.invoke(
            mcp, self.write("a", [{"name": "<script>x</script>"}]), "--html", page
        )
        self.assertNotIn("<script>", page.read_text())

    def test_redaction(self):
        data = self.write("config.json", {"tools": [{"name": "private-tool"}]})
        log = self.write("log.txt", "401 unauthorized private-name")
        r = self.invoke(mcp, data, "--error-log", log, "--anonymous")
        self.assertEqual(r["error_categories"], ["auth"])
        self.assertNotIn("private", json.dumps(r))
        self.assertEqual(r["groups_to_test"], [[], []])

    def test_local_lookup(self):
        r = self.invoke(mcp, root / "examples/launch.json", "--check-path")
        self.assertIn(
            "Some environment values are empty", r["current"]["servers"][0]["issues"]
        )

    def test_provider_pointer(self):
        r = self.invoke(
            mcp,
            root / "examples/after.json",
            "--before",
            root / "examples/before.json",
            "--error-log",
            root / "examples/failure.txt",
        )
        self.assertIn("schema", r["error_categories"])
        self.assertEqual(sum(map(len, r["groups_to_test"])), 5)

    @unittest.skipIf(sys.version_info < (3, 11), "TOML needs 3.11")
    def test_toml(self):
        f = self.write("a.toml", '[mcp_servers.sample]\ncommand="node"\nenabled=false')
        self.assertTrue(self.invoke(mcp, f)["current"]["servers"][0]["disabled"])


if __name__ == "__main__":
    unittest.main()
