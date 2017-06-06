%define gitdate 20170520
%define gitrev eef13d1aba997f0f5ace10762bb6686b9fcb3c12
%define gitshort eef13d1a
%define _target m68k-amigaos

# Do not strip static archives, as they are in Amiga format.
%global __os_install_post     %{_rpmconfigdir}/brp-compress \
    %{_rpmconfigdir}/brp-strip %{__strip} \
    %{_rpmconfigdir}/brp-strip-comment-note %{__strip} %{__objdump} \
%{nil}

Name:		amigaos-m68k-gcc
Version:	2.95.3
Release:	%{gitdate}_1%{?dist}
Summary:	Cross-compiled version of binutils for AmigaOS M68k
Group:		Development/Languages
License:	GPLv2+
URL:		https://github.com/cahirwpz/amigaos-gcc-%{version}
Source0:	https://github.com/cahirwpz/amigaos-gcc-%{version}/archive/%{gitrev}/amigaos-gcc-%{version}-%{gitrev}.tar.gz

BuildRequires:	amigaos-m68k-binutils
BuildRequires:	texinfo4

Requires:	amigaos-m68k-binutils


%description


%prep
%setup -q -n amigaos-gcc-%{version}-%{gitrev}
%ifarch x86_64
# Support x86_64 as build/host.
sed -i -e 's/i\[34567\]86-\*-linux-gnu\*/i[34567]86-*-linux-gnu*|%{_arch}-*-linux-gnu*/' gcc/configure
mkdir gcc/config/%{_arch}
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
# The same flags are used when compiling for target, so just use a
# basic set instead of the RPM defaults.
CFLAGS="-O2 -g -pipe -Wall" CXXFLAGS="-O2 -g -pipe -Wall" %configure \
	--target=%{_target} --program-prefix=%{_target}- \
	--enable-languages=c,c++ --enable-version-specific-runtime-libs
# Need to make these first for parallel build to work.
make -C gcc toplev.o
%make_build all-gcc MAKEINFO=makeinfo CFLAGS_FOR_TARGET=-noixemul


%install
rm -rf $RPM_BUILD_ROOT
# DESTDIR not supported by old gcc.
%makeinstall


%files
%{_bindir}/%{_target}-c++
%{_bindir}/%{_target}-cpp
%{_bindir}/%{_target}-g++
%{_bindir}/%{_target}-gcc
%{_bindir}/%{_target}-gcov
%{_bindir}/%{_target}-protoize
%{_bindir}/%{_target}-unprotoize
%dir %{_libdir}/gcc-lib
%dir %{_libdir}/gcc-lib/%{_target}
%dir %{_libdir}/gcc-lib/%{_target}/%{version}
%{_libdir}/gcc-lib/%{_target}/%{version}/SYSCALLS.c.X
%{_libdir}/gcc-lib/%{_target}/%{version}/cc1
%{_libdir}/gcc-lib/%{_target}/%{version}/cc1plus
%{_libdir}/gcc-lib/%{_target}/%{version}/collect2
%{_libdir}/gcc-lib/%{_target}/%{version}/cpp0
%{_libdir}/gcc-lib/%{_target}/%{version}/libgcc.a
%{_libdir}/gcc-lib/%{_target}/%{version}/specs
%dir %{_libdir}/gcc-lib/%{_target}/%{version}/include
%{_libdir}/gcc-lib/%{_target}/%{version}/include/README
%{_libdir}/gcc-lib/%{_target}/%{version}/include/*.h
%{_libdir}/gcc-lib/%{_target}/%{version}/include/exception
%{_libdir}/gcc-lib/%{_target}/%{version}/include/new
%{_libdir}/gcc-lib/%{_target}/%{version}/include/typeinfo
%dir %{_libdir}/gcc-lib/%{_target}/%{version}/libb
%{_libdir}/gcc-lib/%{_target}/%{version}/libb/libgcc.a
%dir %{_libdir}/gcc-lib/%{_target}/%{version}/libb/libm020
%{_libdir}/gcc-lib/%{_target}/%{version}/libb/libm020/libgcc.a
%dir %{_libdir}/gcc-lib/%{_target}/%{version}/libb32
%dir %{_libdir}/gcc-lib/%{_target}/%{version}/libb32/libm020
%{_libdir}/gcc-lib/%{_target}/%{version}/libb32/libm020/libgcc.a
%dir %{_libdir}/gcc-lib/%{_target}/%{version}/libm020
%{_libdir}/gcc-lib/%{_target}/%{version}/libm020/libgcc.a
%{_mandir}/man1/%{_target}-*.1.gz
# Omit these.
%exclude %{_bindir}/%{_target}-c++filt
%exclude %{_libdir}/libiberty.a
%exclude %{_infodir}/*.gz


%changelog
* Sat May 20 2017 Marcus Sundberg <marcus@marcussundberg.com> - 2.95.3-20170520_1
- Initial RPM packaging.
