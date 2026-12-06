%global cross_target m68k-amigaos
%global sdk_root %{_prefix}/%{cross_target}

Name:           amigaos-m68k-ndk
Version:        3.9
Release:        2%{?dist}
Summary:        AmigaOS 3.9 Native Development Kit
# Proprietary AmigaOS NDK 3.9 license
License:        LicenseRef-Callaway-Proprietary
URL:            http://www.haage-partner.de/amiga/aos39/index-e.html
Source0:        http://www.haage-partner.de/download/AmigaOS/NDK39.lha
BuildArch:      noarch

BuildRequires:  bsdtar
BuildRequires:  fd2pragma
BuildRequires:  fd2sfd
BuildRequires:  sfdc

%description
AmigaOS 3.9 Native Development Kit headers, generated GCC proto/inline/LVO
headers, autodocs, and link libraries for m68k-amigaos cross-development.


%prep
%setup -q -c -T
bsdtar -xf %{SOURCE0}


%build
# Generate GCC proto, inline macro, and LVO headers from SFD files.
mkdir -p gen/proto gen/inline gen/lvo
for sfd in NDK_3.9/Include/sfd/*.sfd; do
    base=$(basename "$sfd" | cut -d_ -f1)
    sfdc --target=%{cross_target} --mode=proto --output="gen/proto/${base}.h" "$sfd"
    sfdc --target=%{cross_target} --mode=macros --output="gen/inline/${base}.h" "$sfd"
    sfdc --target=%{cross_target} --mode=lvo --output="gen/lvo/${base}_lib.i" "$sfd"
done


%install
# GCC searches .../m68k-amigaos/include/../ndk/include, so include/ must exist.
install -d -m 0755 \
    %{buildroot}%{sdk_root}/include \
    %{buildroot}%{sdk_root}/ndk/include/proto \
    %{buildroot}%{sdk_root}/ndk/include/inline \
    %{buildroot}%{sdk_root}/ndk/include/lvo \
    %{buildroot}%{sdk_root}/ndk/lib/fd \
    %{buildroot}%{sdk_root}/ndk/lib/sfd \
    %{buildroot}%{sdk_root}/ndk/doc

cp -a NDK_3.9/Include/include_h/. %{buildroot}%{sdk_root}/ndk/include/
cp -a NDK_3.9/Include/include_i/. %{buildroot}%{sdk_root}/ndk/include/
cp -a NDK_3.9/Include/fd/. %{buildroot}%{sdk_root}/ndk/lib/fd/
cp -a NDK_3.9/Include/sfd/. %{buildroot}%{sdk_root}/ndk/lib/sfd/
cp -a NDK_3.9/Include/linker_libs/. %{buildroot}%{sdk_root}/ndk/lib/
rm -f %{buildroot}%{sdk_root}/ndk/lib/README
cp -a NDK_3.9/Documentation/Autodocs/. %{buildroot}%{sdk_root}/ndk/doc/

cp -a gen/proto/. %{buildroot}%{sdk_root}/ndk/include/proto/
cp -a gen/inline/. %{buildroot}%{sdk_root}/ndk/include/inline/
cp -a gen/lvo/. %{buildroot}%{sdk_root}/ndk/include/lvo/

install -p -m 0644 %{_datadir}/fd2pragma/inline/macros.h %{buildroot}%{sdk_root}/ndk/include/inline/macros.h
install -p -m 0644 %{_datadir}/fd2pragma/inline/stubs.h %{buildroot}%{sdk_root}/ndk/include/inline/stubs.h
install -p -m 0644 %{_datadir}/fd2sfd/%{cross_target}/alib.h %{buildroot}%{sdk_root}/ndk/include/inline/alib.h

cat << 'EOF' > %{buildroot}%{sdk_root}/ndk/include/proto/alib.h
#ifndef PROTO_ALIB_H
#define PROTO_ALIB_H

#include <clib/alib_protos.h>

#ifdef __GNUC__
#include <inline/alib.h>
#endif /* __GNUC__ */

#endif /* PROTO_ALIB_H */
EOF


%files
%dir %{sdk_root}/include
%{sdk_root}/ndk/


%changelog
* Sun Dec 06 2026 Marcus Sundberg <marcus@marcussundberg.com> - 3.9-2
- Use inline/alib.h from the fd2sfd package.

* Sun Dec 06 2026 Marcus Sundberg <marcus@marcussundberg.com> - 3.9-1
- Complete NDK 3.9 packaging with sfdc-generated proto/inline/LVO headers.
