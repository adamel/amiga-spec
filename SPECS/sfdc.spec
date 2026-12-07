%global gitdate 20220405
%global gitrev bd80d4d65fde0acf3d52cd1b0740c06306e2c219
%global gitshort bd80d4d6

Name:           sfdc
Version:        1.12^%{gitdate}git%{gitshort}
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
