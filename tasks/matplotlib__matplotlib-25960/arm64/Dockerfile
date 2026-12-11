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

RUN <<EOF_0d44f87851e0
#!/bin/bash
set -euxo pipefail
source /opt/miniconda3/bin/activate
cat > /root/environment.yml <<'EOF_1277ecd255b4'
name: testbed
channels:
  - conda-forge
dependencies:
  - _openmp_mutex=4.5=20_gnu
  - accessible-pygments=0.0.5=pyhd8ed1ab_1
  - adwaita-icon-theme=47.0=unix_0
  - alabaster=1.0.0=pyhd8ed1ab_1
  - alsa-lib=1.2.15.3=he30d5cf_0
  - asttokens=3.0.0=pyhd8ed1ab_1
  - at-spi2-atk=2.38.0=h1f2db35_3
  - at-spi2-core=2.40.3=h1f2db35_0
  - atk-1.0=2.38.0=hedc4a1f_2
  - attr=2.5.1=h4e544f5_1
  - attrs=25.1.0=pyh71513ae_0
  - babel=2.17.0=pyhd8ed1ab_0
  - beautifulsoup4=4.13.3=pyha770c72_0
  - black=24.10.0=py311hec3470c_0
  - blas-devel=3.9.0=31_h9678261_openblas
  - blas=2.131=openblas
  - bleach-with-css=6.2.0=h82add2a_4
  - bleach=6.2.0=pyh29332c3_4
  - bottleneck=1.4.2=py311hec9beba_0
  - brotli-bin=1.1.0=he30d5cf_4
  - brotli-python=1.0.9=py311h5a24a75_8
  - brotli=1.1.0=he30d5cf_4
  - bzip2=1.0.8=h4777abc_10
  - c-ares=1.34.5=h86ecc28_0
  - ca-certificates=2025.1.31=hbd8a1cb_1
  - cairo=1.18.4=h0b6afd8_1
  - cairocffi=1.7.1=pyhcf101f3_2
  - certifi=2025.1.31=pyhd8ed1ab_0
  - cffi=1.17.1=py311h14e8bb7_0
  - cfgv=3.3.1=pyhd8ed1ab_1
  - charset-normalizer=3.4.1=pyhd8ed1ab_0
  - click=8.1.8=pyh707e725_0
  - colorama=0.4.6=pyhd8ed1ab_1
  - colorspacious=1.1.2=pyhecae5ae_1
  - comm=0.2.2=pyhd8ed1ab_1
  - coverage=7.6.9=py311ha09ea12_0
  - cyrus-sasl=2.1.27=hf6b2984_7
  - dbus=1.16.2=h70963c4_1
  - debugpy=1.8.11=py311h89d996e_0
  - decorator=5.2.1=pyhd8ed1ab_0
  - defusedxml=0.7.1=pyhd8ed1ab_0
  - distlib=0.3.9=pyhd8ed1ab_1
  - docutils=0.21.2=pyhd8ed1ab_1
  - elfutils=0.192=h0cb5969_2
  - epoxy=1.5.10=he30d5cf_2
  - exceptiongroup=1.2.2=pyhd8ed1ab_1
  - execnet=2.1.1=pyhd8ed1ab_1
  - executing=2.1.0=pyhd8ed1ab_1
  - expat=2.7.3=hfae3067_0
  - filelock=3.17.0=pyhd8ed1ab_0
  - flake8-docstrings=1.7.0=pyhd8ed1ab_0
  - flake8=7.1.2=pyhd8ed1ab_0
  - font-ttf-dejavu-sans-mono=2.37=hab24e00_0
  - font-ttf-inconsolata=3.000=h77eed37_0
  - font-ttf-source-code-pro=2.038=h77eed37_0
  - font-ttf-ubuntu=0.83=h77eed37_3
  - fontconfig=2.15.0=h8dda3cd_1
  - fonts-conda-ecosystem=1=0
  - fonts-conda-forge=1=hc364b38_1
  - freetype=2.14.1=h8af1aa0_0
  - fribidi=1.0.10=hb9de7d4_0
  - gdk-pixbuf=2.44.5=h90308e0_1
  - gettext-tools=0.23.1=h5ad3122_0
  - gettext=0.23.1=h5ad3122_0
  - glib-tools=2.86.4=hc87f4d4_1
  - glib=2.86.4=hc66a092_1
  - gmp=6.3.0=h4d6b352_3
  - gnutls=3.8.9=h20ded8c_2
  - graphite2=1.3.14=hfae3067_2
  - graphviz=12.2.1=h044d27a_1
  - gst-plugins-base=1.26.10=hae777ca_0
  - gstreamer=1.26.10=hc24f651_0
  - gtk3=3.24.43=hd0cad38_4
  - gtk4=4.20.3=h726fb20_2
  - gts=0.7.6=he293c15_4
  - h2=4.2.0=pyhd8ed1ab_0
  - harfbuzz=12.3.2=h1134a53_0
  - hicolor-icon-theme=0.17=h22914b5_3
  - hpack=4.1.0=pyhd8ed1ab_0
  - hyperframe=6.1.0=pyhd8ed1ab_0
  - icu=78.2=hcab7f73_0
  - identify=2.6.8=pyhd8ed1ab_0
  - idna=3.10=pyhd8ed1ab_1
  - imagesize=1.4.1=pyhd8ed1ab_1
  - importlib-metadata=8.6.1=pyha770c72_0
  - importlib-resources=6.5.2=pyhd8ed1ab_0
  - importlib_resources=6.5.2=pyhd8ed1ab_0
  - iniconfig=2.0.0=pyhd8ed1ab_1
  - ipykernel=6.29.5=pyh3099207_0
  - ipython=8.32.0=pyh907856f_0
  - ipywidgets=8.1.5=pyhd8ed1ab_1
  - jedi=0.19.2=pyhd8ed1ab_1
  - jinja2=3.1.5=pyhd8ed1ab_0
  - jsonschema-specifications=2024.10.1=pyhd8ed1ab_1
  - jsonschema=4.23.0=pyhd8ed1ab_1
  - jupyter_client=8.6.3=pyhd8ed1ab_1
  - jupyter_core=5.7.2=pyh31011fe_1
  - jupyterlab_pygments=0.3.0=pyhd8ed1ab_2
  - jupyterlab_widgets=3.0.13=pyhd8ed1ab_1
  - keyutils=1.6.1=h4e544f5_0
  - krb5=1.21.3=h50a48e9_0
  - lame=3.100=h4e544f5_1003
  - lcms2=2.17=hc88f144_0
  - ld_impl_linux-aarch64=2.43=h5e2c951_5
  - lerc=4.0.0=hfdc4d58_1
  - libarchive=3.8.2=gpl_hd746d8a_100
  - libasprintf-devel=0.23.1=h5e0f5ae_0
  - libasprintf=0.23.1=h5e0f5ae_0
  - libblas=3.9.0=31_h1a9f1db_openblas
  - libbrotlicommon=1.1.0=he30d5cf_4
  - libbrotlidec=1.1.0=he30d5cf_4
  - libbrotlienc=1.1.0=he30d5cf_4
  - libcap=2.71=h51d75a7_0
  - libcblas=3.9.0=31_hab92f65_openblas
  - libclang-cpp19.1=19.1.7=default_he95a3c9_9
  - libclang-cpp21.1=21.1.8=default_hd3644b0_5
  - libclang13=21.1.8=default_ha7da57a_5
  - libcups=2.3.3=h5cdc715_5
  - libcurl=8.17.0=h7bfdcfb_1
  - libdeflate=1.25=hfa851ae_1
  - libdrm=2.4.125=he30d5cf_1
  - libedit=3.1.20250104=pl5321h976ea20_0
  - libegl-devel=1.7.0=hd24410f_5
  - libegl=1.7.0=hd24410f_5
  - libev=4.33=h80f16a2_3
  - libevent=2.1.12=h4ba1bb4_1
  - libexpat=2.7.3=hfae3067_0
  - libffi=3.5.2=h376a255_0
  - libflac=1.4.3=h2f0025b_0
  - libfreetype6=2.14.1=hdae7a39_0
  - libfreetype=2.14.1=h8af1aa0_0
  - libgcc-ng=14.2.0=he9431aa_2
  - libgcc=14.2.0=he277a41_2
  - libgcrypt-lib=1.11.0=h86ecc28_2
  - libgd=2.3.3=h88aa843_12
  - libgettextpo-devel=0.23.1=h5ad3122_0
  - libgettextpo=0.23.1=h5ad3122_0
  - libgfortran5=14.2.0=hb6113d0_2
  - libgfortran=14.2.0=he9431aa_2
  - libgirepository=1.82.0=hdbe9fd5_0
  - libgl-devel=1.7.0=hd24410f_5
  - libgl=1.7.0=hd24410f_5
  - libglib=2.86.4=hf53f6bf_1
  - libglu=9.0.3=h5ad3122_1
  - libglvnd=1.7.0=hd24410f_5
  - libglx-devel=1.7.0=hd24410f_5
  - libglx=1.7.0=hd24410f_5
  - libgomp=14.2.0=he277a41_2
  - libgpg-error=1.51=h05609ea_1
  - libgraphene=1.10.8=hd550219_1
  - libiconv=1.18=h90929bb_2
  - libidn2=2.3.7=h31becfc_0
  - libjpeg-turbo=3.1.2=he30d5cf_0
  - liblapack=3.9.0=31_h411afd4_openblas
  - liblapacke=3.9.0=31_hc659ca5_openblas
  - libllvm19=19.1.7=hfd2ba90_2
  - libllvm21=21.1.8=hfd2ba90_0
  - liblzma=5.8.2=he30d5cf_0
  - libmicrohttpd=1.0.1=hbc975ca_1
  - libmpdec=4.0.0=he30d5cf_2
  - libnghttp2=1.67.0=ha888d0e_0
  - libnsl=2.0.1=h86ecc28_1
  - libntlm=1.4=hf897c2e_1002
  - libogg=1.3.5=h86ecc28_1
  - libopenblas=0.3.29=pthreads_h9d3fd7e_0
  - libopengl=1.7.0=hd24410f_5
  - libopus=1.5.2=h86ecc28_0
  - libpciaccess=0.18=h86ecc28_0
  - libpng=1.6.55=h1abf092_0
  - libpq=18.1=hf8816c8_3
  - librsvg=2.60.2=h8171147_0
  - libsndfile=1.2.2=h79657aa_1
  - libsodium=1.0.20=h68df207_0
  - libsqlite=3.51.2=h10b116e_0
  - libssh2=1.11.1=h18c354c_0
  - libstdcxx-ng=14.2.0=hf1166c9_2
  - libstdcxx=14.2.0=h3f4de04_2
  - libsystemd0=257.3=h27834fc_0
  - libtasn1=4.20.0=he30d5cf_1
  - libtiff=4.7.1=hdb009f0_1
  - libunistring=0.9.10=hf897c2e_0
  - libuuid=2.38.1=hb4cce97_0
  - libvorbis=1.3.7=h7ac5ae9_2
  - libwebp-base=1.6.0=ha2e29f5_1
  - libxcb=1.17.0=h262b8f6_0
  - libxcrypt=4.4.36=h80f16a2_2
  - libxkbcommon=1.13.1=h3c6a4c8_0
  - libxml2-16=2.14.6=h79dcc73_3
  - libxml2=2.14.6=h825857f_3
  - libzlib=1.3.1=h86ecc28_2
  - lz4-c=1.10.0=h5ad3122_1
  - lzo=2.10=h80f16a2_1002
  - markupsafe=3.0.2=py311ha09ea12_1
  - matplotlib-inline=0.2.2=pyhd8ed1ab_0
  - mccabe=0.7.0=pyhd8ed1ab_1
  - mesalib=24.3.4=h1d34c93_1
  - mistune=3.1.2=pyhd8ed1ab_0
  - mpg123=1.32.9=h2b27223_0
  - munkres=1.1.4=pyhd8ed1ab_1
  - mypy_extensions=1.0.0=pyha770c72_1
  - mysql-common=9.0.1=h3f5c77f_6
  - mysql-libs=9.0.1=h11569fd_6
  - nbclient=0.10.2=pyhd8ed1ab_0
  - nbconvert-core=7.16.6=pyhcf101f3_1
  - nbconvert-pandoc=7.16.6=h7d6f222_1
  - nbconvert=7.16.6=hc388f54_1
  - nbformat=5.10.4=pyhd8ed1ab_1
  - ncurses=6.5=ha32ae93_3
  - nest-asyncio=1.6.0=pyhd8ed1ab_1
  - nettle=3.10.1=h52582f6_1
  - nodeenv=1.9.1=pyhd8ed1ab_1
  - nspr=4.38=h3ad9384_0
  - nss=3.118=h544fa81_0
  - numexpr=2.10.1=py311he2e3e98_3
  - numpydoc=1.8.0=pyhd8ed1ab_1
  - openblas=0.3.29=pthreads_h3a8cbd8_0
  - openjpeg=2.5.3=h5da879a_1
  - openldap=2.6.10=h30c48ee_0
  - openssl=3.5.5=h546c87b_1
  - p11-kit=0.25.3=h376a255_1
  - pandas=2.2.3=py311h848c333_3
  - pandoc=3.6.3=h8af1aa0_0
  - pandocfilters=1.5.0=pyhd8ed1ab_0
  - pango=1.56.4=he55ef5b_0
  - parso=0.8.4=pyhd8ed1ab_1
  - pathspec=0.12.1=pyhd8ed1ab_1
  - pcre2=10.47=hf841c20_0
  - pexpect=4.9.0=pyhd8ed1ab_1
  - pickleshare=0.7.5=pyhd8ed1ab_1004
  - pip=25.0=pyh8b19718_0
  - pixman=0.46.4=h7ac5ae9_3
  - pkgutil-resolve-name=1.3.10=pyhd8ed1ab_2
  - platformdirs=4.3.6=pyhd8ed1ab_1
  - pluggy=1.5.0=pyhd8ed1ab_1
  - ply=3.11=pyhd8ed1ab_3
  - pre-commit=4.1.0=pyha770c72_0
  - prompt-toolkit=3.0.50=pyha770c72_0
  - pthread-stubs=0.4=he30d5cf_1003
  - ptyprocess=0.7.0=pyhd8ed1ab_1
  - pulseaudio-client=17.0=h729494f_0
  - pure_eval=0.2.3=pyhd8ed1ab_1
  - pybind11-global=2.13.6=pyh217bc35_3
  - pybind11=2.13.6=pyhc790b64_3
  - pycairo=1.23.0=py311h4cff9d4_0
  - pycodestyle=2.12.1=pyhd8ed1ab_1
  - pycparser=2.22=pyh29332c3_1
  - pydata-sphinx-theme=0.16.1=pyhd8ed1ab_0
  - pydocstyle=6.3.0=pyhd8ed1ab_1
  - pyflakes=3.2.0=pyhd8ed1ab_1
  - pygments=2.19.1=pyhd8ed1ab_0
  - pygobject=3.50.0=py311h12a5ace_1
  - pyqt5-sip=12.13.0=py311h89d996e_1
  - pyqt=5.15.10=py311h315737d_1
  - pysocks=1.7.1=pyha55dd90_7
  - pytest-cov=6.0.0=pyhd8ed1ab_1
  - pytest-rerunfailures=15.0=pyhd8ed1ab_1
  - pytest-timeout=2.3.1=pyhd8ed1ab_2
  - pytest-xdist=3.6.1=pyhd8ed1ab_1
  - pytest=8.3.4=pyhd8ed1ab_1
  - python-fastjsonschema=2.21.1=pyhd8ed1ab_0
  - python-tzdata=2025.1=pyhd8ed1ab_0
  - python=3.11.11=h1683364_2_cpython
  - python_abi=3.11=9_cp311
  - pytz=2024.1=pyhd8ed1ab_0
  - pyyaml=6.0.2=py311h58d527c_2
  - pyzmq=26.2.0=py311h826da9f_3
  - qt-main=5.15.15=h912a755_7
  - readline=8.2=h8382b9d_2
  - referencing=0.36.2=pyh29332c3_0
  - requests=2.32.3=pyhd8ed1ab_1
  - roman-numerals-py=3.1.0=pyhd8ed1ab_0
  - rpds-py=0.22.3=py311h7270cec_0
  - setuptools_scm=8.2.0=hd8ed1ab_0
  - sip=6.7.12=py311h1bf5055_0
  - snowballstemmer=2.2.0=pyhd8ed1ab_1
  - soupsieve=2.5=pyhd8ed1ab_2
  - sphinx-copybutton=0.5.2=pyhd8ed1ab_1
  - sphinx-design=0.6.1=pyhd8ed1ab_2
  - sphinx-gallery=0.19.0=pyhd8ed1ab_0
  - sphinx=8.2.1=pyhd8ed1ab_0
  - sphinxcontrib-applehelp=2.0.0=pyhd8ed1ab_1
  - sphinxcontrib-devhelp=2.0.0=pyhd8ed1ab_1
  - sphinxcontrib-htmlhelp=2.1.0=pyhd8ed1ab_1
  - sphinxcontrib-jsmath=1.0.1=pyhd8ed1ab_1
  - sphinxcontrib-qthelp=2.0.0=pyhd8ed1ab_1
  - sphinxcontrib-serializinghtml=1.1.10=pyhd8ed1ab_1
  - stack_data=0.6.3=pyhd8ed1ab_1
  - tabulate=0.9.0=pyhcf101f3_3
  - tinycss2=1.4.0=pyhd8ed1ab_0
  - tk=8.6.13=noxft_h0dc03b3_103
  - toml=0.10.2=pyhcf101f3_3
  - tomli=2.2.1=pyhe01879c_2
  - tornado=6.4.2=py311h5487e9b_0
  - traitlets=5.14.3=pyhd8ed1ab_1
  - tzdata=2025a=h78e105d_0
  - ukkonen=1.0.1=py311hfca10b7_6
  - unicodedata2=15.1.0=py311ha879c10_1
  - urllib3=2.3.0=pyhd8ed1ab_0
  - virtualenv=20.29.2=pyhd8ed1ab_0
  - wayland=1.24.0=h4f8a99f_1
  - wcwidth=0.2.13=pyhd8ed1ab_1
  - webencodings=0.5.1=pyhd8ed1ab_3
  - wheel=0.45.1=pyhd8ed1ab_1
  - widgetsnbextension=4.0.13=pyhd8ed1ab_1
  - wxpython=4.2.3=py311hc131e7d_4
  - wxwidgets=3.2.8.1=hedc3297_2
  - xcb-util-image=0.4.0=h5c728e9_2
  - xcb-util-keysyms=0.4.1=h5c728e9_0
  - xcb-util-renderutil=0.3.10=h5c728e9_0
  - xcb-util-wm=0.4.2=h5c728e9_0
  - xcb-util=0.4.1=hca56bd8_2
  - xkeyboard-config=2.43=h86ecc28_0
  - xorg-libice=1.1.2=h80f16a2_0
  - xorg-libsm=1.2.6=h0808dbd_0
  - xorg-libx11=1.8.13=h63a1b12_1
  - xorg-libxau=1.0.12=he30d5cf_2
  - xorg-libxcomposite=0.4.7=he30d5cf_0
  - xorg-libxcursor=1.2.3=h86ecc28_0
  - xorg-libxdamage=1.1.6=h86ecc28_0
  - xorg-libxdmcp=1.1.5=he30d5cf_2
  - xorg-libxext=1.3.7=he30d5cf_0
  - xorg-libxfixes=6.0.2=he30d5cf_0
  - xorg-libxi=1.8.2=h57736b2_0
  - xorg-libxinerama=1.1.6=hfae3067_0
  - xorg-libxrandr=1.5.5=he30d5cf_0
  - xorg-libxrender=0.9.12=he30d5cf_1
  - xorg-libxshmfence=1.3.3=h86ecc28_0
  - xorg-libxtst=1.2.5=h57736b2_3
  - xorg-libxxf86vm=1.1.7=he30d5cf_0
  - xorg-xorgproto=2025.1=h80f16a2_1
  - yaml=0.2.5=h80f16a2_3
  - zeromq=4.3.5=hefbcea8_9
  - zipp=3.21.0=pyhd8ed1ab_1
  - zstandard=0.23.0=py311h19352d5_3
  - zstd=1.5.7=h85ac4a6_6
  - pip:
      - contourpy==1.1.0
      - cycler==0.11.0
      - deprecation==2.1.0
      - fonttools==4.42.1
      - ghostscript==0.7
      - kiwisolver==1.4.5
      - lxml==5.3.1
      - numpy==1.25.2
      - packaging==23.1
      - pikepdf==8.4.1
      - pillow==10.0.0
      - psutil==5.9.0
      - pyparsing==3.0.9
      - python-dateutil==2.8.2
      - setuptools-scm==7.1.0
      - setuptools==68.1.2
      - six==1.16.0
      - typing-extensions==4.7.1
