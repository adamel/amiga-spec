%global binutils_ver 2.47
%global binutils_snap 20261220git0f83cca5
%global rc_tag m68k-amigaos-gcc-v16.2-rc29

%global cross_target m68k-amigaos
%global _lto_cflags %{nil}

Name:           amigaos-m68k-binutils
Version:        %{binutils_ver}^%{binutils_snap}
Release:        1%{?dist}
Summary:        Cross-compiled binutils for AmigaOS m68k
License:        GPL-3.0-or-later
URL:            https://github.com/AmigaPorts/binutils-gdb
Source0:        https://github.com/AmigaPorts/binutils-gdb/archive/refs/tags/%{rc_tag}/binutils-gdb-%{rc_tag}.tar.gz

BuildRequires:  bison
BuildRequires:  flex
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  gmp-devel
BuildRequires:  make
BuildRequires:  mpfr-devel
BuildRequires:  zlib-devel

%description
Cross-compiling GNU binutils (%{binutils_ver}, AmigaPorts %{rc_tag}) targeting
AmigaOS on Motorola 680x0 (m68k).


%prep
%autosetup -n binutils-gdb-%{rc_tag} -p1


%build
mkdir -p _build
cd _build
CFLAGS="%{optflags}" CXXFLAGS="%{optflags}" ../configure \
    --prefix=%{_prefix} \
    --libdir=%{_libdir} \
    --mandir=%{_mandir} \
    --infodir=%{_infodir} \
    --target=%{cross_target} \
    --program-prefix=%{cross_target}- \
    --enable-targets=m68k-elf \
    --disable-gdb \
    --disable-sim \
    --disable-nls \
    --disable-werror \
    --without-msgpack \
    --without-python \
    --without-guile \
    --disable-source-highlight
%make_build MAKEINFO=true

mkdir -p gprof
(
    cd gprof
    CFLAGS="%{optflags}" CXXFLAGS="%{optflags}" ../../gprof/configure \
        --prefix=%{_prefix} \
        --libdir=%{_libdir} \
        --mandir=%{_mandir} \
        --infodir=%{_infodir} \
        --target=%{cross_target} \
        --program-prefix=%{cross_target}- \
        --disable-nls \
        --disable-werror
    %make_build MAKEINFO=true
)


%install
make -C _build install DESTDIR=%{buildroot} MAKEINFO=true
make -C _build/gprof install DESTDIR=%{buildroot} MAKEINFO=true

# Remove host headers/libraries/docs that conflict with native binutils.
rm -rf %{buildroot}%{_includedir} \
       %{buildroot}%{_libdir}/bfd-plugins \
       %{buildroot}%{_libdir}/libbfd.* \
       %{buildroot}%{_libdir}/libctf* \
       %{buildroot}%{_libdir}/libiberty.* \
       %{buildroot}%{_libdir}/libopcodes.* \
       %{buildroot}%{_libdir}/libsframe* \
       %{buildroot}%{_prefix}/lib/bfd-plugins \
       %{buildroot}%{_prefix}/lib/libiberty.* \
       %{buildroot}%{_infodir} \
       %{buildroot}%{_datadir}/locale


%files
%license COPYING COPYING3
%{_bindir}/%{cross_target}-*
%dir %{_prefix}/%{cross_target}
%dir %{_prefix}/%{cross_target}/bin
%{_prefix}/%{cross_target}/bin/*
%dir %{_prefix}/%{cross_target}/lib/ldscripts
%{_prefix}/%{cross_target}/lib/ldscripts/*
%{_mandir}/man1/%{cross_target}-*.1*


%changelog
* Mon Dec 28 2026 Marcus Sundberg <marcus@marcussundberg.com> - 2.47^20261220git0f83cca5-1
- Update to AmigaPorts m68k-amigaos-gcc v16.2-rc29.

* Mon Dec 21 2026 Marcus Sundberg <marcus@marcussundberg.com> - 2.47^20261205gitaa875d54-2
- Build and package m68k-amigaos-gprof.

* Mon Dec 21 2026 Marcus Sundberg <marcus@marcussundberg.com> - 2.47^20261205gitaa875d54-1
- Update to AmigaPorts binutils 2.47 at tag m68k-amigaos-gcc-v16.2-rc28.

* Wed Dec 09 2026 Marcus Sundberg <marcus@marcussundberg.com> - 2.47^20261201git214c8f25-1
- Upgrade to AmigaPorts binutils 2.47 at tag m68k-amigaos-gcc-v16.2-rc27.

* Sun Dec 06 2026 Marcus Sundberg <marcus@marcussundberg.com> - 2.14^20151128git2a89d7fe-1
- Switch default to adtools binutils 2.14 and support --with=2_9_1 for 2.9.1.

* Sun Dec 06 2026 Marcus Sundberg <marcus@marcussundberg.com> - 2.9.1^20170520git6c305f79-2
- Update spec file to conform to current Fedora packaging guidelines.

* Mon May 22 2017 Marcus Sundberg <marcus@marcussundberg.com> - 2.9.1-20170520_2
- Make it work on 64 bit platforms.

* Sat May 20 2017 Marcus Sundberg <marcus@marcussundberg.com> - 2.9.1-20170520_1
- Initial RPM packaging.
