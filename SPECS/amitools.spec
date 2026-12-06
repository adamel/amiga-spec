%global gitbase https://github.com/cnvogelg/amitools
%global gitdate 20170316
%global gitcommit fdc4d32d6cb418088771733cc82c379cd10ef4c4
%global gitshort fdc4d32d

Name:           amitools
Version:        0.1^%{gitdate}git%{gitshort}
Release:        1%{?dist}
Summary:        Tools to support development with classic Amiga m68k systems
License:        GPL-2.0-only
URL:            %{gitbase}
Source0:        %{gitbase}/archive/%{gitcommit}/%{name}-%{gitcommit}.tar.gz

BuildRequires:  gcc
BuildRequires:  python3-Cython >= 0.21
BuildRequires:  python3-devel
BuildRequires:  python3-setuptools

%description
amitools is a collection of tools to work with AmigaOS binaries and files
on Unix-like systems, focused on classic 680x0 AmigaOS 1.x - 3.x systems.


%prep
%autosetup -n %{name}-%{gitcommit}


%build
%py3_build


%install
%py3_install


%files
%doc README.md
%{_bindir}/*
%{python3_sitearch}/%{name}/
%{python3_sitearch}/%{name}-*.egg-info/


%changelog
* Sun Dec 06 2026 Marcus Sundberg <marcus@marcussundberg.com> - 0.1^20170316gitfdc4d32d-1
- Update spec file to conform to current Fedora packaging guidelines.

* Sun Apr 09 2017 Marcus Sundberg <marcus@marcussundberg.com> - 0.1_20170316_fdc4d32d-1
- Initial RPM packaging.
