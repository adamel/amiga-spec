%define gitdate 20170520
%define gitrev 6c305f791194ccdddfc6850b08046e5701411b2b
%define gitshort 6c305f79
%define _target m68k-amigaos

Name:		amigaos-m68k-binutils
Version:	2.9.1
Release:	%{gitdate}_2%{?dist}
Summary:	Cross-compiled version of binutils for AmigaOS M68k
Group:		Development/Tools
License:	GPLv2+
URL:		https://github.com/cahirwpz/amigaos-binutils-%{version}
Source0:	https://github.com/cahirwpz/amigaos-binutils-%{version}/archive/%{gitrev}/amigaos-binutils-%{version}-%{gitrev}.tar.gz
Patch0:		amigaos-binutils-2.9.1-64bit.patch

BuildRequires:	flex


%description


%prep
%setup -q -n amigaos-binutils-%{version}-%{gitrev}
%patch0 -p1
touch gas/config/m68k-parse.c gas/config/m68k-parse.h


%build
%configure --target=%{_target} --program-prefix=%{_target}-
%make_build


%install
rm -rf $RPM_BUILD_ROOT
# DESTDIR not supported by old binutils.
%makeinstall


%files
%{_bindir}/%{_target}-*
# Omit these.
%exclude %{_includedir}/ansidecl.h
%exclude %{_includedir}/bfd.h
%exclude %{_includedir}/bfdlink.h
%exclude %{_libdir}/libbfd.*
%exclude %{_libdir}/libiberty.*
%exclude %{_libdir}/libopcodes.*
%dir %{_prefix}/%{_target}
%dir %{_prefix}/%{_target}/bin
%{_prefix}/%{_target}/bin/ar
%{_prefix}/%{_target}/bin/as
%{_prefix}/%{_target}/bin/ld
%{_prefix}/%{_target}/bin/nm
%{_prefix}/%{_target}/bin/ranlib
%{_prefix}/%{_target}/bin/strip
%dir %{_prefix}/%{_target}/lib/ldscripts
%{_prefix}/%{_target}/lib/ldscripts/*.x
%{_prefix}/%{_target}/lib/ldscripts/*.xbn
%{_prefix}/%{_target}/lib/ldscripts/*.xn
%{_prefix}/%{_target}/lib/ldscripts/*.xr
%{_prefix}/%{_target}/lib/ldscripts/*.xu
%{_mandir}/man1/%{_target}-*.1.gz


%changelog
* Mon May 22 2017 Marcus Sundberg <marcus@marcussundberg.com> - 2.9.1-20170520_2
- Make it work on 64 bit platforms.

* Sat May 20 2017 Marcus Sundberg <marcus@marcussundberg.com> - 2.9.1-20170520_1
- Initial RPM packaging.
