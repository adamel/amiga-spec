%global gitdate 20170520
%global gitrev 6c305f791194ccdddfc6850b08046e5701411b2b
%global gitshort 6c305f79
%global cross_target m68k-amigaos
%global _lto_cflags %{nil}

Name:           amigaos-m68k-binutils
Version:        2.9.1^%{gitdate}git%{gitshort}
Release:        2%{?dist}
Summary:        Cross-compiled binutils for AmigaOS m68k
License:        GPL-2.0-or-later
URL:            https://github.com/cahirwpz/amigaos-binutils-2.9.1
Source0:        https://github.com/cahirwpz/amigaos-binutils-2.9.1/archive/%{gitrev}/amigaos-binutils-2.9.1-%{gitrev}.tar.gz
Patch0:         amigaos-binutils-2.9.1-64bit.patch

BuildRequires:  flex
BuildRequires:  gcc
BuildRequires:  make

%description
Cross-compiling GNU binutils targeting AmigaOS on Motorola 680x0 (m68k).


%prep
%autosetup -n amigaos-binutils-2.9.1-%{gitrev} -p1
touch gas/config/m68k-parse.c gas/config/m68k-parse.h


%build
export CFLAGS="%{optflags} -std=gnu89 -fcommon -Wno-implicit-int -Wno-implicit-function-declaration -Wno-incompatible-pointer-types -Wno-int-conversion -Wno-format-security"
%configure --target=%{cross_target} --program-prefix=%{cross_target}-
%make_build CFLAGS="$CFLAGS"


%install
# DESTDIR is not supported by binutils 2.9.1; pass explicit install dirs.
make install \
    prefix=%{buildroot}%{_prefix} \
    exec_prefix=%{buildroot}%{_exec_prefix} \
    bindir=%{buildroot}%{_bindir} \
    libdir=%{buildroot}%{_libdir} \
    includedir=%{buildroot}%{_includedir} \
    mandir=%{buildroot}%{_mandir} \
    infodir=%{buildroot}%{_infodir} \
    datadir=%{buildroot}%{_datadir}

# Remove host headers/libraries that conflict with native binutils.
rm -f %{buildroot}%{_includedir}/ansidecl.h \
      %{buildroot}%{_includedir}/bfd.h \
      %{buildroot}%{_includedir}/bfdlink.h \
      %{buildroot}%{_libdir}/libbfd.* \
      %{buildroot}%{_libdir}/libiberty.* \
      %{buildroot}%{_libdir}/libopcodes.*
rm -rf %{buildroot}%{_infodir}


%files
%license COPYING
%{_bindir}/%{cross_target}-*
%dir %{_prefix}/%{cross_target}
%dir %{_prefix}/%{cross_target}/bin
%{_prefix}/%{cross_target}/bin/ar
%{_prefix}/%{cross_target}/bin/as
%{_prefix}/%{cross_target}/bin/ld
%{_prefix}/%{cross_target}/bin/nm
%{_prefix}/%{cross_target}/bin/ranlib
%{_prefix}/%{cross_target}/bin/strip
%dir %{_prefix}/%{cross_target}/lib/ldscripts
%{_prefix}/%{cross_target}/lib/ldscripts/*.x
%{_prefix}/%{cross_target}/lib/ldscripts/*.xbn
%{_prefix}/%{cross_target}/lib/ldscripts/*.xn
%{_prefix}/%{cross_target}/lib/ldscripts/*.xr
%{_prefix}/%{cross_target}/lib/ldscripts/*.xu
%{_mandir}/man1/%{cross_target}-*.1*


%changelog
* Sun Dec 06 2026 Marcus Sundberg <marcus@marcussundberg.com> - 2.9.1^20170520git6c305f79-2
- Update spec file to conform to current Fedora packaging guidelines.

* Mon May 22 2017 Marcus Sundberg <marcus@marcussundberg.com> - 2.9.1-20170520_2
- Make it work on 64 bit platforms.

* Sat May 20 2017 Marcus Sundberg <marcus@marcussundberg.com> - 2.9.1-20170520_1
- Initial RPM packaging.
