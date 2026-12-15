"""Location of the private engineering and quality records.

The public repository holds the library, its code, the regression baselines and
the user documentation. Test results, individual scores, audit notes, pending
work, diagnostics and the handoff log live in the private repository
ELONEXT-INTERNAL (docs/governance.md, section 7), never in this repository or
on the portal.

ELONEXT_INTERNAL may point to the AI-LABS folder of a private checkout. The
default is ../ELONEXT-INTERNAL/ai-labs next to this repository.
"""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def private_dir() -> Path:
    env = os.environ.get('ELONEXT_INTERNAL', '').strip()
    return Path(env).expanduser() if env else ROOT.parent/'ELONEXT-INTERNAL'/'ai-labs'


def private_path(*parts: str) -> Path:
    return private_dir().joinpath(*parts)


def available() -> bool:
    """True only where the private records are checked out (maintainers, private CI)."""
    return private_dir().is_dir()
