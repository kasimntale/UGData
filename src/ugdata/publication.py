"""Publish a completed file under a new name without replacing an existing entry."""

import errno
import os
import sys
from pathlib import Path


def _rename_exclusive(staged: Path, destination: Path) -> None:
    """Use the system's no-replace rename when a filesystem disallows hard links."""
    import ctypes

    libc = ctypes.CDLL(None, use_errno=True)
    paths = os.fsencode(staged), os.fsencode(destination)
    if sys.platform.startswith("linux") and hasattr(libc, "renameat2"):
        # AT_FDCWD, RENAME_NOREPLACE from the Linux UAPI.
        result = libc.renameat2(-100, paths[0], -100, paths[1], 1)
    elif sys.platform == "darwin" and hasattr(libc, "renamex_np"):
        # RENAME_EXCL from the Darwin stdio.h header.
        result = libc.renamex_np(*paths, 4)
    else:
        raise OSError(errno.ENOTSUP, "Filesystem cannot publish this file exclusively", destination)
    if result != 0:
        code = ctypes.get_errno()
        raise OSError(code, os.strerror(code), destination)


def publish_new(staged: Path, destination: Path) -> None:
    """Install a staged local file atomically. Its staging name may be consumed."""
    if os.name == "nt":
        # Windows rename fails with FileExistsError when the destination already exists.
        os.rename(staged, destination)
        return
    try:
        os.link(staged, destination)
    except OSError as exc:
        if exc.errno not in (errno.EPERM, errno.ENOTSUP, errno.ENOSYS, errno.EMLINK):
            raise
        _rename_exclusive(staged, destination)
