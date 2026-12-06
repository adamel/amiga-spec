%global gitdate 20170520
%global gitrev ddebac90d27bc3361142c7c20cfd8b619ee7ed8c
%global gitshort ddebac90

Name:           sfdc
Version:        0^%{gitdate}git%{gitshort}
Release:        1%{?dist}
Summary:        Open source replacement for Amiga sfd tool
License:        GPL-2.0-or-later
URL:            https://github.com/adtools/sfdc
Source0:        https://github.com/adtools/sfdc/archive/%{gitrev}/%{name}-%{gitrev}.tar.gz
BuildArch:      noarch

BuildRequires:  make
BuildRequires:  perl-generators
BuildRequires:  perl-interpreter

%description
sfdc is an open source replacement for Amiga, Inc.'s sfd tool,
distributed with NDK 3.9. It is also a replacement for fd2inline.


%prep
%autosetup -n %{name}-%{gitrev}


%build
%configure
%make_build


%install
%make_install


%files
%license COPYING
%doc sfdc.readme
%{_bindir}/sfdc
%{_mandir}/man1/sfdc.1*


%changelog
* Sun Dec 06 2026 Marcus Sundberg <marcus@marcussundberg.com> - 0^20170520gitddebac90-1
- Update spec file to conform to current Fedora packaging guidelines.

* Wed May 24 2017 Marcus Sundberg <marcus@marcussundberg.com> - 0.20170520-1
- Initial RPM packaging.
