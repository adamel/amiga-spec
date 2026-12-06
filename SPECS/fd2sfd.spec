%global commit bd7e6dd24a87676fe48fcabdcacffb901cb5577c
%global shortcommit %(c=%{commit}; echo ${c:0:8})

Name:           fd2sfd
Version:        1.0^20170110git%{shortcommit}
Release:        1%{?dist}
Summary:        Convert AmigaOS FD and CLIB prototype files into SFD files
License:        GPL-2.0-or-later
URL:            https://github.com/adtools/fd2sfd
Source0:        https://github.com/adtools/fd2sfd/archive/%{commit}/fd2sfd-%{commit}.tar.gz

BuildRequires:  gcc
BuildRequires:  make

%description
fd2sfd parses AmigaOS FD (Function Description) files and CLIB prototype
headers to generate SFD (Standard Function Description) files for further
processing by tools such as sfdc.


%prep
%autosetup -n fd2sfd-%{commit}


%build
%configure
%make_build LDFLAGS="%{build_ldflags}"


%install
install -D -p -m 0755 fd2sfd %{buildroot}%{_bindir}/fd2sfd
install -d -m 0755 %{buildroot}%{_datadir}/fd2sfd/m68k-amigaos
install -p -m 0644 cross/share/m68k-amigaos/*.h %{buildroot}%{_datadir}/fd2sfd/m68k-amigaos/


%files
%license COPYING
%doc README.md fd2sfd.readme
%{_bindir}/fd2sfd
%{_datadir}/fd2sfd/


%changelog
* Sun Dec 06 2026 Marcus Sundberg <marcus@marcussundberg.com> - 1.0^20170110gitbd7e6dd2-1
- Initial package for fd2sfd.
