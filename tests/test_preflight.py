import subprocess
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"


class PreflightTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        root = Path(directory.name)
        self.calls = root / "calls"
        self.env = {
            "PATH": str(root),
            "AWS_PROFILE": "synthetic-lab",
            "AWS_REGION": "us-east-2",
            "ETDP_EXPECTED_ACCOUNT": "012345678901",
            "CALLS": str(self.calls),
            "RESPONSE": "012345678901",
        }
        self.aws = root / "aws"
        self.aws.write_text("""#!/bin/sh
echo "$*" >> "$CALLS"
echo "private-diagnostic" >&2
echo "$RESPONSE"
exit "${STATUS:-0}"
""")
        self.aws.chmod(0o700)

    def check(self, expected):
        result = subprocess.run(
            ["/bin/bash", SCRIPTS / "preflight.sh"], env=self.env,
            capture_output=True, text=True, timeout=5,
        )
        self.assertEqual(result.returncode, expected)
        for sensitive in ("private-diagnostic", "synthetic-lab", "012345678901",
                          "999999999999", "AccessDenied"):
            self.assertNotIn(sensitive, result.stdout + result.stderr)
        if expected in (2, 3):
            self.assertFalse(self.calls.exists())
        else:
            self.assertEqual(self.calls.read_text().splitlines(), [
                "--profile synthetic-lab --region us-east-2 sts get-caller-identity "
                "--query Account --output text --no-cli-pager"
            ])

    def test_missing_settings(self):
        for key in ("AWS_PROFILE", "AWS_REGION", "ETDP_EXPECTED_ACCOUNT"):
            with self.subTest(key=key):
                value = self.env.pop(key)
                self.check(2)
                self.env[key] = value

    def test_invalid_settings(self):
        for key, value in (("AWS_PROFILE", " "), ("AWS_REGION", "us-east-1"),
                           ("ETDP_EXPECTED_ACCOUNT", "123")):
            with self.subTest(key=key):
                original = self.env[key]
                self.env[key] = value
                self.check(2)
                self.env[key] = original

    def test_missing_cli(self):
        self.aws.unlink()
        self.check(3)

    def test_access_denied(self):
        self.env.update(RESPONSE="AccessDenied", STATUS="254")
        self.check(4)

    def test_wrong_account(self):
        self.env["RESPONSE"] = "999999999999"
        self.check(5)

    def test_empty_response(self):
        self.env["RESPONSE"] = ""
        self.check(5)

    def test_matching_account(self):
        self.check(0)
