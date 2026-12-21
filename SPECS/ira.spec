%global rc_tag m68k-amigaos-gcc-v16.2-rc28
%global gitdate 20250601
%global gitshort bb7c1138

Name:           ira
Version:        2.09^%{gitdate}git%{gitshort}
Release:        1%{?dist}
Summary:        MC680x0 interactive reassembler for AmigaOS and Atari binaries
License:        LicenseRef-IRA
URL:            https://github.com/AmigaPorts/ira
Source0:        https://github.com/AmigaPorts/ira/archive/refs/tags/%{rc_tag}/ira-%{rc_tag}.tar.gz

BuildRequires:  gcc
BuildRequires:  make

%description
IRA (Interactive ReAssembler) is a portable MC68000/010/020/030/040/060/851
reassembler supporting Amiga hunk executables, Atari TOS, ELF, and raw binary
files (AmigaPorts fork, %{rc_tag}).


%prep
%autosetup -n ira-%{rc_tag}


%build
mkdir -p obj
%make_build CC="gcc" COPTS="%{optflags} -c -std=c99" LDFLAGS="%{build_ldflags}"


%install
install -p -D -m 0755 ira %{buildroot}%{_bindir}/ira


%files
%doc README.md ira.doc CHANGELOG.md
%{_bindir}/ira


%changelog
* Mon Dec 21 2026 Marcus Sundberg <marcus@marcussundberg.com> - 2.09^20250601gitbb7c1138-1
- Initial RPM packaging of AmigaPorts/ira at tag m68k-amigaos-gcc-v16.2-rc28.
