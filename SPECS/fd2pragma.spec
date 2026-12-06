%global gitdate 20190604
%global gitrev 8c0f352c348a3252f84170eab737919372562e82
%global gitshort 8c0f352c

Name:           fd2pragma
Version:        2.195^%{gitdate}git%{gitshort}
Release:        1%{?dist}
Summary:        Tool to create AmigaOS pragma, proto, inline, and stub files from FD files
License:        BSD-3-Clause
URL:            https://github.com/adtools/fd2pragma
Source0:        https://github.com/adtools/fd2pragma/archive/%{gitrev}/%{name}-%{gitrev}.tar.gz

BuildRequires:  gcc
BuildRequires:  make

%description
fd2pragma creates pragma, proto, inline, LVO, and stub files for various
AmigaOS C/C++ compilers from AmigaOS FD (Function Description) files.


%prep
%autosetup -n %{name}-%{gitrev}


%build
%make_build CC="gcc" COPTS="%{optflags} %{build_ldflags} -Wno-format-security -Wno-implicit-function-declaration -Wno-incompatible-pointer-types"


%install
install -p -D -m 0755 fd2pragma %{buildroot}%{_bindir}/fd2pragma
install -d -m 0755 %{buildroot}%{_datadir}/%{name}/inline
install -p -m 0644 Include/inline/macros.h %{buildroot}%{_datadir}/%{name}/inline/macros.h
install -p -m 0644 Include/inline/stubs.h %{buildroot}%{_datadir}/%{name}/inline/stubs.h


%files
%doc fd2pragma.readme fd2pragma.guide
%{_bindir}/fd2pragma
%dir %{_datadir}/%{name}
%dir %{_datadir}/%{name}/inline
%{_datadir}/%{name}/inline/macros.h
%{_datadir}/%{name}/inline/stubs.h


%changelog
* Sun Dec 06 2026 Marcus Sundberg <marcus@marcussundberg.com> - 2.195^20170407gitb94d64a6-1
- Initial RPM packaging of fd2pragma.
