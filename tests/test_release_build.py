"""Release archives must not depend on the build account."""

import io
import sys
import tarfile

from maintainer import release_build


def test_source_archive_owner_is_reproducible(tmp_path, monkeypatch):
    archive = tmp_path / "ugdata-0.1.0.tar.gz"
    monkeypatch.setenv("SOURCE_DATE_EPOCH", "1796650682")
    monkeypatch.setattr(
        sys, "argv", ["release_build", "--version", "0.1.0", "--outdir", str(tmp_path)]
    )
    results = []
    for owner in (1000, 1001):

        def build(*args, owner=owner, **kwargs):
            with tarfile.open(archive, "w:gz") as output:
                member = tarfile.TarInfo("ugdata-0.1.0/example.py")
                member.uid = member.gid = owner
                member.uname = member.gname = f"builder-{owner}"
                member.mtime = owner
                member.size = 7
                member.mode = 0o644
                member.pax_headers = {"mtime": str(owner), "uname": member.uname}
                output.addfile(member, io.BytesIO(b"data=1\n"))

        monkeypatch.setattr(release_build.subprocess, "run", build)
        release_build.main()
        results.append(archive.read_bytes())
        with tarfile.open(archive) as output:
            member = output.next()
            assert (member.uid, member.gid, member.uname, member.gname) == (0, 0, "", "")
            assert member.mtime == 1796650682
            assert output.extractfile(member).read() == b"data=1\n"
    assert results[0] == results[1]
