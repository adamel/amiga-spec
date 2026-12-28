%global rc_tag m68k-amigaos-gcc-v16.2-rc29
%global cross_target m68k-amigaos
%global sdk_root %{_prefix}/%{cross_target}

# Target library is an m68k AmigaOS shared library/archive; do not run host strip/debuginfo.
%global debug_package %{nil}
%global __os_install_post %{nil}

Name:           amigaos-m68k-libnix4
Version:        4^20261222git796f3c37
Release:        1%{?dist}
Summary:        AmigaOS m68k libnix4.library shared C runtime (-mcrt=library)
License:        GPL-2.0-or-later
URL:            https://github.com/AmigaPorts/libnix
Source0:        https://github.com/AmigaPorts/libnix/archive/refs/tags/%{rc_tag}/libnix-%{rc_tag}.tar.gz
BuildArch:      noarch

BuildRequires:  amigaos-m68k-binutils >= 2.47^20261220git0f83cca5
BuildRequires:  amigaos-m68k-gcc >= 16.2.1b^20261224gitf4252cbc
BuildRequires:  amigaos-m68k-gcc-libs >= 16.2.1b^20261224gitf4252cbc
BuildRequires:  amigaos-m68k-libnix >= 4^20261222git796f3c37
BuildRequires:  amigaos-m68k-ndk >= 1:3.2-3
BuildRequires:  amigaos-m68k-newlib >= 4.6.0^20261220git2fa03968
BuildRequires:  make
BuildRequires:  rsync
BuildRequires:  sfdc >= 1.15^20261224git20f180e3

Requires:       amigaos-m68k-libnix >= 4^20261222git796f3c37

%description
AmigaOS m68k shared library runtime (libnix4.library) and link stub archive
(libnix4.a) for programs compiled with GCC -mcrt=library (AmigaPorts libnix 4,
%{rc_tag}).


%prep
%autosetup -n libnix-%{rc_tag}


%build
mkdir -p _build
SRCDIR="$PWD"
unset CFLAGS CXXFLAGS LDFLAGS
CFLAGS="-Os -DIXPATHS" \
make -C _build \
    -f "$SRCDIR/Makefile.m68k-amigaos" \
    root="$SRCDIR" \
    PREFIX=%{_prefix} \
    SFDC=sfdc \
    SFD_DIR=%{sdk_root}/ndk/lib/sfd \
    all


%install
SRCDIR="$PWD"
install -d -m 0755 %{buildroot}%{sdk_root}/libnix/lib
unset CFLAGS CXXFLAGS LDFLAGS
CFLAGS="-Os -DIXPATHS" \
make -C _build \
    -f "$SRCDIR/Makefile.m68k-amigaos" \
    root="$SRCDIR" \
    PREFIX=%{buildroot}%{_prefix} \
    SFDC=sfdc \
    SFD_DIR=%{sdk_root}/ndk/lib/sfd \
    libb/libnix4.library


%files
%{sdk_root}/libnix/libnix4.library
%{sdk_root}/libnix/lib/libnix4.a


%changelog
* Mon Dec 28 2026 Marcus Sundberg <marcus@marcussundberg.com> - 4^20261222git796f3c37-1
- Update to AmigaPorts m68k-amigaos-gcc v16.2-rc29.

* Mon Dec 21 2026 Marcus Sundberg <marcus@marcussundberg.com> - 4^20261211git6bf33dda-1
- Initial RPM packaging of libnix4.library and libnix4.a.
