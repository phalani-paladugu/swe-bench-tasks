# ARM64 task images

Generated ARM64 Dockerfiles live at `tasks/<instance_id>/arm64/Dockerfile`. The original
x86 recipe lives at `tasks/<instance_id>/amd64/Dockerfile` and is preserved by
ARM64 generation. Each ARM64 file is standalone and contains system packages, Conda setup, task dependencies,
repository checkout, and installation.
The generator follows the AMD Dockerfiles' layout: one apt package per line,
indented Conda and pip lists, and line continuations for long bootstrap commands.
These formatting choices do not change the saved dependency pins.

## Generate Dockerfiles

Install the generator in a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
dockerfile-gen-arm64 --instance_ids astropy__astropy-11693
```

The default Conda source is Arm's internal mirror. To generate and verify using
public conda-forge:

```bash
dockerfile-gen-arm64 --instance_ids astropy__astropy-14309 \
  --conda-source public --refresh-lock --output-dir /tmp/swebench-public-arm64
```

`--conda-source` selects `internal` or `public` for both builds and their
package-source checks. Public mode downloads the pinned micromamba bootstrap
from conda-forge, maps both `defaults` and `conda-forge` to the public channel,
and enables strict channel priority. `--artifactory-host` only affects internal
mode. Select the source on each run; the environment snapshot does not store it.
Changing sources does not change the dependency pins or require editing
`arm64/native-versions.yml`.

The default command produces pinned task dependencies. When a fully pinned
`arm64/environment.yml` is missing, it runs this pipeline:

1. Generate a temporary Dockerfile from the task's existing requirements and
   ARM64 conversion rules below.
2. Build it with Docker for `linux/arm64`, including the repository clone,
   checkout, history cleanup, and installation.
3. Export the installed `testbed` environment: Conda `name=version=build` pins
   and pip `name==version` pins. Exclude the task package installed from
   `/testbed`; the Dockerfile continues to install that from its Git commit.
   Preserve native runtime records even when a same-named Python package hides
   them from Conda's export, such as the native and Python `tzdata` packages.
4. Generate and build a second Dockerfile containing those exact pins.
5. Inspect both images without network access. Check ARM64 architecture,
   URLs from the selected Conda source, base commit, removed Git remotes, matching
   Conda/pip exports, requested native version pins, and matching installed
   third-party Python versions.
6. Only after verification succeeds, save `arm64/environment.yml` and embed it
   in the final `arm64/Dockerfile`, preserving `amd64/Dockerfile`.

This runs directly from task files; no SWE-bench v4 build is needed. Docker
Buildx must support ARM64 (natively or through emulation), and the builder must
reach the selected Conda source, GitHub, PyPI, and Ubuntu repositories.

Later runs reuse a fully pinned ARM64 snapshot without building. Use
`--refresh-lock` to rebuild and verify it again. This respects the snapshot's
constraints; to select newer packages, edit or remove the relevant pins first.
Build failures leave the task's existing Dockerfile and snapshot unchanged.

To bring an existing ARM64 snapshot's native runtime versions closer to x86:

```bash
dockerfile-gen-arm64 --instance_ids astropy__astropy-6938 --relock-native
```

This retains the existing ARM64 Python and application package versions, including
pip pins, and replaces native requirements with the task's x86 version pins plus
matching shared-profile substitutions and the explicit exceptions in
`arm64/native-versions.yml`. Conda may choose different
ARM builds of the retained application versions to satisfy those runtimes.
ARM-only native dependencies are resolved again instead of carrying forward
unnecessarily new pins. The command rebuilds and verifies before replacing files.

Generate several tasks, or every task:

```bash
dockerfile-gen-arm64 --instance_ids astropy__astropy-13236 astropy__astropy-14309
dockerfile-gen-arm64 --all
```

`--all` resolves each task that lacks pins, so it can run many Docker builds.
For fast generation without building or freezing dependencies, use `--draft`:

```bash
dockerfile-gen-arm64 --all --draft --output-dir /tmp/swebench-arm64
```

`--output-dir /tmp/swebench-arm64` writes generated files outside the task tree;
without `--draft`, missing snapshots are still built and verified there.
`python -m dockerfile_gen.arm64` is equivalent to `dockerfile-gen-arm64`.
The script writes `arm64/Dockerfile` and preserves `amd64/Dockerfile`. With
`--output-dir`, it writes `<directory>/<task>/arm64/Dockerfile` and any ARM64
snapshot to `<directory>/<task>/arm64/environment.yml`, and copies the AMD64
Dockerfile and available environment snapshot into `<directory>/<task>/amd64/`
without replacing existing reference files. The task tree is unchanged.
`eval.sh` and task metadata stay at the task root.
Unknown task IDs fail before writing anything; batch generation reports failures
and exits nonzero if any task fails. The original `dockerfile-gen` command still
writes `amd64/Dockerfile` and shared `eval.sh`; use `dockerfile-gen-arm64` for this workflow.

The functions in [dockerfile_gen/arm64.py](dockerfile_gen/arm64.py) write the base
image, system dependencies, Conda setup, environment, and repository
setup. Repository-specific pre-install commands, installation commands, and
trailing Dockerfile instructions reuse the existing generator.
The build/export/verify pipeline is in
[dockerfile_gen/arm64_pipeline.py](dockerfile_gen/arm64_pipeline.py).

Logs and inspection reports are saved to `logs/arm64/<instance_id>/` (ignored by
Git), or `--logs-dir <directory>`. They include `resolve.Dockerfile`,
`verify.Dockerfile`, both build logs, `resolve.json`, `verify.json`, and the
exported `environment.yml` (the log directory already identifies ARM64).
Rerunning the same task replaces these logs.
`native-versions.json` compares x86 versions, requested native pins, and the
installed ARM64 versions, including the reasons for declared exceptions.
Temporary image tags are removed on completion; Docker's build cache remains.
Use `--keep-images` to retain the printed image tags for further tests.

Environment selection is:

1. `arm64/environment.yml`, when present: preserve its version constraints,
   Conda build identifiers, and pip pins. Fully pinned snapshots are reused;
   partial snapshots trigger resolution. An output-directory snapshot takes
   precedence over the task-directory snapshot.
2. Otherwise, convert the task's `amd64/environment.yml`: keep Python and application
   versions and the pip section, remove Conda build identifiers, remove
   x86/defaults implementation packages such as `_libgcc_mutex` and `numpy-base`,
   change the linker to `ld_impl_linux-aarch64`, and retain native versions using
   exact Conda `name==version` requirements. For names in `NATIVE_RUNTIME`, matching
   shared profiles and explicit task overrides can change those versions. Input version
   ranges are retained; empty pip sections are omitted.
3. Tasks without a snapshot use the existing repository/version specifications.
   Requirements files are fetched at `environment_setup_commit`, falling back
   to `base_commit`, so those tasks need GitHub access during generation.

Some x86 defaults-channel versions are absent from ARM64 conda-forge, and some
ARM64 Python builds require newer runtimes than their x86 equivalents. The shared
profiles in [dockerfile_gen/native_profiles.py](dockerfile_gen/native_profiles.py)
reuse validated substitutions across tasks. A substitution applies only when both
the effective Python version and the original native package version match its
profile entry. The shared profiles cover Python 3.6.13, 3.8.20, 3.9.20, 3.9.21,
and 3.11.10; unknown Python versions, native versions, and version ranges retain
their original constraints.
When relocking an existing ARM snapshot, profile selection uses its retained Python
version. Task-specific overrides take precedence over a shared profile.

Declare additional exceptions in `tasks/<instance_id>/arm64/native-versions.yml`:

```yaml
libffi:
  version: "3.4.6"
  reason: "3.4.4 is unavailable; use a nearby release in the same 3.4 series."
