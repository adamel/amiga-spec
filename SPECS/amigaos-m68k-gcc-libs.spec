%global gcc_ver 16.2.1b
%global gcc_snap 20261224gitf4252cbc
%global gcc_major 16
%global rc_tag m68k-amigaos-gcc-v16.2-rc29
%global cross_target m68k-amigaos
%global gcc_lib_root %{_prefix}/lib64/gcc/%{cross_target}/%{gcc_major}

# Target libraries are m68k AmigaOS archives; do not run host strip/debuginfo.
%global debug_package %{nil}
%global __os_install_post %{nil}

Name:           amigaos-m68k-gcc-libs
Version:        %{gcc_ver}^%{gcc_snap}
Release:        1%{?dist}
Summary:        Target runtime libraries (libatomic, libstdc++) for AmigaOS m68k GCC
License:        GPL-3.0-or-later WITH GCC-exception-3.1
URL:            https://github.com/AmigaPorts/gcc
Source0:        https://github.com/AmigaPorts/gcc/archive/refs/tags/%{rc_tag}/gcc-%{rc_tag}.tar.gz
BuildArch:      noarch

BuildRequires:  amigaos-m68k-binutils >= 2.47^20261220git0f83cca5
BuildRequires:  amigaos-m68k-gcc >= %{gcc_ver}^%{gcc_snap}
BuildRequires:  amigaos-m68k-libnix >= 4^20261222git796f3c37
BuildRequires:  amigaos-m68k-libpthread >= 0^20261210git622d69af
BuildRequires:  amigaos-m68k-ndk >= 1:3.2-3
BuildRequires:  amigaos-m68k-newlib >= 4.6.0^20261220git2fa03968
BuildRequires:  make

Requires:       amigaos-m68k-gcc >= %{gcc_ver}^%{gcc_snap}
Provides:       amigaos-m68k-libatomic = %{version}-%{release}
Provides:       amigaos-m68k-libstdc++ = %{version}-%{release}

%description
Target runtime libraries (libatomic, libstdc++, libsupc++) and C++ standard
library headers for AmigaOS m68k GCC %{gcc_ver} (AmigaPorts %{rc_tag}).


%prep
%setup -q -c -T
tar -xzf %{SOURCE0} --strip-components=1 \
    --exclude='*/gcc/testsuite/*' \
    --exclude='*/gcc/ada/*' \
    --exclude='*/gcc/fortran/*' \
    --exclude='*/gcc/go/*' \
    --exclude='*/gcc/rust/*'


%build
SRCDIR="$PWD"
unset CFLAGS CXXFLAGS LDFLAGS
mkdir -p _build/gcc/{libb,libm020/libm881,libb/libm020/libm881,libb32/libm020/libm881} \
         _build/%{cross_target}/libatomic \
         _build/%{cross_target}/libstdc++-v3
for d in "" libb libm020 libm020/libm881 libb/libm020 libb/libm020/libm881 libb32/libm020 libb32/libm020/libm881; do
    mkdir -p "_build/%{cross_target}/${d:+$d/}libgcc"
    ln -sf "$SRCDIR/libgcc/gthr-amigaos.h" "_build/%{cross_target}/${d:+$d/}libgcc/gthr-default.h"
done

(
  cd _build/%{cross_target}/libatomic
  CC="%{cross_target}-gcc -fno-link-libatomic" \
  AR=%{cross_target}-ar \
  RANLIB=%{cross_target}-ranlib \
  CFLAGS="-g -O2" \
  "$SRCDIR/libatomic/configure" \
      --host=%{cross_target} \
      --prefix=%{_prefix} \
      --libdir=%{_prefix}/lib64 \
      --enable-version-specific-runtime-libs \
      --with-gcc-major-version-only \
      --enable-multilib \
      --disable-shared \
      --disable-werror
  %make_build
)

(
  cd _build/%{cross_target}/libstdc++-v3
  CC="%{cross_target}-gcc -fno-link-libatomic" \
  CXX="%{cross_target}-g++ -fno-link-libatomic" \
  AR=%{cross_target}-ar \
  RANLIB=%{cross_target}-ranlib \
  CFLAGS="-O2" \
  CXXFLAGS="-Os" \
  "$SRCDIR/libstdc++-v3/configure" \
      --host=%{cross_target} \
      --with-cross-host=%{_build} \
      --prefix=%{_prefix} \
      --libdir=%{_prefix}/lib64 \
      --includedir=%{_prefix}/%{cross_target}/include \
      --enable-version-specific-runtime-libs \
      --with-gcc-major-version-only \
      --disable-nls \
      --disable-shared \
      --disable-wchar_t \
      --disable-libstdcxx-filesystem-ts \
      --disable-libstdcxx-pch \
      --enable-clocale=newlib \
      --enable-multilib \
      --disable-werror
  %make_build
)


%install
make -C _build/%{cross_target}/libatomic install DESTDIR=%{buildroot}
make -C _build/%{cross_target}/libstdc++-v3 install DESTDIR=%{buildroot}

# Remove libtool archives and python gdb pretty-printer helpers.
find %{buildroot} -name '*.la' -delete
find %{buildroot} -name '*-gdb.py' -delete
rm -rf %{buildroot}%{_datadir}


%files
%license COPYING COPYING3 COPYING.RUNTIME
%{gcc_lib_root}/include/c++/
%{gcc_lib_root}/libatomic*.a
%{gcc_lib_root}/libnew_noexc.a
%{gcc_lib_root}/libstdc++*.a
%{gcc_lib_root}/libstdc++.modules.json
%{gcc_lib_root}/libsupc++.a
%{gcc_lib_root}/*/libatomic*.a
%{gcc_lib_root}/*/libnew_noexc.a
%{gcc_lib_root}/*/libstdc++*.a
%{gcc_lib_root}/*/libstdc++.modules.json
%{gcc_lib_root}/*/libsupc++.a
%{gcc_lib_root}/*/*/libatomic*.a
%{gcc_lib_root}/*/*/libnew_noexc.a
%{gcc_lib_root}/*/*/libstdc++*.a
%{gcc_lib_root}/*/*/libstdc++.modules.json
%{gcc_lib_root}/*/*/libsupc++.a
%{gcc_lib_root}/*/*/*/libatomic*.a
%{gcc_lib_root}/*/*/*/libnew_noexc.a
%{gcc_lib_root}/*/*/*/libstdc++*.a
%{gcc_lib_root}/*/*/*/libstdc++.modules.json
%{gcc_lib_root}/*/*/*/libsupc++.a


%changelog
* Mon Dec 28 2026 Marcus Sundberg <marcus@marcussundberg.com> - 16.2.1b^20261224gitf4252cbc-1
- Update to AmigaPorts m68k-amigaos-gcc v16.2-rc29.

* Mon Dec 21 2026 Marcus Sundberg <marcus@marcussundberg.com> - 16.2.1b^20261211gitc17f0792-2
- Mirror upstream CXXFLAGS_FOR_TARGET="-Os" for libstdc++-v3.

* Mon Dec 21 2026 Marcus Sundberg <marcus@marcussundberg.com> - 16.2.1b^20261211gitc17f0792-1
- Initial RPM packaging of AmigaPorts GCC 16.2 target libraries (libatomic, libstdc++).
