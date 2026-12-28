%global cross_target m68k-amigaos
%global sdk_root %{_prefix}/%{cross_target}
%global ixemul_prefix %{sdk_root}/ixemul
%global agcc_tag v16.2-rc29
%global rc_tag m68k-amigaos-gcc-%{agcc_tag}
%global gitdate 20261225
%global shortcommit c191136f

# Target libraries are m68k AmigaOS archives and libraries; do not run host strip/debuginfo.
%global debug_package %{nil}
%global __os_install_post %{nil}

Name:           amigaos-m68k-ixemul
Version:        80.3^%{gitdate}git%{shortcommit}
Release:        1%{?dist}
Summary:        AmigaOS m68k ixemul C runtime SDK (-mcrt=ixemul)
License:        GPL-2.0-or-later AND BSD-3-Clause
URL:            https://github.com/AmigaPorts/ixemul
Source0:        https://github.com/AmigaPorts/ixemul/archive/refs/tags/%{rc_tag}/ixemul-%{rc_tag}.tar.gz
BuildArch:      noarch

BuildRequires:  amigaos-m68k-binutils >= 2.47^20261220git0f83cca5
BuildRequires:  amigaos-m68k-gcc >= 16.2.1b^20261224gitf4252cbc
BuildRequires:  amigaos-m68k-gcc-libs >= 16.2.1b^20261224gitf4252cbc
BuildRequires:  amigaos-m68k-libnix >= 4^20261222git796f3c37
BuildRequires:  amigaos-m68k-ndk >= 1:3.2
BuildRequires:  gawk
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  python3
BuildRequires:  rsync

%description
ixemul C runtime SDK (headers, startup code, stub libraries, and runtime
AmigaOS libraries) built from AmigaPorts/ixemul %{agcc_tag} (-mcrt=ixemul).


%prep
%autosetup -n ixemul-%{rc_tag}
find . -name '*.[ch]' -exec ./scripts/split-string-literals {} +
printf '%s\n' \
    'include Makefile' \
    'toolchain: gcc-ok $(base-targets) $(cpu-os-targets) $(cpu-fpu-os-targets)' \
    > toolchain.mk


%build
CC="%{cross_target}-gcc -mfp-ret-also-in-d0" \
CFLAGS="-Os" \
AR="%{cross_target}-ar" \
RANLIB="%{cross_target}-ranlib" \
LDFLAGS="-mcrt=nix20" \
./configure \
    --host=%{cross_target} \
    --prefix=%{ixemul_prefix} || { cat config.log; exit 1; }

make -f toolchain.mk toolchain CPU-FPU-TYPES="68000.soft-float 68020.68881"
make -C libsrc


%install
install -d -m 0755 \
    %{buildroot}%{ixemul_prefix}/include \
    %{buildroot}%{ixemul_prefix}/lib/libb \
    %{buildroot}%{ixemul_prefix}/lib/libb32/libm020 \
    %{buildroot}%{ixemul_prefix}/Sys/libs

rsync -a --no-group include/ %{buildroot}%{ixemul_prefix}/include/
for f in crt0.o bcrt0.o gcrt0.o lcrt0.o mcrt0.o rcrt0.o scrt0.o libc.a libc_p.a; do
    install -p -m 0644 "libsrc/$f" %{buildroot}%{ixemul_prefix}/lib/
done
install -p -m 0644 libsrc/libbc.a %{buildroot}%{ixemul_prefix}/lib/libb/libc.a
install -p -m 0644 libsrc/libb32c.a %{buildroot}%{ixemul_prefix}/lib/libb32/libm020/libc.a
install -p -m 0644 library/68000/soft-float/amigaos/ixemul.library %{buildroot}%{ixemul_prefix}/Sys/libs/ixemul.library
install -p -m 0644 library/68020/68881/amigaos/ixemul.library %{buildroot}%{ixemul_prefix}/Sys/libs/ixemul-020-fpu.library
install -p -m 0644 ixnet/68000/amigaos/ixnet.library %{buildroot}%{ixemul_prefix}/Sys/libs/ixnet.library
install -p -m 0644 ixnet/68020/amigaos/ixnet.library %{buildroot}%{ixemul_prefix}/Sys/libs/ixnet-020.library

# ixemul's libc.a has the math functions. An empty libm.a keeps -lm from finding newlib's.
printf '!<arch>\n' > %{buildroot}%{ixemul_prefix}/lib/libm.a


%files
%{ixemul_prefix}/


%changelog
* Mon Dec 28 2026 Marcus Sundberg <marcus@marcussundberg.com> - 80.3^20261225gitc191136f-1
- Build ixemul 80.3 from AmigaPorts/ixemul source (v16.2-rc29).

* Mon Dec 21 2026 Marcus Sundberg <marcus@marcussundberg.com> - 80.2-2
- Update AmigaPorts header patches to v16.2-rc28.

* Wed Dec 09 2026 Marcus Sundberg <marcus@marcussundberg.com> - 80.2-1
- Package ixemul 80.2 SDK with AmigaPorts v16.2-rc27 header fixes (-mcrt=ixemul).
