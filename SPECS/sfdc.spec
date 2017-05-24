%define gitdate 20170520
%define gitrev ddebac90d27bc3361142c7c20cfd8b619ee7ed8c
%define gitshort ddebac90

Name:		sfdc
Version:	0.%{gitdate}
Release:	1%{?dist}
Summary:	Open source replacement for Amiga sfd tool
Group:		Development/Tools
License:	GPLv2+
URL:		https://github.com/adtools/sfdc
Source0:	https://github.com/adtools/sfdc/archive/%{gitrev}/sfdc-%{gitrev}.tar.gz
BuildArch:	noarch

%description

sfdc is an open source replacement for Amiga, Inc.'s sfd tool,
distributed with NDK 3.9. It is also an replacement for fd2inline.

%prep
%setup -q -n sfdc-%{gitrev}
%configure
%make_build


%build


%install
rm -rf $RPM_BUILD_ROOT
%make_install


%files
%doc COPYING
%doc sfdc.readme
%{_bindir}/sfdc
%{_mandir}/man1/sfdc.1.gz


%changelog
* Wed May 24 2017 Marcus Sundberg <marcus@marcussundberg.com> - 0.20170520
- Initial RPM packaging.
