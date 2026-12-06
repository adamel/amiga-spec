%global gitdate 20170520
%global gitrev eef13d1aba997f0f5ace10762bb6686b9fcb3c12
%global gitshort eef13d1a
%global gcc_ver 2.95.3
%global cross_target m68k-amigaos

# Do not strip static archives, as they are in Amiga format.
%global __os_install_post %{_rpmconfigdir}/brp-compress \
    %{_rpmconfigdir}/brp-strip %{__strip} \
    %{_rpmconfigdir}/brp-strip-comment-note %{__strip} %{__objdump} \
    %{nil}

Name:           amigaos-m68k-gcc
Version:        %{gcc_ver}^%{gitdate}git%{gitshort}
Release:        1%{?dist}
Summary:        Cross-compiler GCC for AmigaOS m68k
License:        GPL-2.0-or-later
URL:            https://github.com/cahirwpz/amigaos-gcc-%{gcc_ver}
Source0:        https://github.com/cahirwpz/amigaos-gcc-%{gcc_ver}/archive/%{gitrev}/amigaos-gcc-%{gcc_ver}-%{gitrev}.tar.gz

BuildRequires:  amigaos-m68k-binutils
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  make

Requires:       amigaos-m68k-binutils

%description
Cross-compiling GNU Compiler Collection (GCC %{gcc_ver}) targeting AmigaOS
on Motorola 680x0 (m68k).


%prep
%autosetup -n amigaos-gcc-%{gcc_ver}-%{gitrev}
%ifarch x86_64
# Support x86_64 as build/host.
sed -i -e 's/i\[34567\]86-\*-linux-gnu\*/i[34567]86-*-linux-gnu*|%{_arch}-*-linux-gnu*/' gcc/configure
mkdir -p gcc/config/%{_arch}
cat <<EOF > gcc/config/%{_arch}/xm-%{_arch}.h
#ifndef %{_arch}
#define %{_arch}
#endif

#define FALSE 0
#define TRUE 1

#define HOST_BITS_PER_CHAR 8
#define HOST_BITS_PER_SHORT 16
#define HOST_BITS_PER_INT 32
#define HOST_BITS_PER_LONG 64
#define HOST_BITS_PER_LONGLONG 64

#define SUCCESS_EXIT_CODE 0
#define FATAL_EXIT_CODE 33

#include "tm.h"
EOF
%endif


%build
# The same flags are used when compiling for target, so use a basic set
# instead of the host RPM defaults.
CFLAGS="-O2 -g -pipe -Wall" CXXFLAGS="-O2 -g -pipe -Wall" %configure \
    --target=%{cross_target} --program-prefix=%{cross_target}- \
    --enable-languages=c,c++ --enable-version-specific-runtime-libs
# Need to make these first for parallel build to work.
make -C gcc toplev.o
%make_build all-gcc MAKEINFO=true CFLAGS_FOR_TARGET=-noixemul


%install
# DESTDIR is not supported by GCC 2.95.3; pass explicit install dirs.
make install-gcc \
    prefix=%{buildroot}%{_prefix} \
    exec_prefix=%{buildroot}%{_exec_prefix} \
    bindir=%{buildroot}%{_bindir} \
    libdir=%{buildroot}%{_libdir} \
    includedir=%{buildroot}%{_includedir} \
    mandir=%{buildroot}%{_mandir} \
    infodir=%{buildroot}%{_infodir} \
    datadir=%{buildroot}%{_datadir}

# Remove files that conflict with binutils or native gcc.
rm -f %{buildroot}%{_bindir}/%{cross_target}-c++filt \
      %{buildroot}%{_libdir}/libiberty.a
rm -rf %{buildroot}%{_infodir}


%files
%license COPYING
%{_bindir}/%{cross_target}-c++
%{_bindir}/%{cross_target}-cpp
%{_bindir}/%{cross_target}-g++
%{_bindir}/%{cross_target}-gcc
%{_bindir}/%{cross_target}-gcov
%{_bindir}/%{cross_target}-protoize
%{_bindir}/%{cross_target}-unprotoize
%dir %{_libdir}/gcc-lib
%dir %{_libdir}/gcc-lib/%{cross_target}
%dir %{_libdir}/gcc-lib/%{cross_target}/%{gcc_ver}
%{_libdir}/gcc-lib/%{cross_target}/%{gcc_ver}/SYSCALLS.c.X
%{_libdir}/gcc-lib/%{cross_target}/%{gcc_ver}/cc1
%{_libdir}/gcc-lib/%{cross_target}/%{gcc_ver}/cc1plus
%{_libdir}/gcc-lib/%{cross_target}/%{gcc_ver}/collect2
%{_libdir}/gcc-lib/%{cross_target}/%{gcc_ver}/cpp0
%{_libdir}/gcc-lib/%{cross_target}/%{gcc_ver}/libgcc.a
%{_libdir}/gcc-lib/%{cross_target}/%{gcc_ver}/specs
%dir %{_libdir}/gcc-lib/%{cross_target}/%{gcc_ver}/include
%{_libdir}/gcc-lib/%{cross_target}/%{gcc_ver}/include/README
%{_libdir}/gcc-lib/%{cross_target}/%{gcc_ver}/include/*.h
%{_libdir}/gcc-lib/%{cross_target}/%{gcc_ver}/include/exception
%{_libdir}/gcc-lib/%{cross_target}/%{gcc_ver}/include/new
%{_libdir}/gcc-lib/%{cross_target}/%{gcc_ver}/include/typeinfo
%dir %{_libdir}/gcc-lib/%{cross_target}/%{gcc_ver}/libb
%{_libdir}/gcc-lib/%{cross_target}/%{gcc_ver}/libb/libgcc.a
%dir %{_libdir}/gcc-lib/%{cross_target}/%{gcc_ver}/libb/libm020
%{_libdir}/gcc-lib/%{cross_target}/%{gcc_ver}/libb/libm020/libgcc.a
%dir %{_libdir}/gcc-lib/%{cross_target}/%{gcc_ver}/libb32
%dir %{_libdir}/gcc-lib/%{cross_target}/%{gcc_ver}/libb32/libm020
%{_libdir}/gcc-lib/%{cross_target}/%{gcc_ver}/libb32/libm020/libgcc.a
%dir %{_libdir}/gcc-lib/%{cross_target}/%{gcc_ver}/libm020
%{_libdir}/gcc-lib/%{cross_target}/%{gcc_ver}/libm020/libgcc.a
%{_mandir}/man1/%{cross_target}-*.1*


%changelog
* Sun Dec 06 2026 Marcus Sundberg <marcus@marcussundberg.com> - 2.95.3^20170520giteef13d1a-1
- Update spec file to conform to current Fedora packaging guidelines.
- Fix Summary typo, drop texinfo4 BuildRequires in favor of MAKEINFO=true.

* Sat May 20 2017 Marcus Sundberg <marcus@marcussundberg.com> - 2.95.3-20170520_1
- Initial RPM packaging.
