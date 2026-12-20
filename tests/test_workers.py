"""Exercise the worker option without a game installation or .NET."""
import contextlib
import io
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch as mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import patch


class WorkerTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.data = Path(folder.name) / "Cities2_Data"
        self.managed = self.data / "Managed"
        self.managed.mkdir(parents=True)
        (self.managed / "Colossal.IO.dll").write_bytes(b"original")
        self.boot = self.data / "boot.config"
        self.backup = self.data / "boot.config.cs2patch-original"
        self.stock = b"gfx-enable-gfx-jobs=1\nno-main-thread-job-stealing=true\r\n"
        self.boot.write_bytes(self.stock)
        self.boot.chmod(0o640)

    def run_option(self, answer="1\n"):
        with mock.object(sys, "argv", ["patch.py", "--workers", str(self.managed)]), \
                mock.object(sys, "stdin", io.StringIO(answer)), \
                mock.object(patch, "ensure_dotnet", side_effect=AssertionError), \
                contextlib.redirect_stdout(io.StringIO()):
            patch.main()

    def test_round_trip(self):
        for end in (b"\r\n", b"\n", b""):
            original = self.stock.rstrip() + end
            self.boot.write_bytes(original)
            self.run_option()
            self.assertEqual(self.boot.read_bytes(), original + (b"" if end else b"\n")
                             + b"job-worker-count=9\n")
            self.assertEqual(self.boot.stat().st_mode & 0o777, 0o640)
            self.assertEqual(self.backup.read_bytes(), original)
            self.run_option()
            self.assertEqual(self.boot.read_bytes(), original)
            self.assertFalse(self.backup.exists())
        self.assertEqual(list(self.managed.iterdir()), [self.managed / "Colossal.IO.dll"])
        self.assertEqual((self.managed / "Colossal.IO.dll").read_bytes(), b"original")

    def test_preview_cancel_and_eof(self):
        for answer in ("2\n", "", "q\n"):
            self.run_option(answer)
            self.assertEqual(self.boot.read_bytes(), self.stock)
            self.assertFalse(self.backup.exists())

    def test_existing_overrides_and_unusable_files(self):
        for data in (b"job-worker-count=9\n", b"\xef\xbb\xbf JOB-WORKER-COUNT = 4\n",
                     b"", b"bad\x00file"):
            self.boot.write_bytes(data)
            with self.assertRaises(SystemExit):
                self.run_option()
            self.assertEqual(self.boot.read_bytes(), data)
            self.assertFalse(self.backup.exists())

    def test_update_blocks_restore(self):
        self.run_option()
        self.boot.write_bytes(b"build-guid=new-version\n")
        with self.assertRaises(SystemExit):
            self.run_option()
        self.assertEqual(self.boot.read_bytes(), b"build-guid=new-version\n")
        self.assertEqual(self.backup.read_bytes(), self.stock)

    def test_bad_path_never_falls_back_to_a_different_game(self):
        self.managed.rename(self.data / "Other")
        with mock.object(patch, "find_game_installations", side_effect=AssertionError), \
                self.assertRaises(SystemExit):
            self.run_option()
        self.assertEqual(self.boot.read_bytes(), self.stock)

    def test_missing_boot(self):
        self.boot.unlink()
        with self.assertRaises(SystemExit):
            self.run_option()
        self.assertFalse(self.boot.exists())
        self.assertFalse(self.backup.exists())

    def test_symlinks(self):
        self.boot.rename(self.backup)
        self.boot.symlink_to(self.backup)
        with self.assertRaises(SystemExit):
            self.run_option()
        self.boot.unlink()
        self.backup.rename(self.boot)
        self.backup.symlink_to(self.boot)
        with self.assertRaises(SystemExit):
            self.run_option()
        self.assertEqual(self.boot.read_bytes(), self.stock)

    def test_change_during_preview(self):
        def change(*args):
            self.boot.write_bytes(b"build-guid=new\n")
            return 0
        with mock.object(patch, "menu", side_effect=change), self.assertRaises(SystemExit):
            self.run_option()
        self.assertEqual(self.boot.read_bytes(), b"build-guid=new\n")
        self.assertFalse(self.backup.exists())

    def test_failed_replace_can_retry(self):
        with mock.object(patch.os, "replace", side_effect=OSError), self.assertRaises(SystemExit):
            self.run_option()
        self.assertEqual(self.boot.read_bytes(), self.stock)
        self.run_option()
        self.assertEqual(self.backup.read_bytes(), self.stock)
        self.run_option()
        self.assertEqual(self.boot.read_bytes(), self.stock)
        self.assertEqual(set(self.data.iterdir()), {self.managed, self.boot})
