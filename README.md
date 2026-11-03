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

For tasks already converted to ARM64:

| File under `tasks/<task_id>/` | Purpose |
| --- | --- |
| `Dockerfile` | Standalone ARM64 build instructions, including dependency pins |
| `Dockerfile.amd` | Original x86 Dockerfile |
| `environment.arm64.yml` | Saved ARM64 Conda and pip pins used by the generator |
| `native-versions.arm64.yml` / `ARM64.md`, when present | Native version overrides / task-specific notes |

List the ARM64 Dockerfiles already available in your checkout:

```bash
grep -l '^FROM --platform=linux/arm64 ' tasks/*/Dockerfile
```

Other task directories may still contain only an x86 Dockerfile.

## Choose the Conda source

### Arm internal mirror

The saved Dockerfiles default to `us-west-2.artifactory.aws.arm.com`.
The build examples below override it with `artifactory.arm.com`, the endpoint
used for our AWS builds. Access requires the appropriate Arm network connection.
Use another approved reachable mirror hostname if your network requires it.

### Public conda-forge: for external companies

Make these edits in each ARM64 `Dockerfile` you want to build:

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
  --file "tasks/${task}/Dockerfile" \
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
      --file "tasks/${task}/Dockerfile" \
      --progress plain \
      --load \
      "tasks/${task}"
  done
)
```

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
Use `dockerfile-gen-arm64` for ARM64; `dockerfile-gen` generates x86 files.
See [ARM64.md](ARM64.md) for profiles, task overrides, refresh/relock options,
validation details, and troubleshooting.
