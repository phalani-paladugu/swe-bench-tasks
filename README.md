# SWE-bench ARM64 task images

This fork provides standalone ARM64 Dockerfiles for selected tasks from the
original SWE-bench Python benchmark. Each image installs system packages and
pinned Conda/pip dependencies, clones the task repository into `/testbed`, checks
out its base commit, cleans up Git history, and installs the project.

Build the saved Dockerfiles directly with Docker. Installing SWE-bench or running
the Dockerfile generator is only needed for other workflows.

## Get started

Use a running Docker Engine or Docker Desktop with Buildx. An ARM64 builder is
recommended; an x86 builder needs ARM64 emulation configured. Builds need access
to Docker Hub, Ubuntu repositories, GitHub, PyPI, and the selected Conda source.
Use Bash for these examples. Clone this branch, then run the remaining commands
from the repository root:

```bash
git clone --branch arm64-dockerfiles https://github.com/phalani-paladugu/swe-bench-tasks.git
cd swe-bench-tasks
docker buildx version
```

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

## Pull a published ARM64 image

For a task with a Docker Hub link above, pull its published image directly:

```bash
task=astropy__astropy-14995
image="docker.io/phalanipaladugu84963/sweb.eval.arm64.${task//__/_1776_}:latest"
docker pull --platform linux/arm64 "$image"
```

Use Bash for the `__` to `_1776_` substitution, which maps task IDs to Docker Hub
repository names. Configure your evaluation runner to use this image reference.
The `latest` tag can change; use an image digest (`@sha256:...`) when you need to
reuse an exact published image.

## Choose the Conda source

### Arm internal mirror

The saved ARM64 Dockerfiles default to `us-west-2.artifactory.aws.arm.com`.
The build examples below override it with `artifactory.arm.com`, the endpoint
used for our AWS builds. Access requires the appropriate Arm network connection.
Use another approved reachable mirror hostname if your network requires it.

### Public conda-forge: for external companies

Make these edits in each `arm64/Dockerfile` you want to build:

1. Remove `ARG ARTIFACTORY_HOST=...` and change the comment to
   `# Install Conda from public conda-forge.`
2. Inside `BOOTSTRAP_CONDA`, replace the Conda configuration with:

   ```dockerfile
   cat > /etc/conda/condarc <<CONDARC_CONFIG
   channel_alias: https://conda.anaconda.org
   default_channels:
     - https://conda.anaconda.org/conda-forge
   channels:
     - conda-forge
   CONDARC_CONFIG
   ```

3. Replace the micromamba download command with:

   ```dockerfile
   curl -fSL --retry 3 \
       "https://conda.anaconda.org/conda-forge/linux-aarch64/micromamba-2.1.0-0.tar.bz2" \
       -o /tmp/swebench-micromamba/micromamba.tar.bz2
   ```

4. Omit the `--build-arg ARTIFACTORY_HOST=...` line from the build commands below.

Keep the existing ARM64 dependency versions and build identifiers. These edits
change the package source; they do not require regenerating the environment.
Changing only `ARTIFACTORY_HOST` to `conda.anaconda.org` will not work because the
current URLs include Artifactory-specific paths.

On 2026-11-03, all **514 distinct Conda name/version/build pins across 34 ARM64
Dockerfiles** were found in public conda-forge's `linux-aarch64` or `noarch`
indexes. This checked package availability, not a full public-channel rebuild or
the separate pip dependencies. See the [Conda channel configuration reference](https://docs.conda.io/projects/conda/en/latest/configuration.html).

## Build images

Build one task using the internal mirror:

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

For public conda-forge, apply the edits above and remove the `--build-arg` line.
`--load` saves the image to your local Docker engine. The final argument is the
task's build context. Docker reuses cached layers when possible.

To build several tasks, edit this list. The loop builds one image at a time and
stops on the first failure:

```bash
(
  set -e
  for task in \
    astropy__astropy-14995 \
    django__django-16333 \
    pylint-dev__pylint-6903 \
    matplotlib__matplotlib-25960 \
    scikit-learn__scikit-learn-25973
  do
    docker buildx build \
      --platform linux/arm64 \
      --build-arg ARTIFACTORY_HOST=artifactory.arm.com \
      --tag "sweb.eval.arm64.${task}:latest" \
      --file "tasks/${task}/arm64/Dockerfile" \
      --progress plain \
      --load \
      "tasks/${task}"
  done
)
```

To build the original x86-64 recipe, select both the AMD64 platform and file:

```bash
task=astropy__astropy-14995
docker buildx build \
  --platform linux/amd64 \
  --tag "sweb.eval.amd64.${task}:latest" \
  --file "tasks/${task}/amd64/Dockerfile" \
  --progress plain \
  --load \
  "tasks/${task}"
```

Keep the task root as the build context (the last argument), even though the
Dockerfile is in a subdirectory. The builder must support the selected platform,
either natively or through emulation.

### Build helper

After installing this repository into a Python environment with `pip install -e .`
(see the virtual-environment setup below), the helper selects the platform,
Dockerfile, local image tag and task context together:

```bash
python -m dockerfile_gen.build --arch arm64 \
  --instance_ids astropy__astropy-14995 django__django-16333 \
  --build-arg ARTIFACTORY_HOST=artifactory.arm.com

python -m dockerfile_gen.build --arch amd64 \
  --instance_ids astropy__astropy-14995

# Inspect a command without invoking Docker:
python -m dockerfile_gen.build --arch arm64 \
  --instance_ids astropy__astropy-14995 --dry-run
```

`task-image-build` is the equivalent installed command. Reinstall with
`pip install -e .` if an older installation does not have that entry point.
The helper requires `--arch arm64` or `--arch amd64`, checks that every requested
recipe exists before starting, builds sequentially, and stops on failure. It
loads images locally as `sweb.eval.<arch>.<task_id>:latest`; use `--tag` to override
the tag for a single task. It builds the saved recipe without regenerating it.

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
The older `python -m swebench.harness.prepare_images` workflow generates its own
Dockerfiles; use the direct Docker commands above to build the files in this repo.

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

## Generate additional ARM64 Dockerfiles (optional)

The generator needs Python 3.10+ and currently targets the **Arm internal mirror**:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
dockerfile-gen-arm64 --instance_ids astropy__astropy-14995 django__django-16333 \
  --artifactory-host artifactory.arm.com
```

Existing fully pinned snapshots are reused. Missing pins trigger temporary
resolve/export/rebuild checks before saving the Dockerfile and ARM64 environment.
Regenerating a Dockerfile restores internal mirror URLs; reapply the public edits
afterward if needed. There is currently no public-channel generator mode.
Use `dockerfile-gen-arm64` to write `arm64/Dockerfile` and
`arm64/environment.yml`. `dockerfile-gen` writes `amd64/Dockerfile` and the shared
`eval.sh`; it does not replace ARM64 recipes. With the ARM64 generator's
`--output-dir`, outputs use the same `<directory>/<task_id>/<architecture>/` layout.
See [ARM64.md](ARM64.md) for profiles, task overrides, refresh/relock options,
validation details, and troubleshooting.
