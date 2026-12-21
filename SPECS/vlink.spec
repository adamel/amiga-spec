%global rc_tag m68k-amigaos-gcc-v16.2-rc28
%global gitdate 20250514
%global gitshort ce46ccfd

Name:           vlink
Version:        0.18^%{gitdate}git%{gitshort}
Release:        1%{?dist}
Summary:        Portable multi-format linker supporting Amiga hunk and vobj files
License:        LicenseRef-vlink
URL:            https://github.com/AmigaPorts/vlink
Source0:        https://github.com/AmigaPorts/vlink/archive/refs/tags/%{rc_tag}/vlink-%{rc_tag}.tar.gz

BuildRequires:  gcc
BuildRequires:  make

%description
vlink is a portable linker that reads and writes a wide range of object and
executable formats, including AmigaOS hunk, vobj, ELF, and a.out
(AmigaPorts fork, %{rc_tag}).


%prep
%autosetup -n vlink-%{rc_tag}


%build
mkdir -p objects
%make_build CC="gcc" CFLAGS="%{optflags} -std=c99 -c" LDOPTS="%{build_ldflags}"


%install
install -p -D -m 0755 vlink %{buildroot}%{_bindir}/vlink


%files
%{_bindir}/vlink


%changelog
* Mon Dec 21 2026 Marcus Sundberg <marcus@marcussundberg.com> - 0.18^20250514gitce46ccfd-1
- Initial RPM packaging of AmigaPorts/vlink at tag m68k-amigaos-gcc-v16.2-rc28.
