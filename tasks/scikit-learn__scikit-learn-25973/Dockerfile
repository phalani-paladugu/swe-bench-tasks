# syntax=docker/dockerfile:1
FROM --platform=linux/arm64 ubuntu:22.04

ARG DEBIAN_FRONTEND=noninteractive
ENV TZ=Etc/UTC

RUN apt update && apt install -y \
wget \
git \
build-essential \
libffi-dev \
libtiff-dev \
python3 \
python3-pip \
python-is-python3 \
jq \
curl \
ca-certificates \
bzip2 \
locales \
locales-all \
tzdata \
&& rm -rf /var/lib/apt/lists/*

# Install Conda from the internal mirror.
ARG ARTIFACTORY_HOST=us-west-2.artifactory.aws.arm.com
ENV CONDARC=/etc/conda/condarc

RUN <<'BOOTSTRAP_CONDA'
set -eu
mkdir -p /etc/conda /tmp/swebench-micromamba
cat > /etc/conda/condarc <<CONDARC_CONFIG
channel_alias: https://${ARTIFACTORY_HOST}/artifactory/api/conda/
default_channels:
  - conda-forge
channels:
  - defaults
CONDARC_CONFIG

curl -fSL --retry 3 \
    "https://${ARTIFACTORY_HOST}/artifactory/conda-forge/linux-aarch64/micromamba-2.1.0-0.tar.bz2" \
    -o /tmp/swebench-micromamba/micromamba.tar.bz2
tar -xjf /tmp/swebench-micromamba/micromamba.tar.bz2 \
    -C /tmp/swebench-micromamba bin/micromamba
/tmp/swebench-micromamba/bin/micromamba \
    --rc-file /etc/conda/condarc create -y \
    -p /opt/miniconda3 \
    --override-channels -c conda-forge \
    mamba \
    conda
rm -rf /tmp/swebench-micromamba
BOOTSTRAP_CONDA

# Add conda to PATH
ENV PATH=/opt/miniconda3/bin:$PATH
# Add conda to shell startup scripts like .bashrc (DO NOT REMOVE THIS)
RUN conda init --all

RUN adduser --disabled-password --gecos 'dog' nonroot

RUN <<EOF_327c334cc053
#!/bin/bash
set -euxo pipefail
source /opt/miniconda3/bin/activate
cat > /root/environment.yml <<'EOF_30cee387a42b'
name: testbed
channels:
  - conda-forge
dependencies:
  - _openmp_mutex=4.5=20_gnu
  - alsa-lib=1.2.16.1=he30d5cf_0
  - blas=1.0=noblas
  - bottleneck=1.4.2=py39h776a37c_0
  - brotli-bin=1.0.9=h4e544f5_9
  - brotli=1.0.9=h4e544f5_9
  - bzip2=1.0.8=h4777abc_10
  - c-ares=1.32.3=h68df207_0
  - ca-certificates=2024.12.14=hcefe29a_0
  - cairo=1.18.2=h83712da_1
  - certifi=2025.8.3=pyhd8ed1ab_0
  - colorama=0.4.6=pyhd8ed1ab_1
  - contourpy=1.3.0=py39hbd2ca3f_2
  - cycler=0.11.0=pyhd8ed1ab_0
  - cyrus-sasl=2.1.28=h6c5dea3_0
  - cython=3.0.7=py39h387a81e_0
  - dbus=1.13.6=h12b9eeb_3
  - exceptiongroup=1.2.0=pyhd8ed1ab_2
  - expat=2.6.4=h5ad3122_0
  - font-ttf-dejavu-sans-mono=2.37=hab24e00_0
  - font-ttf-inconsolata=3.000=h77eed37_0
  - font-ttf-source-code-pro=2.038=h77eed37_0
  - font-ttf-ubuntu=0.83=h77eed37_3
  - fontconfig=2.15.0=h8dda3cd_1
  - fonts-conda-ecosystem=1=0
  - fonts-conda-forge=1=hc364b38_1
  - fonttools=4.51.0=py39h898b7ef_0
  - freetype=2.12.1=hf0a5ef3_2
  - glib-tools=2.82.2=h78ca943_1
  - glib=2.82.2=h09e00fb_1
  - graphite2=1.3.15=h7ac5ae9_1
  - gst-plugins-base=1.24.7=h570c1df_0
  - gstreamer=1.24.7=h37d20eb_0
  - harfbuzz=10.4.0=hb5e3f52_0
  - icu=75.1=hf9b3779_0
  - importlib-resources=6.4.0=pyhd8ed1ab_0
  - importlib_resources=6.4.0=pyhd8ed1ab_0
  - iniconfig=1.1.1=pyh9f0ad1d_0
  - joblib=1.4.2=pyhd8ed1ab_1
  - keyutils=1.6.3=h86ecc28_0
  - kiwisolver=1.4.4=py39h110580c_1
  - krb5=1.21.3=h50a48e9_0
  - lame=4.0=h7ce06ba_1
  - lcms2=2.16=h922389a_0
  - ld_impl_linux-aarch64=2.40=h9fc2d93_7
  - lerc=4.0.0=hfdc4d58_1
  - libabseil=20240116.2=cxx17_h0a1ffab_1
  - libasprintf=0.25.1=hfbb2a65_1
  - libblas=3.9.0=1_h86c2bf4_netlib
  - libbrotlicommon=1.0.9=h4e544f5_9
  - libbrotlidec=1.0.9=h4e544f5_9
  - libbrotlienc=1.0.9=h4e544f5_9
  - libcap=2.78=hfcc8634_1
  - libcblas=3.9.0=12_h8effc92_netlib
  - libclang-cpp19.1=19.1.7=default_he95a3c9_9
  - libclang13=19.1.4=default_h4390ef5_0
  - libclang=19.1.4=default_he324ac1_0
  - libcups=2.3.3=h5cdc715_5
  - libcurl=8.11.1=h6702fde_0
  - libdeflate=1.22=h86ecc28_0
  - libdrm=2.4.127=he30d5cf_1
  - libedit=3.1.20240808=pl5321h976ea20_0
  - libegl=1.7.0=hd24410f_5
  - libev=4.33=h80f16a2_3
  - libevent=2.1.12=h4ba1bb4_1
  - libexpat=2.6.4=h5ad3122_0
  - libffi=3.4.6=he21f813_1
  - libflac=1.5.0=h5ad3122_0
  - libgcc-ng=14.2.0=he9431aa_2
  - libgcc=14.2.0=he277a41_2
  - libgettextpo=0.25.1=h5ad3122_0
  - libgfortran-ng=14.2.0=he9431aa_2
  - libgfortran5=14.2.0=hb6113d0_2
  - libgfortran=14.2.0=he9431aa_2
  - libgl=1.7.0=hd24410f_5
  - libglib=2.82.2=hc486b8e_1
  - libglvnd=1.7.0=hd24410f_5
  - libglx=1.7.0=hd24410f_5
  - libgomp=14.2.0=he277a41_2
  - libiconv=1.17=h31becfc_2
  - libjpeg-turbo=3.0.0=h31becfc_1
  - liblapack=3.9.0=12_ha9b52fb_netlib
  - libllvm14=14.0.6=h966f666_4
  - libllvm19=19.1.7=h2edbd07_1
  - liblzma-devel=5.6.3=h86ecc28_1
  - liblzma=5.6.3=h86ecc28_1
  - libnghttp2=1.64.0=hc8609a4_0
  - libnsl=2.0.1=h86ecc28_1
  - libntlm=1.4=hf897c2e_1002
  - libogg=1.3.5=h86ecc28_1
  - libopenblas=0.3.28=pthreads_h9d3fd7e_1
  - libopus=1.6.1=h80f16a2_0
  - libpciaccess=0.19=he30d5cf_1
  - libpng=1.6.44=hc4a20ef_0
  - libpq=17.2=h081282e_0
  - libprotobuf=4.25.3=hea2c3fa_1
  - libsndfile=1.2.2=h7354dbf_3
  - libsqlite=3.47.0=hc4a20ef_1
  - libssh2=1.11.1=h18c354c_0
  - libstdcxx-ng=14.2.0=hf1166c9_2
  - libstdcxx=14.2.0=h3f4de04_2
  - libsystemd0=261.2=hb290c7d_0
  - libtiff=4.7.0=hca96517_2
  - libuuid=2.38.1=hb4cce97_0
  - libvorbis=1.3.7=h7ac5ae9_2
  - libwebp-base=1.4.0=h31becfc_0
  - libxcb=1.17.0=h262b8f6_0
  - libxcrypt=4.4.38=h80f16a2_0
  - libxkbcommon=1.7.0=h46f2afe_1
  - libxml2=2.13.5=h2e0c361_1
  - libzlib=1.3.1=h86ecc28_2
  - lz4-c=1.9.4=hd600fc2_0
  - matplotlib-base=3.9.2=py39hd333c8e_2
  - mpg123=1.33.7=h2b27223_0
  - munkres=1.1.4=pyhd8ed1ab_1
  - mysql-client=9.0.1=h0c23661_0
  - mysql-common=9.0.1=h940b476_0
  - mysql-devel=9.0.1=h940b476_0
  - mysql-libs=9.0.1=h0c23661_0
  - mysql-server=9.0.1=hf07080c_0
  - mysql=9.0.1=hd7597ea_0
  - ncurses=6.5=ha32ae93_3
  - nspr=4.40=h3ad9384_0
  - nss=3.107=hcffee33_0
  - numexpr=2.10.1=py39h83cdc7d_3
  - openjpeg=2.5.2=h0d9d63b_0
  - openldap=2.6.8=h50f9a67_0
  - openssl=3.5.0=hd08dc88_1
  - packaging=24.2=pyhd8ed1ab_2
  - pandas=2.2.3=py39h53ba5a5_3
  - pcre2=10.44=hf4ec17f_2
  - pillow=11.0.0=py39hb20fde8_0
  - pip=24.2=pyh8b19718_1
  - pixman=0.46.4=h7ac5ae9_3
  - pluggy=1.5.0=pyhd8ed1ab_1
  - ply=3.11=pyhd8ed1ab_3
  - pthread-stubs=0.4=he30d5cf_1003
  - pulseaudio-client=17.0=h729494f_0
  - pyparsing=3.2.0=pyhd8ed1ab_2
  - pyqt5-sip=12.13.0=py39h7dbf29c_1
  - pyqt=5.15.10=py39hfe314c4_1
  - pytest=7.4.4=pyhd8ed1ab_0
  - python-dateutil=2.9.0.post0=pyhe01879c_2
  - python-tzdata=2023.3=pyhd8ed1ab_0
  - python=3.9.21=hb97c71e_1_cpython
  - python_abi=3.9=9_cp39
  - pytz=2024.1=pyhd8ed1ab_0
  - qhull=2020.2=h70be974_5
  - qt-main=5.15.15=hbd72f34_1
  - readline=8.2=h8382b9d_2
  - scipy=1.13.0=py39hb921187_1
  - setuptools=75.1.0=pyhd8ed1ab_0
  - sip=6.7.12=py39he8647fe_0
  - six=1.16.0=pyhd8ed1ab_1
  - sqlite=3.47.0=h578a6b9_1
  - threadpoolctl=3.5.0=pyhc1e730c_0
  - tk=8.6.13=noxft_h0dc03b3_103
  - toml=0.10.2=pyhd8ed1ab_1
  - tomli=2.0.1=pyhd8ed1ab_0
  - tornado=6.4.2=py39h3e3acee_0
  - tzdata=2024b=hc8b5060_0
  - unicodedata2=15.1.0=py39h060674a_1
  - wheel=0.44.0=pyhd8ed1ab_0
  - xcb-util-image=0.4.0=h5c728e9_2
  - xcb-util-keysyms=0.4.1=h5c728e9_0
  - xcb-util-renderutil=0.3.10=h5c728e9_0
  - xcb-util-wm=0.4.2=h5c728e9_0
  - xcb-util=0.4.1=hca56bd8_2
  - xkeyboard-config=2.48=h80f16a2_0
  - xorg-libice=1.1.2=h80f16a2_0
  - xorg-libsm=1.2.6=h0808dbd_0
  - xorg-libx11=1.8.13=h63a1b12_1
  - xorg-libxau=1.0.12=he30d5cf_2
  - xorg-libxdamage=1.1.6=h86ecc28_0
  - xorg-libxdmcp=1.1.5=he30d5cf_2
  - xorg-libxext=1.3.7=he30d5cf_0
  - xorg-libxfixes=6.0.2=he30d5cf_0
  - xorg-libxrender=0.9.12=he30d5cf_1
  - xorg-libxxf86vm=1.1.7=he30d5cf_0
  - xorg-xf86vidmodeproto=2.3.1=h57736b2_1005
  - xz-gpl-tools=5.6.3=h2dbfc1b_1
  - xz-tools=5.6.3=h86ecc28_1
  - xz=5.6.3=h2dbfc1b_1
  - zipp=3.21.0=pyhd8ed1ab_1
  - zlib=1.3.1=h86ecc28_2
  - zstd=1.5.6=h02f22dd_0
  - pip:
      - numpy==1.26.4
EOF_30cee387a42b
conda env create --file /root/environment.yml
EOF_327c334cc053

RUN echo "source /opt/miniconda3/etc/profile.d/conda.sh && conda activate testbed" > /root/.bashrc

RUN <<EOF_24a0ef8dfc74
#!/bin/bash
set -euxo pipefail
git clone -o origin --single-branch https://github.com/scikit-learn/scikit-learn /testbed
cd /testbed
git reset --hard 10dbc142bd17ccf7bd38eec2ac04b52ce0d1009e
git remote remove origin
TARGET_TIMESTAMP=$(git show -s --format=%ci 10dbc142bd17ccf7bd38eec2ac04b52ce0d1009e)
TARGET_EPOCH=$(git show -s --format=%ct 10dbc142bd17ccf7bd38eec2ac04b52ce0d1009e)
for tag in $(git tag -l); do TAG_EPOCH=$(git log -1 --format=%ct "$tag" 2>/dev/null || echo 0); if [ "${TAG_EPOCH:-0}" -gt "$TARGET_EPOCH" ]; then git tag -d "$tag" >/dev/null 2>&1 || true; fi; done
git branch | grep -v '^\*' | xargs -r git branch -D || true
git reflog expire --expire=now --all
git gc --prune=now --aggressive
AFTER_TIMESTAMP=$(date -d "$TARGET_TIMESTAMP + 1 second" '+%Y-%m-%d %H:%M:%S')
COMMIT_COUNT=$(git log --oneline --all --since="$AFTER_TIMESTAMP" | wc -l)
[ "$COMMIT_COUNT" -eq 0 ] || exit 1
chmod -R 777 /testbed
cd - || true
source /opt/miniconda3/bin/activate
conda activate testbed
echo "Current environment: $CONDA_DEFAULT_ENV"
cd /testbed
python -m pip install -v --no-use-pep517 --no-build-isolation -e .

# Configure git
git config --global user.email setup@swebench.com
git config --global user.name SWE-bench
git commit --allow-empty -am SWE-bench
EOF_24a0ef8dfc74

WORKDIR /testbed/
