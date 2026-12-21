%global rc_tag m68k-amigaos-gcc-v16.2-rc28
%global gitdate 20260914
%global gitshort de93f7dd

Name:           vasm
Version:        2.0f^%{gitdate}git%{gitshort}
Release:        1%{?dist}
Summary:        Portable retargetable assembler for MC680x0 (Motorola syntax)
License:        LicenseRef-vasm
URL:            https://github.com/AmigaPorts/vasm
Source0:        https://github.com/AmigaPorts/vasm/archive/refs/tags/%{rc_tag}/vasm-%{rc_tag}.tar.gz

BuildRequires:  gcc
BuildRequires:  make

%description
vasm is a portable and retargetable assembler able to create linkable objects
in a variety of formats (including Amiga hunk and vobj) as well as absolute
code. This package provides the MC680x0 Motorola-syntax assembler
(vasmm68k_mot) and vobjdump (AmigaPorts fork, %{rc_tag}).


%prep
%autosetup -n vasm-%{rc_tag}
sed -i \
  -e 's|^CFLAGS =|CFLAGS = %{optflags} -Wno-format-security|' \
  -e 's|^LDFLAGS =|LDFLAGS = %{build_ldflags}|' \
  Makefile


%build
mkdir -p obj
%make_build CPU=m68k SYNTAX=mot


%install
install -p -D -m 0755 vasmm68k_mot %{buildroot}%{_bindir}/vasmm68k_mot
install -p -D -m 0755 vobjdump %{buildroot}%{_bindir}/vobjdump


%files
%{_bindir}/vasmm68k_mot
%{_bindir}/vobjdump


%changelog
* Mon Dec 21 2026 Marcus Sundberg <marcus@marcussundberg.com> - 2.0f^20260914gitde93f7dd-1
- Initial RPM packaging of AmigaPorts/vasm at tag m68k-amigaos-gcc-v16.2-rc28.
