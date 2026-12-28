%global rc_tag m68k-amigaos-gcc-v16.2-rc29

Name:           sfdc
Version:        1.15^20261224git20f180e3
Release:        1%{?dist}
Summary:        Open source replacement for Amiga sfd tool
License:        GPL-2.0-or-later
URL:            https://github.com/AmigaPorts/sfdc
Source0:        https://github.com/AmigaPorts/sfdc/archive/refs/tags/%{rc_tag}/%{name}-%{rc_tag}.tar.gz
BuildArch:      noarch

BuildRequires:  make
BuildRequires:  perl-generators
BuildRequires:  perl-interpreter

%description
sfdc is an open source replacement for Amiga, Inc.'s sfd tool,
distributed with the AmigaOS NDK. It is also a replacement for fd2inline.


%prep
%autosetup -n %{name}-%{rc_tag}


%build
%configure
%make_build


%install
%make_install
# fd2pragma and fd2sfd are packaged separately.
rm -f %{buildroot}%{_bindir}/fd2pragma %{buildroot}%{_bindir}/fd2sfd


%files
%license COPYING
%doc sfdc.readme
%{_bindir}/sfdc
%{_mandir}/man1/sfdc.1*


%changelog
* Mon Dec 28 2026 Marcus Sundberg <marcus@marcussundberg.com> - 1.15^20261224git20f180e3-1
- Update to AmigaPorts m68k-amigaos-gcc v16.2-rc29.

* Mon Dec 21 2026 Marcus Sundberg <marcus@marcussundberg.com> - 1.15^20261207gitc209da19-1
- Update to AmigaPorts/sfdc at tag m68k-amigaos-gcc-v16.2-rc28.

* Wed Dec 09 2026 Marcus Sundberg <marcus@marcussundberg.com> - 1.15^20261128git928c5b03-1
- Update to AmigaPorts/sfdc at tag m68k-amigaos-gcc-v16.2-rc27.

* Sun Dec 06 2026 Marcus Sundberg <marcus@marcussundberg.com> - 0^20170520gitddebac90-1
- Update spec file to conform to current Fedora packaging guidelines.

* Wed May 24 2017 Marcus Sundberg <marcus@marcussundberg.com> - 0.20170520-1
- Initial RPM packaging.
