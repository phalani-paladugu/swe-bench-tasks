"""Build saved task images with an explicit CPU architecture."""

import argparse
import shlex
import subprocess
from pathlib import Path

from .tasks import task_dirs

ARCHITECTURES = ("arm64", "amd64")


def build_command(
    task_dir: Path,
    architecture: str,
    *,
    tag: str | None = None,
    build_args: list[str] | None = None,
) -> list[str]:
    if architecture not in ARCHITECTURES:
        raise ValueError(f"Unsupported architecture: {architecture}")
    task_dir = task_dir.resolve()
    dockerfile = task_dir / architecture / "Dockerfile"
    if not dockerfile.is_file():
        raise FileNotFoundError(
            f"No {architecture} Dockerfile for {task_dir.name}: {dockerfile}"
        )
    command = [
        "docker",
        "buildx",
        "build",
        "--platform",
        f"linux/{architecture}",
        "--load",
        "--progress",
        "plain",
        "--tag",
        tag or f"sweb.eval.{architecture}.{task_dir.name}:latest",
        "--file",
        str(dockerfile),
    ]
    for argument in build_args or []:
        command.extend(["--build-arg", argument])
    # Keep shared task inputs available to COPY/ADD in either architecture's recipe.
    command.append(str(task_dir))
    return command


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--instance_ids", nargs="+", required=True, help="Task IDs to build"
    )
    parser.add_argument("--arch", choices=ARCHITECTURES, required=True)
    parser.add_argument("--tag", help="Override the image tag when building one task")
    parser.add_argument(
        "--build-arg", action="append", default=[],
        help="Docker build argument; repeat as needed",
    )
    parser.add_argument(
        "--dry-run", action="store_true", help="Print commands without invoking Docker"
    )
    args = parser.parse_args(argv)
    tasks = {task.name: task for task in task_dirs()}
    wanted = list(dict.fromkeys(args.instance_ids))
    unknown = set(wanted) - tasks.keys()
    if unknown:
        parser.error(f"Unknown task IDs: {', '.join(sorted(unknown))}")
    if args.tag and len(wanted) != 1:
        parser.error("--tag requires exactly one task")
    # Validate the entire selection before starting any build.
    try:
        commands = [
            build_command(
                tasks[name], args.arch, tag=args.tag, build_args=args.build_arg
            )
            for name in wanted
        ]
    except (OSError, ValueError) as error:
        parser.error(str(error))
    for command in commands:
        print(shlex.join(command), flush=True)
        if not args.dry_run:
            try:
                subprocess.run(command, check=True)
            except subprocess.CalledProcessError as error:
                raise SystemExit(error.returncode) from error
            except OSError as error:
                raise SystemExit(str(error)) from error


if __name__ == "__main__":
    main()
