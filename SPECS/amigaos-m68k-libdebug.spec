%global rc_tag m68k-amigaos-gcc-v16.2-rc29
%global cross_target m68k-amigaos
%global sdk_root %{_prefix}/%{cross_target}
%global gitdate 20261017
%global gitshort 76c7dbfe

# Target library is an m68k AmigaOS archive; do not run host strip/debuginfo.
%global debug_package %{nil}
%global __os_install_post %{nil}

Name:           amigaos-m68k-libdebug
Version:        1.0^%{gitdate}git%{gitshort}
Release:        2%{?dist}
Summary:        AmigaOS m68k serial debug output library (libdebug.a)
License:        GPL-2.0-or-later
URL:            https://github.com/AmigaPorts/libdebug
Source0:        https://github.com/AmigaPorts/libdebug/archive/refs/tags/%{rc_tag}/libdebug-%{rc_tag}.tar.gz
BuildArch:      noarch

BuildRequires:  amigaos-m68k-binutils >= 2.47^20261220git0f83cca5
BuildRequires:  amigaos-m68k-gcc >= 16.2.1b^20261224gitf4252cbc
BuildRequires:  amigaos-m68k-gcc-libs >= 16.2.1b^20261224gitf4252cbc
BuildRequires:  amigaos-m68k-libnix >= 4^20261222git796f3c37
BuildRequires:  amigaos-m68k-ndk >= 1:3.2-3
BuildRequires:  amigaos-m68k-newlib >= 4.6.0^20261220git2fa03968
BuildRequires:  make

%description
AmigaOS m68k serial debug output library (KPrintF/kprintf, etc.) providing
libdebug.a (AmigaPorts fork, %{rc_tag}).


%prep
%autosetup -n libdebug-%{rc_tag}
touch -t 0001010000 configure.ac


%build
mkdir -p _build
cd _build
unset CFLAGS CXXFLAGS LDFLAGS
LD=%{cross_target}-ld \
CC=%{cross_target}-gcc \
AR=%{cross_target}-ar \
RANLIB=%{cross_target}-ranlib \
CFLAGS="-Os" \
../configure \
    --prefix=%{_prefix} \
    --target=%{cross_target} \
    --host=%{cross_target}
make


%install
install -p -D -m 0644 _build/libdebug.a %{buildroot}%{sdk_root}/lib/libdebug.a
%{cross_target}-ranlib %{buildroot}%{sdk_root}/lib/libdebug.a


%files
%license COPYING COPYING.RUNTIME
%{sdk_root}/lib/libdebug.a


%changelog
* Mon Dec 28 2026 Marcus Sundberg <marcus@marcussundberg.com> - 1.0^20261017git76c7dbfe-2
- Update to AmigaPorts m68k-amigaos-gcc v16.2-rc29.

* Mon Dec 21 2026 Marcus Sundberg <marcus@marcussundberg.com> - 1.0^20261017git76c7dbfe-1
- Initial RPM packaging of AmigaPorts/libdebug at tag m68k-amigaos-gcc-v16.2-rc28.
