Name:           amigaos-m68k-ndk
Version:        3.9
Release:        1%{?dist}
Summary:        AmigaOS 3.9 Native Development Kit
# Proprietary AmigaOS NDK 3.9 license
License:        LicenseRef-Callaway-Proprietary
URL:            http://www.haage-partner.de/amiga/aos39/index-e.html
Source0:        http://www.haage-partner.de/download/AmigaOS/NDK39.lha
Source1:        lhaextract
BuildArch:      noarch

BuildRequires:  python3

%description
AmigaOS 3.9 Native Development Kit headers and link libraries for
m68k-amigaos cross-development.


%prep
%autosetup


%build
%configure
%make_build


%install
%make_install


%files


%changelog
* Sun Dec 06 2026 Marcus Sundberg <marcus@marcussundberg.com> - 3.9-1
- Update spec file template to conform to current Fedora packaging guidelines.
