%global rc_tag m68k-amigaos-gcc-v16.2-rc29
%global cross_target m68k-amigaos
%global sdk_root %{_prefix}/%{cross_target}

# Target libraries are m68k AmigaOS archives; do not run host strip/debuginfo.
%global debug_package %{nil}
%global __os_install_post %{nil}

Name:           amigaos-m68k-clib2
Version:        1.215^20261221git61ed33b6
Release:        1%{?dist}
Summary:        AmigaOS m68k clib2 ISO C runtime library and headers
License:        BSD-3-Clause
URL:            https://github.com/AmigaPorts/clib2
Source0:        https://github.com/AmigaPorts/clib2/archive/refs/tags/%{rc_tag}/clib2-%{rc_tag}.tar.gz
BuildArch:      noarch

BuildRequires:  amigaos-m68k-binutils >= 2.47^20261220git0f83cca5
BuildRequires:  amigaos-m68k-gcc >= 16.2.1b^20261224gitf4252cbc
BuildRequires:  amigaos-m68k-ndk >= 1:3.2-3
BuildRequires:  amigaos-m68k-newlib >= 4.6.0^20261220git2fa03968
BuildRequires:  make

Requires:       amigaos-m68k-ndk >= 1:3.2-3
Requires:       amigaos-m68k-newlib >= 4.6.0^20261220git2fa03968

%description
AmigaPorts clib2 ISO C runtime library for AmigaOS m68k programs compiled
with GCC (-mcrt=clib2, %{rc_tag}).


%prep
%autosetup -n clib2-%{rc_tag}


%build
find library -name 'lib*.a' -delete
# clib2's GNUmakefile.68k uses recursive sub-makes and is not parallel-safe.
make -C library -f GNUmakefile.68k


%install
install -d -m 0755 \
    %{buildroot}%{sdk_root}/clib2/include \
    %{buildroot}%{sdk_root}/clib2/lib

cp -a library/include/. %{buildroot}%{sdk_root}/clib2/include/
cp -a library/lib/. %{buildroot}%{sdk_root}/clib2/lib/


%files
%license LICENSE
%doc README.md
%{sdk_root}/clib2/


%changelog
* Mon Dec 28 2026 Marcus Sundberg <marcus@marcussundberg.com> - 1.215^20261221git61ed33b6-1
- Update to AmigaPorts m68k-amigaos-gcc v16.2-rc29.

* Mon Dec 21 2026 Marcus Sundberg <marcus@marcussundberg.com> - 1.215^20261211git2a82de40-1
- Update to AmigaPorts/clib2 at tag m68k-amigaos-gcc-v16.2-rc28.

* Wed Dec 09 2026 Marcus Sundberg <marcus@marcussundberg.com> - 1.215^20261128git159c2f9f-1
- Upgrade to AmigaPorts/clib2 at tag m68k-amigaos-gcc-v16.2-rc27.
- Depend on newlib so #include_next finds the sys-include headers.

* Sun Dec 06 2026 Marcus Sundberg <marcus@marcussundberg.com> - 1.209^20161205git053a61fc-1
- Initial RPM packaging of clib2 for m68k-amigaos (-mcrt=clib2).
