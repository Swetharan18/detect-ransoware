import os
import time
import argparse
import logging
from pathlib import Path
import sys

DEFAULT_TOTAL = 100
DEFAULT_SLEEP = 0.05
DEFAULT_SIZE = 2048

parser = argparse.ArgumentParser()
parser.add_argument("--total", type=int, default=DEFAULT_TOTAL, help="Total files to create")
parser.add_argument("--sleep", type=float, default=DEFAULT_SLEEP, help="Seconds to sleep between file creations")
parser.add_argument("--size", type=int, default=DEFAULT_SIZE, help="Number of random bytes per file")
parser.add_argument("--out-dir", type=str, default=None, help="Directory to create files in (defaults to test_files)")
parser.add_argument("--dry-run", action="store_true", help="Do not actually write files; simulate only")
parser.add_argument("--verbose", action="store_true", help="Enable verbose logging")
parser.add_argument("--no-stop-on-lock", dest="stop_on_lock", action="store_false", help="Do not stop when LOCKDOWN.flag is present")
parser.add_argument("--lock-path", type=str, default=None, help="Custom path to LOCKDOWN.flag")
args = parser.parse_args()

LOG_LEVEL = logging.DEBUG if args.verbose else logging.INFO
logging.basicConfig(format="%(asctime)s %(levelname)s: %(message)s", level=LOG_LEVEL)

# Determine this script's directory (test_files) and the repo root.
SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent
LOCK_PATH = Path(args.lock_path).resolve() if args.lock_path else REPO_ROOT / "LOCKDOWN.flag"

OUT_DIR = Path(args.out_dir).resolve() if args.out_dir else SCRIPT_DIR


def run_attack(total: int = DEFAULT_TOTAL, sleep: float = DEFAULT_SLEEP, size: int = DEFAULT_SIZE,
               out_dir: Path = OUT_DIR, stop_on_lock: bool = True, lock_path: Path = LOCK_PATH,
               dry_run: bool = False) -> int:
    """Run the attack simulation and return the number of files created.

    Stops early if `lock_path` exists and `stop_on_lock` is True.
    """
    created = 0
    try:
        for i in range(total):
            if stop_on_lock and lock_path.exists():
                logging.info("Attack stopped early at file %d (lock detected: %s)", i, lock_path)
                created = i
                break

            target_path = out_dir / f"file_{i}.bin"
            if dry_run:
                logging.debug("[dry-run] would create %s (%d bytes)", target_path, size)
                created += 1
            else:
                out_dir.mkdir(parents=True, exist_ok=True)
                try:
                    with open(target_path, "wb") as f:
                        f.write(os.urandom(size))
                except OSError:
                    logging.exception("Failed to write file %s", target_path)
                    raise
                created += 1

            if (i + 1) % 50 == 0:
                logging.debug("Created %d files so far", i + 1)

            time.sleep(sleep)

    except KeyboardInterrupt:
        logging.info("Interrupted by user after creating %d files", created)
    except Exception:
        logging.exception("Error during attack simulation")

    logging.info("Attack simulation finished (created=%d)", created)
    return created


if __name__ == '__main__':
    exit_code = 0
    created = run_attack(total=args.total, sleep=args.sleep, size=args.size,
                         out_dir=OUT_DIR, stop_on_lock=args.stop_on_lock,
                         lock_path=LOCK_PATH, dry_run=args.dry_run)
    logging.info("Total files created: %d", created)
    sys.exit(exit_code)

