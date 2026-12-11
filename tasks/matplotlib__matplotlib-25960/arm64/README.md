# ARM64 compatibility: matplotlib__matplotlib-25960

The x86 environment cannot be solved unchanged on ARM: the mirror lacks GTK4 4.14.1, wxPython 4.2.2 and libntlm 1.8, and it has no psutil 5.9.0 Conda build for CPython 3.11 on ARM.

Keep Python **3.11.11**, NumPy **1.25.2**, PyQt **5.15.10**, Qt **5.15.15**, GTK3 **3.24.43**, PyGObject **3.50.0** and the original pip requirements. Preserve the GTK3, GTK4, Qt5, Tk, wx, Cairo and web/notebook backend dependencies. Install psutil **5.9.0** through pip.

The earliest available ARM GTK4 and wxPython releases require newer native libraries. Qt5 keeps its version but uses a build compatible with the same ICU/GLib stack. These changes can affect rendering and GUI behavior; build success alone does not establish x86/ARM output equivalence.

## Version substitutions

Only changed or replaced source pins are listed below. Unlisted source requirements retain their versions; the final ARM snapshot also includes additional solver-selected dependencies. `_libgcc_mutex` is an x86/defaults implementation package and is omitted; the linker package changes from `ld_impl_linux-64` to `ld_impl_linux-aarch64`.

| Package | x86 snapshot | ARM requirement | Reason |
| --- | --- | --- | --- |
| `alsa-lib` | 1.2.13 | 1.2.15.3 | Required by the compatible GTK4/wx/Qt5 native-library stack. |
| `c-ares` | 1.34.4 | 1.34.5 | Required by libnghttp2 1.67.0. |
| `cairo` | 1.18.2 | 1.18.4 | Required by the compatible GTK4/wx/Qt5 native-library stack. |
| `dbus` | 1.13.6 | 1.16.2 | Required by the compatible GTK4/wx/Qt5 native-library stack. |
| `expat` | 2.6.4 | 2.7.3 | Match libexpat required by the ARM GTK4, HarfBuzz and Qt5 builds. |
| `freetype` | 2.12.1 | 2.14.1 | Required by the compatible GTK4/wx/Qt5 native-library stack. |
| `gdk-pixbuf` | 2.42.12 | 2.44.5 | Required by the compatible GTK4/wx/Qt5 native-library stack. |
| `glib` | 2.82.2 | 2.86.4 | Required by the compatible GTK4/wx/Qt5 native-library stack. |
| `glib-tools` | 2.82.2 | 2.86.4 | Required by the compatible GTK4/wx/Qt5 native-library stack. |
| `graphite2` | 1.3.13 | 1.3.14 | Required by the compatible GTK4/wx/Qt5 native-library stack. |
| `gst-plugins-base` | 1.24.7 | 1.26.10 | Required by the compatible GTK4/wx/Qt5 native-library stack. |
| `gstreamer` | 1.24.7 | 1.26.10 | Required by the compatible GTK4/wx/Qt5 native-library stack. |
| `gtk4` | 4.14.1 | 4.20.3 | 4.14.1 is absent from the ARM mirror; 4.20.3 is the earliest available version. |
| `harfbuzz` | 10.3.0 | 12.3.2 | Required by the compatible GTK4/wx/Qt5 native-library stack. |
| `icu` | 75.1 | 78.2 | Required by the compatible GTK4/wx/Qt5 native-library stack. |
| `libarchive` | 3.7.7 | 3.8.2 | The old build requires libxml2 <2.14; use a build compatible with the GTK4 stack. |
| `libclang13` | 19.1.7 | 21.1.8 | Required by the compatible GTK4/wx/Qt5 native-library stack. |
| `libcurl` | 8.12.1 | 8.17.0 | Required by the wxWidgets build compatible with the GTK4 stack. |
| `libdeflate` | 1.23 | 1.25 | Required by the compatible GTK4/wx/Qt5 native-library stack. |
| `libdrm` | 2.4.124 | 2.4.125 | Required by the compatible GTK4/wx/Qt5 native-library stack. |
| `libexpat` | 2.6.4 | 2.7.3 | The available GTK4 4.20.3 stack needs HarfBuzz 12.3.2, which requires libexpat >=2.7.3. |
| `libffi` | 3.4.6 | 3.5.2 | GLib 2.86.4, required by the available ARM GTK4 and Graphene builds, requires libffi >=3.5.2,<3.6. |
| `libglib` | 2.82.2 | 2.86.4 | Required by the compatible GTK4/wx/Qt5 native-library stack. |
| `libjpeg-turbo` | 3.0.0 | 3.1.2 | Required by the compatible GTK4/wx/Qt5 native-library stack. |
| `liblzma` | 5.6.4 | 5.8.2 | GDK-Pixbuf 2.44.5, required by GTK4 4.20.3, requires liblzma >=5.8.2. |
| `libnghttp2` | 1.64.0 | 1.67.0 | Required by libcurl 8.17.0. |
| `libntlm` | 1.8 | 1.4 | 1.8 is absent from the ARM mirror; 1.4 is the available version. |
| `libopus` | 1.3.1 | 1.5.2 | Required by the compatible GTK4/wx/Qt5 native-library stack. |
| `libpng` | 1.6.47 | 1.6.55 | Required by the compatible GTK4/wx/Qt5 native-library stack. |
| `libpq` | 17.4 | 18.1 | Required by the compatible GTK4/wx/Qt5 native-library stack. |
| `librsvg` | 2.58.4 | 2.60.2 | Required by the compatible GTK4/wx/Qt5 native-library stack. |
| `libsqlite` | 3.49.1 | 3.51.2 | The Qt5 5.15.15 build compatible with the GTK4 ICU 78 stack requires libsqlite >=3.51.2. |
| `libtiff` | 4.7.0 | 4.7.1 | Required by the compatible GTK4/wx/Qt5 native-library stack. |
| `libwebp-base` | 1.5.0 | 1.6.0 | Required by the compatible GTK4/wx/Qt5 native-library stack. |
| `libxkbcommon` | 1.8.0 | 1.13.1 | Required by the compatible GTK4/wx/Qt5 native-library stack. |
| `libxml2` | 2.13.6 | 2.14.6 | Required by the newer libxkbcommon build used by GTK4 and Qt5. |
| `nettle` | 3.9.1 | 3.10.1 | Required by the GnuTLS build compatible with p11-kit 0.25.3. |
| `nspr` | 4.36 | 4.38 | Required by the compatible GTK4/wx/Qt5 native-library stack. |
| `nss` | 3.108 | 3.118 | Required by the compatible GTK4/wx/Qt5 native-library stack. |
| `openldap` | 2.6.9 | 2.6.10 | Required by the compatible GTK4/wx/Qt5 native-library stack. |
| `openssl` | 3.4.1 | 3.5.5 | The Qt5 5.15.15 build compatible with ICU 78 requires OpenSSL >=3.5.5. |
| `p11-kit` | 0.24.1 | 0.25.3 | Use a build compatible with the newer libffi runtime. |
| `pango` | 1.56.1 | 1.56.4 | Required by the compatible GTK4/wx/Qt5 native-library stack. |
| `pcre2` | 10.44 | 10.47 | Required by the compatible GTK4/wx/Qt5 native-library stack. |
| `pixman` | 0.44.2 | 0.46.4 | Required by the compatible GTK4/wx/Qt5 native-library stack. |
| `psutil` | 5.9.0 | 5.9.0 (pip) | Keep 5.9.0 through pip; Conda has no CPython 3.11 ARM build at that version. |
| `wayland` | 1.23.1 | 1.24.0 | Required by the compatible GTK4/wx/Qt5 native-library stack. |
| `wxpython` | 4.2.2 | 4.2.3 | 4.2.2 is absent from the ARM mirror; 4.2.3 is the earliest available version. |
| `wxwidgets` | 3.2.6 | 3.2.8.1 | Required by the ARM wxPython 4.2.3 build. |
| `xorg-libsm` | 1.2.5 | 1.2.6 | Required by the compatible GTK4/wx/Qt5 native-library stack. |
| `xorg-libx11` | 1.8.11 | 1.8.13 | Required by the compatible GTK4/wx/Qt5 native-library stack. |
| `xorg-libxcomposite` | 0.4.6 | 0.4.7 | Required by the compatible GTK4/wx/Qt5 native-library stack. |
| `xorg-libxext` | 1.3.6 | 1.3.7 | Required by the compatible GTK4/wx/Qt5 native-library stack. |
| `xorg-libxfixes` | 6.0.1 | 6.0.2 | Required by the compatible GTK4/wx/Qt5 native-library stack. |
| `xorg-libxinerama` | 1.1.5 | 1.1.6 | Required by the compatible GTK4/wx/Qt5 native-library stack. |
| `xorg-libxrandr` | 1.5.4 | 1.5.5 | Required by the compatible GTK4/wx/Qt5 native-library stack. |
| `xorg-libxxf86vm` | 1.1.6 | 1.1.7 | Required by the compatible GTK4/wx/Qt5 native-library stack. |
| `zstd` | 1.5.6 | 1.5.7 | The compatible Qt5, libtiff and libarchive builds require Zstandard >=1.5.7. |

