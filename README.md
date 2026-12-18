# SWE-bench ARM64 task images

This fork provides standalone ARM64 Dockerfiles for selected tasks from the
original SWE-bench Python benchmark. Each image installs system packages and
pinned Conda/pip dependencies, clones the task repository into `/testbed`, checks
out its base commit, cleans up Git history, and installs the project.

Choose the workflow you need:

- [Pull a published ARM64 image](#pull-a-published-arm64-image) to use an existing image.
- [Use an existing ARM64 Dockerfile](#use-an-existing-arm64-dockerfile) to build locally, optionally switching to public conda-forge.
- [Create a new ARM64 Dockerfile](#create-a-new-arm64-dockerfile) when the task has no ARM64 recipe.

## Get started

Use a running Docker Engine or Docker Desktop. Local builds also require Buildx
with ARM64 support, either natively or through emulation. Builds need access to
Docker Hub, Ubuntu repositories, GitHub, PyPI, and the selected Conda source.
Use Bash for the examples.

To build or generate Dockerfiles, clone this branch and run commands from the
repository root:

```bash
git clone --branch arm64-dockerfiles https://github.com/phalani-paladugu/swe-bench-tasks.git
cd swe-bench-tasks
docker buildx version
```

Only for commands using the generator or build helper, install this repository
in a Python 3.10+ environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
```

## Pull a published ARM64 image

Choose a task with a Docker Hub link in [Available ARM64 tasks](#available-arm64-tasks),
then pull its image. This does not require building or generating a Dockerfile:

```bash
task=astropy__astropy-14995
image="docker.io/phalanipaladugu84963/sweb.eval.arm64.${task//__/_1776_}:latest"
docker pull --platform linux/arm64 "$image"
```

Use Bash for the `__` to `_1776_` substitution, which maps task IDs to Docker Hub
repository names. Configure your evaluation runner to use this image reference.
The `latest` tag can change; use an image digest (`@sha256:...`) when you need to
reuse an exact published image.

## Use an existing ARM64 Dockerfile

Use this path when `tasks/<task_id>/arm64/Dockerfile` already exists. See
[Available ARM64 tasks](#available-arm64-tasks) for the saved recipes.

The saved Dockerfiles use Arm's internal Conda mirror by default. The example
below selects `artifactory.arm.com`; use a mirror reachable from your network.
If you want public conda-forge, follow the next subsection first.

```bash
task=astropy__astropy-14995

docker buildx build \
  --platform linux/arm64 \
  --build-arg ARTIFACTORY_HOST=artifactory.arm.com \
  --tag "sweb.eval.arm64.${task}:latest" \
  --file "tasks/${task}/arm64/Dockerfile" \
  --progress plain \
  --load \
  "tasks/${task}"
```

`--load` saves the image to your local Docker engine. Keep the task root as the
build context, even though its Dockerfile is in the `arm64/` subdirectory.

### Switch to public conda-forge (optional)

Public conda-forge works on internal and external hosts when the builder can
reach it. With the generator installed as shown above, convert an existing recipe
and verify its saved dependency pins against public conda-forge:

```bash
task=astropy__astropy-14995

dockerfile-gen-arm64 --instance_ids "$task" \
  --conda-source public --refresh-lock

task-image-build --arch arm64 --instance_ids "$task"
```

The generator updates the Conda configuration and URLs automatically, retaining
the saved package versions and Conda build identifiers. `--refresh-lock` builds
and verifies temporary images; the final `task-image-build` command builds the
named local image `sweb.eval.arm64.<task_id>:latest` for use afterward.
Without `--refresh-lock`, a fully pinned snapshot is reused without build checks.

Do not pass `ARTIFACTORY_HOST` when building a public recipe. Changing that
hostname alone cannot switch sources because the internal URLs also contain
Artifactory-specific paths. For conversion without installing the generator, see
[manual Conda source edits](ARM64.md#manually-switch-an-existing-dockerfile-to-public-conda-forge).

## Create a new ARM64 Dockerfile

Use this path when the task has an AMD64 recipe but no ARM64 recipe. Install the
generator using the setup above, then generate with public conda-forge:

```bash
task=astropy__astropy-12057

dockerfile-gen-arm64 --instance_ids "$task" --conda-source public

task-image-build --arch arm64 --instance_ids "$task"
```

The generator derives ARM64 requirements from the task's x86 inputs and native
compatibility rules. It builds the environment, freezes the installed packages,
and verifies a rebuild before saving `tasks/<task_id>/arm64/Dockerfile` and
`arm64/environment.yml`. The AMD64 inputs are preserved. The build helper then
creates the named local image for evaluation.

A missing ARM64 snapshot triggers this full pipeline automatically;
`--refresh-lock` is only needed to force verification of an existing pinned
snapshot. Successful generation verifies the environment and checkout, but does
not run the benchmark tests.

To use Arm's internal mirror instead, select `--conda-source internal` and
optionally `--artifactory-host <hostname>`. Internal is the default. Specify the
source on each generation run; it is not stored in the environment snapshot.

Add `--output-dir /tmp/swebench-arm64` to write generated files outside the task
tree. Add `--draft` to generate without building or freezing dependencies; a draft
has not been build-verified. The build helper reads `tasks/`, so exported recipes
must be built directly with Docker using the exported task directory as context.
See [ARM64.md](ARM64.md) for native profiles, task overrides, logs, and troubleshooting.

## Check and use an image

```bash
task=astropy__astropy-14995
image="sweb.eval.arm64.${task}:latest"

docker image inspect "$image" --format '{{.Os}}/{{.Architecture}}'
docker run --rm --network none "$image" \
  /opt/miniconda3/envs/testbed/bin/python -c \
  'import platform, astropy; print(platform.machine(), platform.python_version(), astropy.__file__)'
docker run --rm --network none "$image" git -C /testbed log -2 --oneline
```

Expect `linux/arm64`, `aarch64`, and an Astropy path under `/testbed`.
For other tasks, change the import to the project module, such as `django`,
`sympy`, `pytest`, `pylint`, `matplotlib`, or `sklearn`. These are smoke checks;
building an image does not run the benchmark tests.

For evaluation, configure your runner to use the ARM64 image tag you built.
The existing `task.yaml` image references still point to upstream x86 images.

## Publish to Docker Hub (optional)

After a successful build, replace `your-dockerhub-username` with your account:

```bash
namespace=your-dockerhub-username
task=astropy__astropy-14995
destination="${namespace}/sweb.eval.arm64.${task//__/_1776_}:latest"

docker login --username "$namespace"
docker tag "sweb.eval.arm64.${task}:latest" "$destination"
docker push "$destination"
```

`${task//__/_1776_}` replaces `__` with `_1776_` to follow SWE-bench's published
image naming convention. Task IDs and directory names continue to use `__`.

## Available ARM64 tasks

As of 2026-12-11, **34 tasks** have ARM64 Dockerfiles in this branch.
Task links open the ARM64 Dockerfiles; Docker Hub links open the published
`latest` tags. On 2026-12-11, Docker Hub metadata confirmed `linux/arm64` images
for **21 of these 34 tasks** under
[`phalanipaladugu84963`](https://hub.docker.com/u/phalanipaladugu84963).
For the other **13 tasks**, no public image was found in that namespace; their
Dockerfiles are available to build locally.

**Astropy (7)**

- [astropy__astropy-6938](tasks/astropy__astropy-6938/arm64/Dockerfile) — No public image found
- [astropy__astropy-11693](tasks/astropy__astropy-11693/arm64/Dockerfile) — No public image found
- [astropy__astropy-13236](tasks/astropy__astropy-13236/arm64/Dockerfile) — No public image found
- [astropy__astropy-13579](tasks/astropy__astropy-13579/arm64/Dockerfile) — [Docker Hub (`latest`)](https://hub.docker.com/r/phalanipaladugu84963/sweb.eval.arm64.astropy_1776_astropy-13579/tags?name=latest)
- [astropy__astropy-14309](tasks/astropy__astropy-14309/arm64/Dockerfile) — [Docker Hub (`latest`)](https://hub.docker.com/r/phalanipaladugu84963/sweb.eval.arm64.astropy_1776_astropy-14309/tags?name=latest)
- [astropy__astropy-14369](tasks/astropy__astropy-14369/arm64/Dockerfile) — [Docker Hub (`latest`)](https://hub.docker.com/r/phalanipaladugu84963/sweb.eval.arm64.astropy_1776_astropy-14369/tags?name=latest)
- [astropy__astropy-14995](tasks/astropy__astropy-14995/arm64/Dockerfile) — [Docker Hub (`latest`)](https://hub.docker.com/r/phalanipaladugu84963/sweb.eval.arm64.astropy_1776_astropy-14995/tags?name=latest)

**Django (7)**

- [django__django-13112](tasks/django__django-13112/arm64/Dockerfile) — [Docker Hub (`latest`)](https://hub.docker.com/r/phalanipaladugu84963/sweb.eval.arm64.django_1776_django-13112/tags?name=latest)
- [django__django-14855](tasks/django__django-14855/arm64/Dockerfile) — [Docker Hub (`latest`)](https://hub.docker.com/r/phalanipaladugu84963/sweb.eval.arm64.django_1776_django-14855/tags?name=latest)
- [django__django-15104](tasks/django__django-15104/arm64/Dockerfile) — No public image found
- [django__django-16333](tasks/django__django-16333/arm64/Dockerfile) — [Docker Hub (`latest`)](https://hub.docker.com/r/phalanipaladugu84963/sweb.eval.arm64.django_1776_django-16333/tags?name=latest)
- [django__django-16454](tasks/django__django-16454/arm64/Dockerfile) — No public image found
- [django__django-16485](tasks/django__django-16485/arm64/Dockerfile) — No public image found
- [django__django-16527](tasks/django__django-16527/arm64/Dockerfile) — No public image found

**Matplotlib (1)**

- [matplotlib__matplotlib-25960](tasks/matplotlib__matplotlib-25960/arm64/Dockerfile) — [Docker Hub (`latest`)](https://hub.docker.com/r/phalanipaladugu84963/sweb.eval.arm64.matplotlib_1776_matplotlib-25960/tags?name=latest)

**Pylint (1)**

- [pylint-dev__pylint-6903](tasks/pylint-dev__pylint-6903/arm64/Dockerfile) — [Docker Hub (`latest`)](https://hub.docker.com/r/phalanipaladugu84963/sweb.eval.arm64.pylint-dev_1776_pylint-6903/tags?name=latest)

**pytest (3)**

- [pytest-dev__pytest-6197](tasks/pytest-dev__pytest-6197/arm64/Dockerfile) — [Docker Hub (`latest`)](https://hub.docker.com/r/phalanipaladugu84963/sweb.eval.arm64.pytest-dev_1776_pytest-6197/tags?name=latest)
- [pytest-dev__pytest-6202](tasks/pytest-dev__pytest-6202/arm64/Dockerfile) — [Docker Hub (`latest`)](https://hub.docker.com/r/phalanipaladugu84963/sweb.eval.arm64.pytest-dev_1776_pytest-6202/tags?name=latest)
- [pytest-dev__pytest-10356](tasks/pytest-dev__pytest-10356/arm64/Dockerfile) — [Docker Hub (`latest`)](https://hub.docker.com/r/phalanipaladugu84963/sweb.eval.arm64.pytest-dev_1776_pytest-10356/tags?name=latest)

**scikit-learn (1)**

- [scikit-learn__scikit-learn-25973](tasks/scikit-learn__scikit-learn-25973/arm64/Dockerfile) — [Docker Hub (`latest`)](https://hub.docker.com/r/phalanipaladugu84963/sweb.eval.arm64.scikit-learn_1776_scikit-learn-25973/tags?name=latest)

**SymPy (14)**

- [sympy__sympy-11618](tasks/sympy__sympy-11618/arm64/Dockerfile) — No public image found
- [sympy__sympy-15875](tasks/sympy__sympy-15875/arm64/Dockerfile) — [Docker Hub (`latest`)](https://hub.docker.com/r/phalanipaladugu84963/sweb.eval.arm64.sympy_1776_sympy-15875/tags?name=latest)
- [sympy__sympy-16450](tasks/sympy__sympy-16450/arm64/Dockerfile) — [Docker Hub (`latest`)](https://hub.docker.com/r/phalanipaladugu84963/sweb.eval.arm64.sympy_1776_sympy-16450/tags?name=latest)
- [sympy__sympy-16597](tasks/sympy__sympy-16597/arm64/Dockerfile) — [Docker Hub (`latest`)](https://hub.docker.com/r/phalanipaladugu84963/sweb.eval.arm64.sympy_1776_sympy-16597/tags?name=latest)
- [sympy__sympy-16766](tasks/sympy__sympy-16766/arm64/Dockerfile) — [Docker Hub (`latest`)](https://hub.docker.com/r/phalanipaladugu84963/sweb.eval.arm64.sympy_1776_sympy-16766/tags?name=latest)
- [sympy__sympy-17139](tasks/sympy__sympy-17139/arm64/Dockerfile) — [Docker Hub (`latest`)](https://hub.docker.com/r/phalanipaladugu84963/sweb.eval.arm64.sympy_1776_sympy-17139/tags?name=latest)
- [sympy__sympy-17630](tasks/sympy__sympy-17630/arm64/Dockerfile) — [Docker Hub (`latest`)](https://hub.docker.com/r/phalanipaladugu84963/sweb.eval.arm64.sympy_1776_sympy-17630/tags?name=latest)
- [sympy__sympy-18189](tasks/sympy__sympy-18189/arm64/Dockerfile) — [Docker Hub (`latest`)](https://hub.docker.com/r/phalanipaladugu84963/sweb.eval.arm64.sympy_1776_sympy-18189/tags?name=latest)
- [sympy__sympy-21930](tasks/sympy__sympy-21930/arm64/Dockerfile) — [Docker Hub (`latest`)](https://hub.docker.com/r/phalanipaladugu84963/sweb.eval.arm64.sympy_1776_sympy-21930/tags?name=latest)
- [sympy__sympy-23824](tasks/sympy__sympy-23824/arm64/Dockerfile) — No public image found
- [sympy__sympy-23950](tasks/sympy__sympy-23950/arm64/Dockerfile) — No public image found
- [sympy__sympy-24066](tasks/sympy__sympy-24066/arm64/Dockerfile) — No public image found
- [sympy__sympy-24213](tasks/sympy__sympy-24213/arm64/Dockerfile) — No public image found
- [sympy__sympy-24443](tasks/sympy__sympy-24443/arm64/Dockerfile) — No public image found

## Task layout

Each task has explicit architecture folders. Shared benchmark inputs stay at the
root so both architectures use the same problem, patches and tests:

```text
tasks/<task_id>/
├── task.yaml
├── problem_statement.md
├── hints.md                  # when present
├── gold.patch
├── test.patch
├── tests.json
├── eval.sh
├── amd64/
│   ├── Dockerfile
│   └── environment.yml      # when present
└── arm64/                   # only when an ARM64 recipe is available
    ├── Dockerfile
    ├── environment.yml
    ├── native-versions.yml  # when present
    └── README.md            # task-specific notes, when present
```

| File under `tasks/<task_id>/` | Purpose |
| --- | --- |
| `arm64/Dockerfile` | Standalone ARM64 build instructions, including dependency pins |
| `amd64/Dockerfile` | Original x86-64 build instructions |
| `arm64/environment.yml` | Saved ARM64 Conda and pip pins used by the generator |
| `amd64/environment.yml` | Original x86-64 environment snapshot, when available |
| `arm64/native-versions.yml` / `arm64/README.md` | Optional native version overrides / task-specific notes |

All 2,519 tasks have an AMD64 recipe; 34 also have an ARM64 recipe. List the
available ARM64 Dockerfiles:

```bash
ls tasks/*/arm64/Dockerfile
```

The former root-level `Dockerfile`, `Dockerfile.amd`, `environment.yml`,
`environment.arm64.yml`, and `native-versions.arm64.yml` paths have moved to the
folders above. Specify the architecture's Dockerfile explicitly when building;
there is no default root-level Dockerfile. The recipes and dependency pins were
preserved during the move. `amd64` denotes x86-64 on both AMD and Intel CPUs.
