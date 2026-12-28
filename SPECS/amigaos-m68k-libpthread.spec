%global rc_tag m68k-amigaos-gcc-v16.2-rc29
%global cross_target m68k-amigaos
%global sdk_root %{_prefix}/%{cross_target}
%global gitdate 20261210
%global gitshort 622d69af

# Target libraries are m68k AmigaOS archives; do not run host strip/debuginfo.
%global debug_package %{nil}
%global __os_install_post %{nil}

Name:           amigaos-m68k-libpthread
Version:        0^%{gitdate}git%{gitshort}
Release:        2%{?dist}
Summary:        POSIX Threads library for AmigaOS m68k (libpthread.a)
License:        Zlib
URL:            https://github.com/AmigaPorts/aros-stuff
Source0:        https://github.com/AmigaPorts/aros-stuff/archive/refs/tags/%{rc_tag}/aros-stuff-%{rc_tag}.tar.gz
BuildArch:      noarch

BuildRequires:  amigaos-m68k-binutils >= 2.47^20261220git0f83cca5
BuildRequires:  amigaos-m68k-gcc >= 16.2.1b^20261224gitf4252cbc
BuildRequires:  amigaos-m68k-libnix >= 4^20261222git796f3c37
BuildRequires:  amigaos-m68k-ndk >= 1:3.2-3
BuildRequires:  amigaos-m68k-newlib >= 4.6.0^20261220git2fa03968
BuildRequires:  make
BuildRequires:  rsync

Requires:       amigaos-m68k-libnix >= 4^20261222git796f3c37

%description
POSIX Threads (pthreads) implementation for AmigaOS m68k built on native
AmigaOS Exec primitives and GCC benaphores (AmigaPorts/aros-stuff, %{rc_tag}).


%prep
%autosetup -n aros-stuff-%{rc_tag}


%build
unset CFLAGS CXXFLAGS LDFLAGS
make -C pthreads -f Makefile.m68k-amigaos


%install
install -d -m 0755 %{buildroot}%{sdk_root}/include
rsync -a --no-group --exclude=debug.h pthreads/*.h %{buildroot}%{sdk_root}/include/
make -C pthreads -f Makefile.m68k-amigaos install PREFIX=%{buildroot}%{_prefix}


%files
%doc pthreads/README.md
%{sdk_root}/include/pthread.h
%{sdk_root}/include/pthread_intern.h
%{sdk_root}/include/sched.h
%{sdk_root}/include/semaphore.h
%{sdk_root}/lib/libpthread.a
%{sdk_root}/lib/*/libpthread.a
%{sdk_root}/lib/*/*/libpthread.a


%changelog
* Mon Dec 28 2026 Marcus Sundberg <marcus@marcussundberg.com> - 0^20261210git622d69af-2
- Update to AmigaPorts m68k-amigaos-gcc v16.2-rc29.

* Mon Dec 21 2026 Marcus Sundberg <marcus@marcussundberg.com> - 0^20261210git622d69af-1
- Initial RPM packaging of AmigaPorts/aros-stuff pthreads at tag m68k-amigaos-gcc-v16.2-rc28.
