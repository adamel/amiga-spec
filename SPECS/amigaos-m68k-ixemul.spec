%global cross_target m68k-amigaos
%global sdk_root %{_prefix}/%{cross_target}
%global agcc_tag v16.2-rc28

# Target libraries are m68k AmigaOS archives; do not run host strip/debuginfo.
%global debug_package %{nil}
%global __os_install_post %{nil}

Name:           amigaos-m68k-ixemul
Version:        80.2
Release:        2%{?dist}
Summary:        AmigaOS m68k ixemul C runtime SDK (-mcrt=ixemul)
License:        GPL-2.0-or-later AND BSD-3-Clause
URL:            https://aminet.net/package/dev/lib/ixemul-80.2-m68k
Source0:        https://aminet.net/dev/lib/ixemul-80.2-m68k.lha
Source1:        https://github.com/AmigaPorts/m68k-amigaos-gcc/archive/refs/tags/%{agcc_tag}/m68k-amigaos-gcc-%{agcc_tag}.tar.gz
BuildArch:      noarch

BuildRequires:  amigaos-m68k-binutils >= 2.47^20261205gitaa875d54
BuildRequires:  lha
BuildRequires:  patch
BuildRequires:  rsync

%description
ixemul 80.2 SDK (headers, startup code, stub libraries, and runtime AmigaOS
libraries) with AmigaPorts %{agcc_tag} GCC 16.2 compatibility fixes
(-mcrt=ixemul).


%prep
%setup -q -c -T
mkdir -p _ixemul _agcc
(cd _ixemul && lha xfq %{SOURCE0})
tar -xzf %{SOURCE1} -C _agcc

AG="$(echo _agcc/m68k-amigaos-gcc-*)"
"$AG/scripts/sdk-patch" _ixemul/gg/include "$AG/patches/ixemul/sys/time.h.diff"
rsync -a --no-group --exclude='*.diff' "$AG/patches/ixemul/" _ixemul/gg/include/
rm -f _ixemul/gg/include/stddef.h \
      _ixemul/gg/include/stdarg.h \
      _ixemul/gg/include/float.h \
      _ixemul/gg/include/varargs.h \
      _ixemul/gg/include/math-68881.h


%build
for lib in \
    _ixemul/gg/lib/libc.a \
    _ixemul/gg/lib/libc_p.a \
    _ixemul/gg/lib/libb/libc.a \
    _ixemul/gg/lib/libb32/libm020/libc.a; do
    [ -f "$lib" ] && %{cross_target}-ranlib "$lib"
done
printf '!<arch>\n' > _ixemul/gg/lib/libm.a


%install
install -d -m 0755 \
    %{buildroot}%{sdk_root}/ixemul/libs \
    %{buildroot}%{sdk_root}/ixemul/libs-020fpu
rsync -a --no-group _ixemul/gg/ %{buildroot}%{sdk_root}/ixemul/
install -p -m 0644 _ixemul/Sys/libs/ixemul000.library     %{buildroot}%{sdk_root}/ixemul/libs/ixemul.library
install -p -m 0644 _ixemul/Sys/libs/ixnet000.library      %{buildroot}%{sdk_root}/ixemul/libs/ixnet.library
install -p -m 0644 _ixemul/Sys/libs/ixemul020-fpu.library %{buildroot}%{sdk_root}/ixemul/libs-020fpu/ixemul.library
install -p -m 0644 _ixemul/Sys/libs/ixnet020.library      %{buildroot}%{sdk_root}/ixemul/libs-020fpu/ixnet.library


%files
%{sdk_root}/ixemul/


%changelog
* Mon Dec 21 2026 Marcus Sundberg <marcus@marcussundberg.com> - 80.2-2
- Update AmigaPorts header patches to v16.2-rc28.

* Wed Dec 09 2026 Marcus Sundberg <marcus@marcussundberg.com> - 80.2-1
- Package ixemul 80.2 SDK with AmigaPorts v16.2-rc27 header fixes (-mcrt=ixemul).