EOF_1277ecd255b4
conda env create --file /root/environment.yml
EOF_0d44f87851e0

RUN echo "source /opt/miniconda3/etc/profile.d/conda.sh && conda activate testbed" > /root/.bashrc

RUN <<EOF_13e2d2c8ccd1
#!/bin/bash
set -euxo pipefail
git clone -o origin --single-branch https://github.com/matplotlib/matplotlib /testbed
cd /testbed
git reset --hard 1d0d255b79e84dfc9f2123c5eb85a842d342f72b
git remote remove origin
TARGET_TIMESTAMP=$(git show -s --format=%ci 1d0d255b79e84dfc9f2123c5eb85a842d342f72b)
TARGET_EPOCH=$(git show -s --format=%ct 1d0d255b79e84dfc9f2123c5eb85a842d342f72b)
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
apt-get -y update && apt-get -y upgrade && DEBIAN_FRONTEND=noninteractive apt-get install -y imagemagick ffmpeg libqhull-dev texlive texlive-latex-extra texlive-fonts-recommended texlive-xetex texlive-luatex cm-super dvipng
DEBIAN_FRONTEND=noninteractive apt-get install -y --allow-downgrades tzdata=2022a-0ubuntu1 || true
python -m pip install -e .

# Configure git
git config --global user.email setup@swebench.com
git config --global user.name SWE-bench
git commit --allow-empty -am SWE-bench
EOF_13e2d2c8ccd1

WORKDIR /testbed/
