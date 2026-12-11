# ARM64 compatibility: scikit-learn__scikit-learn-25973

The x86 environment contains defaults-channel versions unavailable in the ARM conda-forge mirror. Its Qt5/native-library pins also conflict with the available ARM PyQt 5.15.10 build.

Keep Python **3.9.21**, NumPy **1.26.4**, SciPy **1.13.0**, Cython **3.0.7**, pandas **2.2.3**, Pillow **11.0.0**, PyQt **5.15.10** and Matplotlib **3.9.2**. The Matplotlib implementation remains installed via `matplotlib-base`; removing its metapackage avoids adding Qt6/PySide6. The original Qt5 backend remains available.

Apply the shared Python 3.9.21 native profile and the task-specific overrides in `native-versions.yml`. Select compatible ARM builds for the remaining Qt5 and graphics dependencies.

## Version substitutions

Only changed or replaced source pins are listed below. Unlisted source requirements retain their versions; the final ARM snapshot also includes additional solver-selected dependencies. `_libgcc_mutex` is an x86/defaults implementation package and is omitted; the linker package changes from `ld_impl_linux-64` to `ld_impl_linux-aarch64`.

| Package | x86 snapshot | ARM requirement | Reason |
| --- | --- | --- | --- |
| `c-ares` | 1.19.1 | 1.32.3 | Compatible ARM Qt5, networking or imaging dependency. |
| `ca-certificates` | 2024.11.26 | 2024.12.14 | Shared Python 3.9.21 ARM compatibility profile. |
| `dbus` | 1.13.18 | 1.13.6 | The defaults 1.13.18 version is absent from the ARM mirror; use the available 1.13 series. |
| `fontconfig` | 2.14.1 | 2.15.0 | Compatible ARM Qt5, networking or imaging dependency. |
| `glib` | 2.78.4 | 2.82.2 | Compatible ARM Qt5, networking or imaging dependency. |
| `glib-tools` | 2.78.4 | 2.82.2 | Compatible ARM Qt5, networking or imaging dependency. |
| `gst-plugins-base` | 1.14.1 | 1.24.7 | Required by the available ARM Qt5 5.15.15 build. |
| `gstreamer` | 1.14.1 | 1.24.7 | Required by the available ARM Qt5 5.15.15 build. |
| `icu` | 73.1 | 75.1 | 73.1 is absent from the ARM mirror; the compatible Qt5 build requires 75.1. |
| `jpeg` | 9e | removed | Replace the defaults JPEG implementation with libjpeg-turbo required by conda-forge imaging libraries. |
| `krb5` | 1.20.1 | 1.21.3 | Compatible ARM Qt5, networking or imaging dependency. |
| `libclang` | 14.0.6 | 19.1.4 | Compatible ARM Qt5, networking or imaging dependency. |
| `libclang13` | 14.0.6 | 19.1.4 | Compatible ARM Qt5, networking or imaging dependency. |
| `libcups` | 2.4.2 | 2.3.3 | 2.4.2 is absent from the ARM mirror; use the compatible conda-forge 2.3.3 runtime. |
| `libedit` | 3.1.20230828 | 3.1.20240808 | The defaults 3.1.20230828 version is absent; use the compatible ARM conda-forge build. |
| `libffi` | 3.4.4 | 3.4.6 | Shared Python 3.9.21 ARM compatibility profile. |
| `libgfortran-ng` | 8.2.0 | 14.2.0 | ARM has no 8.2.0 build; align the metapackage with the existing GCC and libgfortran5 14.2.0 runtime pins. |
| `libglib` | 2.78.4 | 2.82.2 | Compatible ARM Qt5, networking or imaging dependency. |
| `libiconv` | 1.16 | 1.17 | Compatible ARM Qt5, networking or imaging dependency. |
| `libjpeg-turbo` | — | 3.0.0 | Conda-forge JPEG runtime used by Qt5, Pillow and libtiff. |
| `libnghttp2` | 1.57.0 | 1.64.0 | Compatible ARM Qt5, networking or imaging dependency. |
| `libpng` | 1.6.39 | 1.6.44 | Compatible ARM Qt5, networking or imaging dependency. |
| `libtiff` | 4.5.1 | 4.7.0 | Compatible ARM Qt5, networking or imaging dependency. |
| `libuuid` | 1.41.5 | 2.38.1 | The x86 defaults version 1.41.5 is unavailable in the ARM conda-forge mirror; use the compatible conda-forge runtime. |
| `libwebp-base` | 1.3.2 | 1.4.0 | Compatible ARM Qt5, networking or imaging dependency. |
| `libxcb` | 1.15 | 1.17.0 | Compatible ARM Qt5, networking or imaging dependency. |
| `libxkbcommon` | 1.0.1 | 1.7.0 | Compatible ARM Qt5, networking or imaging dependency. |
| `matplotlib` | 3.9.2 | removed | Remove only the conda-forge metapackage that would add Qt6/PySide6; retain matplotlib-base 3.9.2 and PyQt5. |
| `mysql` | 8.4.0 | 9.0.1 | The compatible Qt5 build requires mysql-libs >=9.0.1,<9.1. |
| `ncurses` | 6.4 | 6.5 | Shared Python 3.9.21 ARM compatibility profile. |
| `openldap` | 2.6.4 | 2.6.8 | Compatible ARM Qt5, networking or imaging dependency. |
| `openssl` | 3.0.15 | 3.5.0 | The available ARM cyrus-sasl 2.1.28 build requires OpenSSL >=3.5.0; this also supports the retained PyQt5 stack. |
| `pcre2` | 10.42 | 10.44 | Compatible ARM Qt5, networking or imaging dependency. |
| `python-dateutil` | 2.9.0post0 | 2.9.0.post0 | Normalize the version spelling; 2.9.0post0 and 2.9.0.post0 represent the same release. |
| `qt-main` | 5.15.2 | 5.15.15 | ARM PyQt 5.15.10 requires Qt >=5.15.15,<5.16. |
| `sqlite` | 3.45.3 | 3.47.0 | Shared Python 3.9.21 ARM compatibility profile. |
| `tk` | 8.6.14 | 8.6.13 | Shared Python 3.9.21 ARM compatibility profile. |
| `xz` | 5.4.6 | 5.6.3 | Shared Python 3.9.21 ARM compatibility profile. |
| `zlib` | 1.2.13 | 1.3.1 | Shared Python 3.9.21 ARM compatibility profile. |