```

Each entry must name a native package in the x86 snapshot and supply an exact
version string and a nonempty reason. These overrides apply when converting the
x86 environment or running `--relock-native`; normal runs reuse the saved ARM64
snapshot. The generator checks that the installed native versions match the
requested pins. It does not silently remove constraints or automatically choose
a nearest version. A failed solve outside the validated profiles requires
inspecting the mirror and recording a compatible exception. `--refresh-lock`
rebuilds an existing snapshot's constraints; `--relock-native` reapplies the native
profiles and overrides before rebuilding. Tasks without an x86 snapshot have no
native reference versions to preserve; their first successful resolution is frozen
as before.

The included ARM64 Astropy tasks have separately verified overrides. Other tasks
may need their own exceptions. A single global runtime version would not fit both
legacy Python 3.6 and newer Python 3.9 builds.

The Python 3.6.13 profile keeps the older OpenSSL 1.1.1w, SQLite 3.45.3, and
libffi 3.3 requirements, with compatible GCC 12.1.0 runtimes. Python 3.8.20 uses
the same substitutions as 3.9.20. Python 3.9.21 selects OpenSSL 3.4.0 and SQLite
3.47.0 for its older compatible ARM build, and replaces the unavailable
`ca-certificates=2024.11.26` with `2024.12.14`. Other certificate versions still
need their own matching rule or task override. The C++ runtime is kept aligned
with the selected GCC runtime; this is a consistency choice, not a direct
Python requirement. Python and application package versions are preserved.

Legacy Astropy snapshots request `setuptools=38.2.4`, which is unavailable as an
ARM64 Conda package in the mirror. The converter keeps version 38.2.4 and installs
its [platform-independent PyPI wheel](https://pypi.org/project/setuptools/38.2.4/#files)
instead. For these environments it creates the Conda environment first, installs
`setuptools==38.2.4`, then installs the remaining pip requirements. The ordering
lets legacy source packages prepare their metadata with the required setuptools
version. Both the initial build and the rebuild from exported pins use this
sequence; Python and application package versions are preserved.

Conda channels use the internal conda-forge mirror by default. Use
`--artifactory-host <hostname>` to change that mirror, or `--conda-source public`
to use `https://conda.anaconda.org/conda-forge`. Pip package sources are unchanged.
Use `--refresh-lock` to verify existing pins against the selected source; a normal
run reuses fully pinned snapshots without building.

