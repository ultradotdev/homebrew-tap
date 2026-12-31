"""Offline regression tests for the tap's trusted verifier."""
import unittest
from pathlib import Path
from unittest.mock import Mock

import verify_formula as verifier


class TerminalCask(unittest.TestCase):
    def setUp(self):
        self.path = verifier.TERMINAL
        self.before = (Path(__file__).resolve().parents[1] / self.path).read_text()
        major, minor, patch = verifier.version_of(self.before, self.path)
        self.version = f"{major}.{minor}.{patch + 1}"
        self.digest = "a" * 64
        self.after = verifier.VERSION.sub(f'  version "{self.version}"', self.before)
        self.after = verifier.SHA.sub(f'sha256 "{self.digest}"', self.after)
        self.download = Mock(return_value=self.digest)

    def test_verified_upgrade(self):
        verifier.judge(self.path, self.before, self.after, self.download)
        self.download.assert_called_once_with(
            f"https://github.com/ultradotdev/ultra-terminal/releases/download/"
            f"v{self.version}/Ultra-Terminal-{self.version}-arm64.dmg"
        )

    def test_wrong_checksum(self):
        self.download.return_value = "b" * 64
        with self.assertRaises(verifier.Refused):
            verifier.judge(self.path, self.before, self.after, self.download)

    def test_reject_before_downloading(self):
        for text in (
            self.before,
            self.after.replace(self.version, "0.0.0"),
            self.after.replace(self.version, "0" + self.version),
            self.after.replace("github.com", "example.org"),
            self.after + "postflight do\nend\n",
            self.after + f'  sha256 "{self.digest}"\n',
        ):
            with self.subTest(text=text), self.assertRaises(verifier.Refused):
                verifier.judge(self.path, self.before, text, self.download)
        self.download.assert_not_called()

    def test_only_existing_regular_cask(self):
        base = {self.path: ("100644", "blob", "old")}
        head = {self.path: ("100644", "blob", "new")}
        self.assertEqual(verifier.changes(base, head), [self.path])
        for invalid in ({}, {self.path: ("120000", "blob", "new")},
                        {**head, "Casks/other.rb": head[self.path]}):
            with self.assertRaises(verifier.Refused):
                verifier.changes(base, invalid)
