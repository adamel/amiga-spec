%global rc_tag m68k-amigaos-gcc-v16.2-rc28
%global gitdate 20261121
%global gitshort 37301d14

Name:           vbcc
Version:        0.9i^%{gitdate}git%{gitshort}
Release:        1%{?dist}
Summary:        Portable ISO C compiler targeting MC680x0
License:        LicenseRef-vbcc
URL:            https://github.com/AmigaPorts/vbcc
Source0:        https://github.com/AmigaPorts/vbcc/archive/refs/tags/%{rc_tag}/vbcc-%{rc_tag}.tar.gz

BuildRequires:  gcc
BuildRequires:  make
Requires:       vasm
Requires:       vlink
Recommends:     amigaos-m68k-vbcc

%description
vbcc is a portable and retargetable ISO C compiler. This package provides the
vc frontend, the MC680x0 compiler backend (vbccm68k), and vprof
(AmigaPorts fork, %{rc_tag}).


%prep
%autosetup -n vbcc-%{rc_tag}


%build
mkdir -p bin objects/m68k
make TARGET=m68k \
  CC="gcc -std=c9x -D_POSIX_C_SOURCE=200809L %{optflags} -Wno-format-security" \
  LDFLAGS="%{build_ldflags} -lm" \
  bin/dtgen
printf 'y\ny\nsigned char\ny\nunsigned char\nn\ny\nsigned short\nn\ny\nunsigned short\nn\ny\nsigned int\nn\ny\nunsigned int\nn\ny\nsigned long long\nn\ny\nunsigned long long\nn\ny\nfloat\nn\ny\ndouble\n' \
  | bin/dtgen machines/m68k/machine.dt objects/m68k/dt.h objects/m68k/dt.c
%make_build TARGET=m68k \
  CC="gcc -std=c9x -D_POSIX_C_SOURCE=200809L %{optflags} -Wno-format-security" \
  LDFLAGS="%{build_ldflags} -lm"


%install
install -p -D -m 0755 bin/vc %{buildroot}%{_bindir}/vc
install -p -D -m 0755 bin/vbccm68k %{buildroot}%{_bindir}/vbccm68k
install -p -D -m 0755 bin/vprof %{buildroot}%{_bindir}/vprof


%files
%{_bindir}/vc
%{_bindir}/vbccm68k
%{_bindir}/vprof


%changelog
* Mon Dec 21 2026 Marcus Sundberg <marcus@marcussundberg.com> - 0.9i^20261121git37301d14-1
- Initial RPM packaging of AmigaPorts/vbcc at tag m68k-amigaos-gcc-v16.2-rc28.