An old application version or a platform-specific pip requirement may still be
unavailable on ARM64. The pipeline reports the failed build; it does not silently
upgrade application versions. Adjust the task's `arm64/environment.yml` and rerun
with `--refresh-lock`. Exports that still contain unpinned or direct URL/VCS
requirements are rejected for task-specific handling.

The snapshot pins the task's Conda packages and third-party Python distributions.
It does not pin the Ubuntu image digest, apt package versions, the bootstrap
Conda environment, isolated pip build environments, or pip wheel hashes.
Verification checks the environment and checkout; it does not run the full
benchmark tests.

## Manually switch an existing Dockerfile to public conda-forge

Prefer `dockerfile-gen-arm64 --conda-source public` for automated conversion,
as shown in the [README](README.md#switch-to-public-conda-forge-optional).
To convert a saved ARM64 Dockerfile without installing the generator:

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
   channel_priority: strict
   CONDARC_CONFIG
   ```

3. Replace the micromamba download command with:

   ```dockerfile
   curl -fSL --retry 3 \
       "https://conda.anaconda.org/conda-forge/linux-aarch64/micromamba-2.1.0-0.tar.bz2" \
       -o /tmp/swebench-micromamba/micromamba.tar.bz2
   ```

4. Omit `--build-arg ARTIFACTORY_HOST=...` when building the public recipe.

These manual edits preserve the existing ARM64 dependency versions and Conda
build identifiers: they change where the same packages are downloaded, not which
versions are requested. An existing environment does not need new dependency
choices solely to switch sources; building from public conda-forge still needs
verification. This guidance does not apply to first-time ARM64 generation, where
the snapshot must be created.

Changing only `ARTIFACTORY_HOST` to `conda.anaconda.org` leaves the
Artifactory-specific `/artifactory/` URL paths in place. Public conda-forge uses
`https://conda.anaconda.org/conda-forge/...` instead. The `--conda-source public`
option handles this difference automatically.

On 2026-11-03, all **514 distinct Conda name/version/build pins across 34 ARM64
Dockerfiles** were found in public conda-forge's `linux-aarch64` or `noarch`
indexes. This checked package availability, not a full public-channel rebuild or
the separate pip dependencies. See the [Conda channel configuration reference](https://docs.conda.io/projects/conda/en/latest/configuration.html).

## Available tasks

| Task | Dockerfile | Validation |
| --- | --- | --- |
| `astropy__astropy-6938` | [Dockerfile](tasks/astropy__astropy-6938/arm64/Dockerfile) | Resolve/export/rebuild verified: 21 Conda build pins, 41 pip pins, Python 3.6.13; table/FITS smoke checks and all 11 baseline PASS_TO_PASS tests passed |
| `astropy__astropy-11693` | [Dockerfile](tasks/astropy__astropy-11693/arm64/Dockerfile) | Resolve/export/rebuild verified: 30 Conda build pins, 26 pip pins, Python 3.9.21; table/FITS smoke checks and 27 baseline PASS_TO_PASS tests passed with the warning filter below |
| `astropy__astropy-13236` | [Dockerfile](tasks/astropy__astropy-13236/arm64/Dockerfile) | Resolve/export/rebuild verified: 31 Conda build pins, 26 pip pins, Python 3.9.23; table/FITS smoke checks passed; original table tests matched the previous image's results, including two existing failures |
| `astropy__astropy-14309` | [Dockerfile](tasks/astropy__astropy-14309/arm64/Dockerfile) | Resolve/export/rebuild verified: 30 Conda build pins, 26 pip pins, Python 3.9.20; table/FITS smoke checks and all 141 baseline PASS_TO_PASS tests passed |
| `django__django-13112` | [Dockerfile](tasks/django__django-13112/arm64/Dockerfile) | Resolve/export/rebuild verified: 22 Conda build pins, 42 pip pins, Python 3.6.13; database/import smoke checks and all 63 original migration-state tests passed |
| `django__django-14855` | [Dockerfile](tasks/django__django-14855/arm64/Dockerfile) | Resolve/export/rebuild verified: 30 Conda build pins, 50 pip pins, Python 3.8.20; database/import smoke checks and all 13 original read-only admin tests passed |
| `django__django-15104` | [Dockerfile](tasks/django__django-15104/arm64/Dockerfile) | Resolve/export/rebuild verified: 31 Conda build pins, 57 pip pins, Python 3.9.20; database/import smoke checks and all 138 original migration-autodetector tests passed |
| `django__django-16527` | [Dockerfile](tasks/django__django-16527/arm64/Dockerfile) | Resolve/export/rebuild verified: 32 Conda build pins, 53 pip pins, Python 3.11.10; database/import smoke checks and all 6 original admin template-tag tests passed |
| `sympy__sympy-16450` | [Dockerfile](tasks/sympy__sympy-16450/arm64/Dockerfile) | Resolve/export/rebuild verified: 36 Conda build pins, 1 pip pin, Python 3.9.21; symbolic-math smoke checks passed; original simplify tests: 41 passed, 2 expected failures |

Astropy 11693's unmodified offline baseline run passed 26 tests and failed one
because the bundled leap-second data is expired. All 27 passed when rerun with
only `-W 'ignore:leap-second file is expired.:astropy.utils.iers.IERSStaleWarning'`.
This filter was used for validation only; the Dockerfile and task tests do not
include it.

For Astropy 13236, three upstream PASS_TO_PASS selectors do not match the
unpatched checkout: one needs the task's test patch, and two contain truncated
parameter names. Running the original `test_mixin.py` and `test_table.py` files
instead produced 644 passed, 2 failed, 25 skipped, and 1 xfailed. The previous ARM64
image produced the same counts and the same failures in
`test_skycoord_representation` and `test_values_equal_part1`. These existing
application-level failures were not changed by the native-runtime update.

Full benchmark evaluation has not been run for these ARM64 images.

## Build an image

Run from the repository root. Keep the task root as the build context:

```bash
docker buildx build \
  --platform linux/arm64 \
  --load \
  --progress plain \
  --tag sweb.eval.arm64.astropy__astropy-13236:latest \
  --file tasks/astropy__astropy-13236/arm64/Dockerfile \
  tasks/astropy__astropy-13236
```

The architecture-aware helper is an equivalent entry point:

```bash
python -m dockerfile_gen.build --arch arm64 --instance_ids astropy__astropy-13236
```

Use `--arch amd64` to build the original x86-64 recipe. The helper rejects a
missing architecture recipe instead of choosing another file. See
[README.md](README.md#use-an-existing-arm64-dockerfile) for ARM64 build and Conda source options.

The Astropy Dockerfile uses Arm's internal Conda mirror. The default host is
`us-west-2.artifactory.aws.arm.com`; select another reachable regional mirror
with `--build-arg ARTIFACTORY_HOST=<hostname>`. The builder needs access to that
mirror, GitHub, PyPI, and Ubuntu package repositories.

Astropy 13236 retains Python 3.9.23 and the successful ARM64 build's 28 third-party
Python distribution versions, including coverage 7.10.7. Its native runtime
versions now follow x86 where compatible, with exceptions documented in
`arm64/native-versions.yml`. The snapshot freezes 31 Conda version/build pins
and 26 pip pins. Astropy is installed from commit
`6ed769d58d89380ebaa1ef52b300691eefda8928`.

Inspect the image without network access:

```bash
docker run --rm --network none \
  sweb.eval.arm64.astropy__astropy-13236:latest \
  /opt/miniconda3/envs/testbed/bin/python -c \
  'import platform, astropy; print(platform.machine(), platform.python_version(), astropy.__version__)'

docker run --rm --network none \
  sweb.eval.arm64.astropy__astropy-13236:latest \
  git -C /testbed log -2 --oneline
```

SWE-bench v5.0.0/v5.0.1's image CLI defaults to AMD64 even when `Dockerfile`
contains an ARM64 image. Use the Docker command above to build these images.
The existing `task.yaml` image references still identify upstream x86 images; selecting an
ARM64 image for evaluation requires separate harness configuration.

## Add another task

Run `dockerfile-gen-arm64 --instance_ids <task_id>` to build, freeze, and verify
the task. If exact x86 native versions cannot be resolved, record compatible
exceptions in `arm64/native-versions.yml` and rerun. Commit its `arm64/Dockerfile`,
`amd64/Dockerfile`, `arm64/environment.yml`, and any native overrides. Update the
table above with the task and the checks
completed. Shared files such as
`eval.sh`, patches, and task metadata remain available in the same task folder.

## Generator validation

Run focused tests with `python -m unittest discover -s tests -v`.

On 2026-10-28, all 33 focused tests passed, including exact native constraints,
profile version matching, override precedence, preservation of ARM application
versions during relocking, rejection of native version drift, and retention of
native packages hidden by same-named Python packages. Ruff checks passed. All 2,519
tasks generated in draft mode with the shared native profiles; all archived x86
Dockerfiles matched their source files byte-for-byte. Draft generation does not
establish that a task's dependencies can resolve on ARM64.
After adding the Python 3.11.10 profile, all 93 tasks using that version were
generated again in draft mode, with unchanged x86 archives.

Astropy 6938, 11693, and 13236 passed the complete resolve/export/rebuild pipeline,
native-pin comparison, and offline table/FITS smoke checks. Their Python versions
and previous third-party Python distribution versions were retained: 44 for
Astropy 6938, 28 for 11693, and 28 for 13236. Saved Dockerfiles matched the verified
build inputs, x86 archives were unchanged, and repeat generation reused the
verified snapshots without changing the files. Reports for this validation run
are in `logs/arm64/native-pins/<instance_id>/` (ignored by Git).
See the table above for baseline test results and their limitations.

Astropy 14309 initially failed to resolve exact x86 native versions. Its
`arm64/native-versions.yml` now records compatible alternatives, including
OpenSSL 3.3.2, SQLite 3.46.1, and GCC runtimes 13.3.0 for ARM64 Python 3.9.20.
The complete resolve/export/rebuild pipeline passed, retaining the x86 Python,
pip, wheel, and pip-package versions. Both images matched all 30 Conda build pins,
26 pip pins, and 28 third-party Python distribution versions. Offline table/FITS
smoke checks and all 141 baseline PASS_TO_PASS tests passed. Pytest startup emitted
a NumPy ndarray-size `RuntimeWarning`; no selected test failed. The saved
Dockerfile matched the verified build input, its x86 archive matched the original
byte-for-byte, and repeat generation left the files unchanged. Reports are in
`logs/arm64/astropy__astropy-14309/`; the original failed build is preserved as
`failed-before-native-pins.log` there.

Django 15104 uses the shared Python 3.9.20 native profile without a task-specific
override file. Its complete resolve/export/rebuild pipeline passed with matching
Conda/pip pins and all 60 third-party Python distribution versions, retaining the
original Python, pip, setuptools, wheel, and pip-package versions. The freezer
pins both native `tzdata=2026e` and Python `tzdata==2024.2`; Conda's export alone
omits the native package. All 138 tests in the original
`migrations.test_autodetector` module passed offline in both images. The module
was run because some upstream PASS_TO_PASS entries are descriptions rather than
runnable names. Database and native-package import checks passed in the rebuilt
image. Reports and the preserved original failure are in
`logs/arm64/django__django-15104/`.

Django 16527 uses the shared Python 3.11.10 native profile, including
`libuuid=2.38.1` in place of the unavailable x86 version 1.41.5. The complete
resolve/export/rebuild pipeline passed with matching 32 Conda build pins,
53 pip pins, and all 56 third-party Python distribution versions. The original
Python 3.11.10, pip 24.2, setuptools 75.1.0, wheel 0.44.0, and all pip-package
versions were retained. All 6 tests in the original `admin_views.test_templatetags`
module passed offline in both images. Database and native-package import checks
passed in the rebuilt image. The saved Dockerfile matched the verified build
input, and its x86 archive matched the original byte-for-byte. Reports and the
preserved original failure are in `logs/arm64/django__django-16527/`.
All six saved ARM64 tasks regenerated without changing their snapshots,
Dockerfiles, or x86 archives.

On 2026-10-29, shared native profiles were added for Python 3.6.13, 3.8.20,
and 3.9.21. All 35 focused tests passed. Draft generation succeeded for the
899 tasks using those versions (625, 156, and 118 respectively), with unchanged
x86 archives. All 28 previously saved ARM64 tasks retained their Dockerfiles,
snapshots, and x86 archives byte-for-byte.

Django 13112 passed the complete resolve/export/rebuild pipeline using Python
3.6.13 and GCC 12.1.0, retaining all original Python/application package versions.
Both images matched all 22 Conda build pins, 42 pip pins, and 46 third-party
Python distribution versions. Database/import checks and all 63 tests in the
original `migrations.test_state` module passed offline in both images.

Django 14855 passed the complete resolve/export/rebuild pipeline using Python
3.8.20, OpenSSL 3.3.2, and SQLite 3.46.1. Both images matched all 30 Conda build
pins, 50 pip pins, and 53 third-party Python distribution versions, retaining
the original Python/application versions. Database/import checks and all 13
tests in the original `admin_views.tests.ReadonlyTest` class passed offline in
both images.

SymPy 16450 passed the complete resolve/export/rebuild pipeline using Python
3.9.21, OpenSSL 3.4.0, and SQLite 3.47.0. Both images matched all 36 Conda build
pins, 1 pip pin, and 9 third-party Python distribution versions, retaining the
original Python/application versions. Symbolic-math smoke checks passed, and
the original `sympy/simplify/tests/test_simplify.py` run reported 41 passes and
2 expected failures in both images.

All three new tasks regenerated without changes. Their saved Dockerfiles matched
the verified build inputs, and their x86 archives matched the originals
byte-for-byte. Build, inspection, and baseline-test reports are in
`logs/arm64/<instance_id>/`; the original failures are preserved there as
`failed-before-native-profile.log` and `failed-before-native-profile.Dockerfile`.

Other tasks may need native overrides before they can build. The full benchmark,
including evaluation with the task's test and solution patches, has not been run.
