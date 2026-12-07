%global gitdate 20210513
%global gitrev 38ad07cf0d2bb789826a929f4e6f7d26556414ff
%global gitshort 38ad07cf
%global sddir %{_prefix}/lib/%{name}

Name:           flexcat
Version:        2.18^%{gitdate}git%{gitshort}
Release:        1%{?dist}
Summary:        Tool to create Amiga localization catalogs
License:        GPL-2.0-or-later
URL:            https://github.com/adtools/flexcat
Source0:        https://github.com/adtools/flexcat/archive/%{gitrev}/%{name}-%{gitrev}.tar.gz

BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  texinfo

%description
FlexCat is a tool to create Amiga localization catalogs similar to
what the good-old CatComp tool does. However, it can also create
source and header files for developers and can be used on other
platforms (Unix, Windows, etc.).


%prep
%autosetup -n %{name}-%{gitrev}


%build
%make_build DEBUG="" DEBUGSYM="-g" OPTFLAGS="%{optflags}" LDFLAGS="%{build_ldflags}"


%install
install -p -D -m 0755 src/bin_unix/flexcat.debug %{buildroot}%{_bindir}/flexcat
install -d -m 0755 %{buildroot}%{sddir}
install -p -m 0644 src/sd/*.cc %{buildroot}%{sddir}/
install -p -m 0644 src/sd/*.h %{buildroot}%{sddir}/
install -p -m 0644 src/sd/*.sd %{buildroot}%{sddir}/
makeinfo --force doc/FlexCat_english.texinfo -o doc/%{name}.info
install -p -D -m 0644 doc/%{name}.info %{buildroot}%{_infodir}/%{name}.info


%files
%license COPYING
%doc doc/FlexCat.readme
%doc src/sd/*.readme
%{_infodir}/%{name}.info*
%{_bindir}/flexcat
%dir %{sddir}
%{sddir}/*.cc
%{sddir}/*.h
%{sddir}/*.sd


%changelog
* Mon Dec 07 2026 Marcus Sundberg <marcus@marcussundberg.com> - 2.18^20210513git38ad07cf-1
- Update to latest adtools git snapshot (38ad07cf).

* Sun Dec 06 2026 Marcus Sundberg <marcus@marcussundberg.com> - 2.18-1
- Update spec file to conform to current Fedora packaging guidelines.

* Wed May 17 2017 Marcus Sundberg <marcus@marcussundberg.com> - 2.18-1
- Initial packaging of flexcat 2.18.
