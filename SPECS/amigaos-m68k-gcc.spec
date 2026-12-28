%global gcc_ver 16.2.1b
%global gcc_snap 20261224gitf4252cbc
%global gcc_major 16
%global rc_tag m68k-amigaos-gcc-v16.2-rc29
%global cross_target m68k-amigaos
%global _lto_cflags %{nil}

# Do not strip target static archives, as they are in Amiga hunk format.
%global __os_install_post %{_rpmconfigdir}/brp-compress \
    %{_rpmconfigdir}/brp-strip %{__strip} \
    %{_rpmconfigdir}/brp-strip-comment-note %{__strip} %{__objdump} \
    %{nil}

Name:           amigaos-m68k-gcc
Version:        %{gcc_ver}^%{gcc_snap}
Release:        1%{?dist}
Summary:        Cross-compiler GCC for AmigaOS m68k
License:        GPL-3.0-or-later
URL:            https://github.com/AmigaPorts/gcc
Source0:        https://github.com/AmigaPorts/gcc/archive/refs/tags/%{rc_tag}/gcc-%{rc_tag}.tar.gz
Source1:        https://github.com/AmigaPorts/newlib-cygwin/archive/refs/tags/%{rc_tag}/newlib-cygwin-%{rc_tag}.tar.gz

BuildRequires:  amigaos-m68k-binutils >= 2.47^20261220git0f83cca5
BuildRequires:  amigaos-m68k-ndk >= 1:3.2-3
BuildRequires:  bison
BuildRequires:  flex
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  gmp-devel
BuildRequires:  libmpc-devel
BuildRequires:  make
BuildRequires:  mpfr-devel
BuildRequires:  rsync

Requires:       amigaos-m68k-binutils >= 2.47^20261220git0f83cca5
Recommends:     amigaos-m68k-gcc-libs >= %{gcc_ver}^%{gcc_snap}

%description
Cross-compiling GNU Compiler Collection (GCC %{gcc_ver}, AmigaPorts %{rc_tag})
targeting AmigaOS on Motorola 680x0 (m68k).


%prep
%autosetup -n gcc-%{rc_tag} -p1
mkdir -p _newlib _headers
tar -xzf %{SOURCE1} -C _newlib
NL="$(echo _newlib/newlib-cygwin-*)"
rsync -a --no-group "$NL/newlib/libc/include/" _headers/
rsync -a --no-group "$NL/newlib/libc/sys/amigaos/include/" _headers/


%build
mkdir -p _build
cd _build
OPT_FLAGS="$(echo '%{optflags}' | sed 's/-Werror=format-security//g')"
CFLAGS="$OPT_FLAGS" CXXFLAGS="$OPT_FLAGS" ../configure \
    --prefix=%{_prefix} \
    --libdir=%{_libdir} \
    --libexecdir=%{_libexecdir} \
    --mandir=%{_mandir} \
    --infodir=%{_infodir} \
    --target=%{cross_target} \
    --program-prefix=%{cross_target}- \
    --enable-languages=c,c++ \
    --enable-version-specific-runtime-libs \
    --with-gcc-major-version-only \
    --without-headers \
    --without-zstd \
    --disable-nls \
    --disable-shared \
    --disable-libssp \
    --disable-libquadmath \
    --disable-libcc1 \
    --disable-wchar_t \
    --disable-libstdcxx-filesystem-ts \
    --enable-clocale=generic \
    --enable-threads=amigaos \
    --disable-werror
%make_build all-gcc all-target-libgcc CFLAGS_FOR_TARGET="-g -O2 -isystem $PWD/../_headers" MAKEINFO=true


%install
make -C _build install-gcc install-target-libgcc DESTDIR=%{buildroot} MAKEINFO=true

# Remove staged bootstrap headers (owned by amigaos-m68k-newlib) and files that conflict with binutils/native gcc.
rm -rf %{buildroot}%{_prefix}/%{cross_target}/sys-include \
       %{buildroot}%{_infodir} \
       %{buildroot}%{_datadir}/gcc-%{gcc_major} \
       %{buildroot}%{_datadir}/locale \
       %{buildroot}%{_mandir}/man7 \
       %{buildroot}%{_libdir}/libiberty.a


%files
%license COPYING COPYING3
%{_bindir}/%{cross_target}-*
%dir %{_libdir}/gcc
%dir %{_libdir}/gcc/%{cross_target}
%{_libdir}/gcc/%{cross_target}/%{gcc_major}/
%dir %{_libexecdir}/gcc
%dir %{_libexecdir}/gcc/%{cross_target}
%{_libexecdir}/gcc/%{cross_target}/%{gcc_major}/
%{_mandir}/man1/%{cross_target}-*.1*


%changelog
* Mon Dec 28 2026 Marcus Sundberg <marcus@marcussundberg.com> - 16.2.1b^20261224gitf4252cbc-1
- Update to AmigaPorts m68k-amigaos-gcc v16.2-rc29.

* Mon Dec 21 2026 Marcus Sundberg <marcus@marcussundberg.com> - 16.2.1b^20261211gitc17f0792-2
- Recommend amigaos-m68k-gcc-libs (libatomic, libstdc++).

* Mon Dec 21 2026 Marcus Sundberg <marcus@marcussundberg.com> - 16.2.1b^20261211gitc17f0792-1
- Update to AmigaPorts GCC 16.2 at tag m68k-amigaos-gcc-v16.2-rc28.

* Wed Dec 09 2026 Marcus Sundberg <marcus@marcussundberg.com> - 16.2.1b^20261202gitcb2239b7-1
- Upgrade to AmigaPorts GCC 16.2 at tag m68k-amigaos-gcc-v16.2-rc27.

* Sun Dec 06 2026 Marcus Sundberg <marcus@marcussundberg.com> - 2.95.3^20170520giteef13d1a-3
- Prototype amigaos_function_arg() in amigaos.h to prevent 64-bit rtx truncation.

* Sun Dec 06 2026 Marcus Sundberg <marcus@marcussundberg.com> - 2.95.3^20170520giteef13d1a-2
- Define REAL_ARITHMETIC so 64-bit host cc1 handles m68881 CONST_DOUBLE constraints.

* Sun Dec 06 2026 Marcus Sundberg <marcus@marcussundberg.com> - 2.95.3^20170520giteef13d1a-1
- Update spec file to conform to current Fedora packaging guidelines.
- Fix Summary typo, drop texinfo4 BuildRequires in favor of MAKEINFO=true.

* Sat May 20 2017 Marcus Sundberg <marcus@marcussundberg.com> - 2.95.3-20170520_1
- Initial RPM packaging.
