%bcond_with 2_9_1

%if %{with 2_9_1}
%global binutils_ver 2.9.1
%global gitdate 20170520
%global gitrev 6c305f791194ccdddfc6850b08046e5701411b2b
%global gitshort 6c305f79
%else
%global binutils_ver 2.14
%global gitdate 20170820
%global gitrev 557adb953723c1b56b2ac7d9a3d374d52ba1a3aa
%global gitshort 557adb95
%endif

%global cross_target m68k-amigaos
%global _lto_cflags %{nil}

Name:           amigaos-m68k-binutils
Version:        %{binutils_ver}^%{gitdate}git%{gitshort}
Release:        1%{?dist}
Summary:        Cross-compiled binutils for AmigaOS m68k
License:        GPL-2.0-or-later
URL:            https://github.com/adtools/amigaos-binutils-%{binutils_ver}
Source0:        https://github.com/adtools/amigaos-binutils-%{binutils_ver}/archive/%{gitrev}/amigaos-binutils-%{binutils_ver}-%{gitrev}.tar.gz
%if %{with 2_9_1}
Patch0:         amigaos-binutils-2.9.1-64bit.patch
%endif

BuildRequires:  flex
BuildRequires:  gcc
BuildRequires:  make

%description
Cross-compiling GNU binutils targeting AmigaOS on Motorola 680x0 (m68k).


%prep
%autosetup -n amigaos-binutils-%{binutils_ver}-%{gitrev} -p1
if [ -f gas/config/m68k-parse.c ]; then
    touch gas/config/m68k-parse.c gas/config/m68k-parse.h
fi


%build
export CFLAGS="%{optflags} -std=gnu89 -fcommon -Wno-implicit-int -Wno-implicit-function-declaration -Wno-incompatible-pointer-types -Wno-int-conversion -Wno-format-security"
%configure --target=%{cross_target} --program-prefix=%{cross_target}- --disable-nls
%make_build CFLAGS="$CFLAGS" MAKEINFO=true


%install
# Pass explicit install dirs so both binutils 2.9.1 and 2.14 install cleanly.
make install \
    MAKEINFO=true \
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
      %{buildroot}%{_includedir}/dis-asm.h \
      %{buildroot}%{_includedir}/symcat.h \
      %{buildroot}%{_libdir}/libbfd.* \
      %{buildroot}%{_libdir}/libiberty.* \
      %{buildroot}%{_libdir}/libopcodes.* \
      %{buildroot}%{_prefix}/lib/libiberty.*
rm -rf %{buildroot}%{_infodir} %{buildroot}%{_datadir}/locale


%files
%license COPYING
%{_bindir}/%{cross_target}-*
%dir %{_prefix}/%{cross_target}
%dir %{_prefix}/%{cross_target}/bin
%{_prefix}/%{cross_target}/bin/*
%dir %{_prefix}/%{cross_target}/lib/ldscripts
%{_prefix}/%{cross_target}/lib/ldscripts/*
%{_mandir}/man1/%{cross_target}-*.1*


%changelog
* Sun Dec 06 2026 Marcus Sundberg <marcus@marcussundberg.com> - 2.14^20151128git2a89d7fe-1
- Switch default to adtools binutils 2.14 and support --with=2_9_1 for 2.9.1.

* Sun Dec 06 2026 Marcus Sundberg <marcus@marcussundberg.com> - 2.9.1^20170520git6c305f79-2
- Update spec file to conform to current Fedora packaging guidelines.

* Mon May 22 2017 Marcus Sundberg <marcus@marcussundberg.com> - 2.9.1-20170520_2
- Make it work on 64 bit platforms.

* Sat May 20 2017 Marcus Sundberg <marcus@marcussundberg.com> - 2.9.1-20170520_1
- Initial RPM packaging.