## Rebuild

`../amd64/Dockerfile` and `../amd64/environment.yml` preserve the original x86 inputs. `environment.yml` records exact Conda versions/builds and pip versions after an ARM build and a second rebuild from those pins. `Dockerfile` embeds the ARM snapshot.

```bash
dockerfile-gen-arm64 --instance_ids scikit-learn__scikit-learn-25973
```

The normal command reuses the saved snapshot. Add `--refresh-lock` to rebuild and verify those pins. `--relock-native` reapplies the shared profile plus this task’s native overrides, retains the saved ARM application/GUI versions, and resolves build variants again. Keep the ARM snapshot: native overrides alone do not encode the GUI version substitutions or the Conda-to-pip/package replacements.

## Validation

Validated on ARM64 on 2026-11-02. Both the initial build and a second build from the frozen snapshot succeeded. The exported Conda/pip pins and all third-party Python distribution versions matched exactly. Both images use the task’s original base commit, with Git remotes removed. Runtime checks below used the initial resolved image.

- Task baseline: **72 passed**, one expected task regression failed.
- Applying the supplied `../gold.patch` in a disposable container makes the regression test pass.
- Rendering checks passed for: `Agg`, `QtAgg`, `TkAgg`.
- GUI rendering used Xvfb in a temporary verification image, launched with `docker run --init`. Xvfb is not added to the task image.
- The generator suite passed all 35 tests; task overrides preserve the repaired version constraints when relocking.
