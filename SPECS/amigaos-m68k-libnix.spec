%global gitdate 20181209
%global gitrev e7bfc563a4dda18c2c0d9dd95f863a3bb6c2a356
%global gitshort e7bfc563
%global cross_target m68k-amigaos
%global sdk_root %{_prefix}/%{cross_target}

# Target libraries are m68k AmigaOS archives; do not run host strip/debuginfo.
%global debug_package %{nil}
%global __os_install_post %{nil}

Name:           amigaos-m68k-libnix
Version:        2.2^%{gitdate}git%{gitshort}
Release:        1%{?dist}
Summary:        AmigaOS m68k libnix C runtime library and headers
License:        GPL-2.0-or-later
URL:            https://github.com/adtools/libnix
Source0:        https://github.com/adtools/libnix/archive/%{gitrev}/libnix-%{gitrev}.tar.gz
Source1:        http://downloads.sf.net/project/amiga/ixemul.library/48.2/ixemul-src.lha
Source2:        ftp://ftp.exotica.org.uk/mirrors/geekgadgets/amiga/m68k/snapshots/990529/bin/libamiga-bin.tgz
BuildArch:      noarch

BuildRequires:  amigaos-m68k-binutils
BuildRequires:  amigaos-m68k-gcc
BuildRequires:  amigaos-m68k-ndk
BuildRequires:  bsdtar
BuildRequires:  gcc
BuildRequires:  make

Requires:       amigaos-m68k-ndk

%description
libnix is a standalone ANSI C runtime library for AmigaOS m68k programs
compiled with GCC (-noixemul), packaged together with its C headers and
libamiga link libraries.


%prep
%autosetup -n libnix-%{gitrev}
mkdir -p _ixemul _libamiga
bsdtar -xf %{SOURCE1} -C _ixemul
tar -xzf %{SOURCE2} -C _libamiga


%build
# Stage C headers locally so m68k-amigaos-gcc can build libnix before install.
mkdir -p _include _build
cp -a _ixemul/*/include/. _include/
cp -p sources/headers/stabs.h _include/

SRCDIR="$PWD"
INCDIR="$PWD/_include"
cd _build
unset CFLAGS CXXFLAGS LDFLAGS
CFLAGS="-O2 -std=gnu89 -Wno-implicit-int" "$SRCDIR/configure" \
    --prefix=%{sdk_root}/libnix \
    --target=%{cross_target}

make \
    CC="%{cross_target}-gcc -isystem $INCDIR" \
    CPP="%{cross_target}-gcc -isystem $INCDIR -E" \
    AR=%{cross_target}-ar \
    AS=%{cross_target}-as \
    RANLIB=%{cross_target}-ranlib \
    LD=%{cross_target}-ld


%install
make -C _build install \
    prefix=%{buildroot}%{sdk_root}/libnix \
    exec_prefix=%{buildroot}%{sdk_root}/libnix

install -d -m 0755 %{buildroot}%{sdk_root}/libnix/include
cp -a _include/. %{buildroot}%{sdk_root}/libnix/include/
cp -a _libamiga/lib/. %{buildroot}%{sdk_root}/libnix/lib/

# Remove empty doc directories created by installdirs.
rmdir %{buildroot}%{sdk_root}/libnix/info %{buildroot}%{sdk_root}/libnix/guide 2>/dev/null || :


%files
%doc README.md
%{sdk_root}/libnix/


%changelog
* Sun Dec 06 2026 Marcus Sundberg <marcus@marcussundberg.com> - 2.2^20170427git7ab6f718-1
- Initial RPM packaging of libnix, C headers, and libamiga for m68k-amigaos.
