"""Final-release inspection ignores retained development distributions."""

import io
import tarfile
from zipfile import ZipFile

import ugdata as ug
from maintainer.verify_install import inspect_packages


def test_final_release_inspection_uses_exact_version(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(ug, "__version__", "0.1.0")
    folder = tmp_path / "dist"
    folder.mkdir()
    members = ("ugdata/reviewed.json", "ugdata/spatial-reviewed.json")
    with ZipFile(folder / "ugdata-0.1.0-py3-none-any.whl", "w") as wheel:
        for name in members:
            wheel.writestr(name, b"[]")
    with tarfile.open(folder / "ugdata-0.1.0.tar.gz", "w:gz") as source:
        for name in members:
            member = tarfile.TarInfo("ugdata-0.1.0/src/" + name)
            member.size = 2
            source.addfile(member, io.BytesIO(b"[]"))
    for name in ("ugdata-0.1.0.dev6-py3-none-any.whl", "ugdata-0.1.0.dev6.tar.gz"):
        (folder / name).write_bytes(b"Retained development artifact fixture")
    inspect_packages()
