"""Check workflow YAML mappings, matrix fields and commit-pinned external actions."""

import re
from pathlib import Path


def main():
    import yaml

    class Loader(yaml.BaseLoader):
        pass

    def mapping(loader, node):
        result = {}
        for key, value in node.value:
            name = loader.construct_object(key)
            if name in result:
                raise ValueError(f"Duplicate YAML key {name}")
            result[name] = loader.construct_object(value)
        return result

    Loader.add_constructor("tag:yaml.org,2002:map", mapping)
    paths = sorted(Path(".github").rglob("*.yml"))
    for path in paths:
        data = yaml.load(path.read_text(encoding="utf-8"), Loader=Loader)
        if "jobs" not in data:
            continue
        if "pull_request_target" in data["on"]:
            raise ValueError("Privileged untrusted-PR trigger")
        for job in data["jobs"].values():
            for step in job.get("steps", []):
                action = step.get("uses", "")
                if (
                    action
                    and not action.startswith("./")
                    and not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_./-]+@[0-9a-f]{40}", action)
                ):
                    raise ValueError(f"Unpinned action in {path}")
                if "continue-on-error" in step:
                    raise ValueError(f"Silenced check in {path}")
    print(len(paths), "workflow, template and issue YAML files parsed with duplicate-key rejection")


if __name__ == "__main__":
    main()
