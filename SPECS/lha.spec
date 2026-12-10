%global rc_tag m68k-amigaos-gcc-v16.2-rc27

Name:           lha
Version:        1.14i^ac20260723
Release:        1%{?dist}
Summary:        LHa archive utility for AmigaOS .lha archives
License:        LicenseRef-LHa
URL:            https://github.com/AmigaPorts/lha
Source0:        https://github.com/AmigaPorts/lha/archive/refs/tags/%{rc_tag}/lha-%{rc_tag}.tar.gz

BuildRequires:  gcc
BuildRequires:  make

%description
LHa compression and extraction utility (AmigaPorts fork, %{rc_tag})
supporting AmigaOS .lha archives.


%prep
%autosetup -n lha-%{rc_tag}


%build
%configure
%make_build


%install
%make_install


%files
%{_bindir}/lha
%{_mandir}/man*/lha.*


%changelog
* Wed Dec 09 2026 Marcus Sundberg <marcus@marcussundberg.com> - 1.14i^ac20260723-1
- Package AmigaPorts/lha at tag m68k-amigaos-gcc-v16.2-rc27.
