%global rc_tag m68k-amigaos-gcc-v16.2-rc29
%global cross_target m68k-amigaos
%global sdk_root %{_prefix}/%{cross_target}

# Target libraries are m68k AmigaOS archives; do not run host strip/debuginfo.
%global debug_package %{nil}
%global __os_install_post %{nil}

Name:           amigaos-m68k-newlib
Version:        4.6.0^20261220git2fa03968
Release:        1%{?dist}
Summary:        AmigaOS m68k newlib C runtime library and headers
License:        BSD-3-Clause AND MIT AND GPL-2.0-or-later
URL:            https://github.com/AmigaPorts/newlib-cygwin
Source0:        https://github.com/AmigaPorts/newlib-cygwin/archive/refs/tags/%{rc_tag}/newlib-cygwin-%{rc_tag}.tar.gz
BuildArch:      noarch

BuildRequires:  amigaos-m68k-binutils >= 2.47^20261220git0f83cca5
BuildRequires:  amigaos-m68k-gcc >= 16.2.1b^20261224gitf4252cbc
BuildRequires:  amigaos-m68k-ndk >= 1:3.2-3
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  rsync

Requires:       amigaos-m68k-ndk >= 1:3.2-3

%description
newlib C runtime library and headers for AmigaOS m68k (-mcrt=newlib, default
CRT for AmigaPorts GCC 16.2, %{rc_tag}).


%prep
%autosetup -n newlib-cygwin-%{rc_tag}


%build
mkdir -p _stage_inc _build/newlib
rsync -a --no-group --exclude=/newlib.h --exclude=/_newlib_version.h newlib/libc/include/ _stage_inc/
rsync -a --no-group --ignore-existing newlib/libc/include/newlib.h newlib/libc/include/_newlib_version.h _stage_inc/
rsync -a --no-group newlib/libc/sys/amigaos/include/ _stage_inc/

SRCDIR="$PWD"
INCDIR="$PWD/_stage_inc"
cd _build/newlib
unset CFLAGS CXXFLAGS LDFLAGS
CC="%{cross_target}-gcc -isystem $INCDIR" \
CXX="%{cross_target}-g++ -isystem $INCDIR" \
AR="%{cross_target}-ar" \
RANLIB="%{cross_target}-ranlib" \
CC_FOR_BUILD="gcc" \
CFLAGS="-O2" \
CXXFLAGS="-O2 -fno-exceptions -fno-rtti" \
"$SRCDIR/newlib/configure" \
    --host=%{cross_target} \
    --prefix=%{_prefix} \
    --enable-newlib-io-long-long \
    --enable-newlib-io-c99-formats \
    --enable-newlib-reent-small \
    --disable-newlib-mb \
    --enable-newlib-long-time_t \
    --disable-newlib-reent-check-verify \
    --enable-newlib-retargetable-locking

%make_build


%install
install -d -m 0755 %{buildroot}%{sdk_root}/sys-include
rsync -a --no-group --exclude=/newlib.h --exclude=/_newlib_version.h newlib/libc/include/ %{buildroot}%{sdk_root}/sys-include/
rsync -a --no-group newlib/libc/sys/amigaos/include/ %{buildroot}%{sdk_root}/sys-include/
make -C _build/newlib install DESTDIR=%{buildroot}
for h in newlib.h _newlib_version.h; do
    if [ -f "%{buildroot}%{sdk_root}/include/$h" ]; then
        cp -p "%{buildroot}%{sdk_root}/include/$h" "%{buildroot}%{sdk_root}/sys-include/$h"
    fi
done


%files
%{sdk_root}/sys-include/
%{sdk_root}/lib/


%changelog
* Mon Dec 28 2026 Marcus Sundberg <marcus@marcussundberg.com> - 4.6.0^20261220git2fa03968-1
- Update to AmigaPorts m68k-amigaos-gcc v16.2-rc29.

* Mon Dec 21 2026 Marcus Sundberg <marcus@marcussundberg.com> - 4.6.0^20261211git97acc1a3-2
- Mirror upstream CFLAGS="-O2" so newlib's per-CPU -Os/-O2 tuning applies.

* Mon Dec 21 2026 Marcus Sundberg <marcus@marcussundberg.com> - 4.6.0^20261211git97acc1a3-1
- Update to AmigaPorts newlib-cygwin at tag m68k-amigaos-gcc-v16.2-rc28.

* Wed Dec 09 2026 Marcus Sundberg <marcus@marcussundberg.com> - 4.6.0^20261202gitc65ead63-1
- Package AmigaPorts newlib-cygwin at tag m68k-amigaos-gcc-v16.2-rc27.