## Rebuild

`../amd64/Dockerfile` and `../amd64/environment.yml` preserve the original x86 inputs. `environment.yml` records exact Conda versions/builds and pip versions after an ARM build and a second rebuild from those pins. `Dockerfile` embeds the ARM snapshot.

```bash
dockerfile-gen-arm64 --instance_ids matplotlib__matplotlib-25960
```

The normal command reuses the saved snapshot. Add `--refresh-lock` to rebuild and verify those pins. `--relock-native` reapplies the shared profile plus this task’s native overrides, retains the saved ARM application/GUI versions, and resolves build variants again. Keep the ARM snapshot: native overrides alone do not encode the GUI version substitutions or the Conda-to-pip/package replacements.

## Validation

Validated on ARM64 on 2026-11-02. Both the initial build and a second build from the frozen snapshot succeeded. The exported Conda/pip pins and all third-party Python distribution versions matched exactly. Both images use the task’s original base commit, with Git remotes removed. Runtime checks below used the initial resolved image.

- Task baseline: **137 passed**, one expected task regression failed, 7 SVG comparisons skipped because Inkscape is absent.
- Applying the supplied `../gold.patch` in a disposable container makes the regression test pass.
- Rendering checks passed for: `Agg`, `Cairo`, `GTK3Agg`, `GTK3Cairo`, `GTK4Agg`, `GTK4Cairo`, `QtAgg`, `QtCairo`, `TkAgg`, `TkCairo`, `WXAgg`, `WXCairo`, `WebAgg`, `nbAgg`.
- GUI rendering used Xvfb in a temporary verification image, launched with `docker run --init`. Xvfb is not added to the task image.
- The generator suite passed all 35 tests; task overrides preserve the repaired version constraints when relocking.

The complete `test_figure.py` module was used, matching `../eval.sh`, because four parameterized test IDs in the supplied `../tests.json` are truncated at spaces. The full module includes all 137 expected passing tests.
