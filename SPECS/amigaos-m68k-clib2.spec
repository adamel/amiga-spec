%global upstream_tag V1_215
%global cross_target m68k-amigaos
%global sdk_root %{_prefix}/%{cross_target}

# Target libraries are m68k AmigaOS archives; do not run host strip/debuginfo.
%global debug_package %{nil}
%global __os_install_post %{nil}

Name:           amigaos-m68k-clib2
Version:        1.215
Release:        1%{?dist}
Summary:        AmigaOS m68k clib2 ISO C runtime library and headers
License:        BSD-3-Clause
URL:            https://github.com/adtools/clib2
Source0:        https://github.com/adtools/clib2/archive/%{upstream_tag}/clib2-%{upstream_tag}.tar.gz
BuildArch:      noarch

BuildRequires:  amigaos-m68k-binutils
BuildRequires:  amigaos-m68k-gcc
BuildRequires:  amigaos-m68k-ndk
BuildRequires:  make

Requires:       amigaos-m68k-ndk

%description
clib2 is a portable, ISO C99-compliant runtime library for AmigaOS m68k
programs compiled with GCC (-mcrt=clib2).


%prep
%autosetup -n clib2-1_215


%build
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
* Sun Dec 06 2026 Marcus Sundberg <marcus@marcussundberg.com> - 1.209^20161205git053a61fc-1
- Initial RPM packaging of clib2 for m68k-amigaos (-mcrt=clib2).
