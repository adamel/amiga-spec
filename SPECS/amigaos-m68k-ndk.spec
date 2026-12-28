%global cross_target m68k-amigaos
%global sdk_root %{_prefix}/%{cross_target}
%global agcc_tag v16.2-rc29
%global rc_tag m68k-amigaos-gcc-v16.2-rc29

Name:           amigaos-m68k-ndk
Epoch:          1
Version:        3.2
Release:        3%{?dist}
Summary:        AmigaOS 3.2 Native Development Kit
License:        LicenseRef-Callaway-Proprietary
URL:            https://aminet.net/package/dev/misc/NDK3.2
Source0:        https://aminet.net/dev/misc/NDK3.2.lha
Source1:        https://github.com/AmigaPorts/m68k-amigaos-gcc/archive/refs/tags/%{agcc_tag}/m68k-amigaos-gcc-%{agcc_tag}.tar.gz
Source2:        https://github.com/AmigaPorts/amiga-netinclude/archive/refs/tags/%{rc_tag}/amiga-netinclude-%{rc_tag}.tar.gz
BuildArch:      noarch

BuildRequires:  fd2sfd
BuildRequires:  lha
BuildRequires:  patch
BuildRequires:  rsync
BuildRequires:  sfdc >= 1.15^20261224git20f180e3

%description
AmigaOS 3.2 Native Development Kit headers (with AmigaPorts %{agcc_tag}
patches and amiga-netinclude), generated GCC proto/inline/LVO headers,
NDK 1.3 headers, and SFD/FD files for m68k-amigaos cross-development.


%prep
%setup -q -c -T
mkdir -p NDK3.2 _agcc _netinc
(cd NDK3.2 && lha xfq %{SOURCE0})
tar -xzf %{SOURCE1} -C _agcc
tar -xzf %{SOURCE2} -C _netinc

AG="$(echo _agcc/m68k-amigaos-gcc-*)"
"$AG/scripts/sdk-patch" NDK3.2 $(find "$AG/patches/NDK3.2" -name '*.diff' | sort)
rsync -a --no-group --exclude='*.diff' "$AG/patches/NDK3.2/" NDK3.2/
cp -p NDK3.2/SANA+RoadshowTCP-IP/include/devices/sana2.h \
      NDK3.2/SANA+RoadshowTCP-IP/include/devices/sana2specialstats.h \
      NDK3.2/Include_H/devices/


%build
# Stage ndk-include and generate proto/inline/lvo headers with sfdc.
mkdir -p stage/ndk-include/proto stage/ndk-include/inline stage/ndk-include/lvo
mkdir -p stage/ndk13-include/proto stage/ndk13-include/lvo

rsync -a --no-group --exclude=proto --exclude=inline NDK3.2/Include_H/ stage/ndk-include/
for f in stage/ndk-include/clib/*protos.h; do
    [ -f "$f" ] || continue
    LC_CTYPE=C sed -i -E 's/([a-zA-Z0-9 _]*)([[:blank:]]+|\*)([a-zA-Z0-9_]+)\(/\1\2 __stdargs \3(/g' "$f"
done
rsync -a --no-group NDK3.2/Include_I/ stage/ndk-include/

install -p -m 0644 NDK3.2/Include_H/proto/alib.h stage/ndk-include/proto/
install -p -m 0644 NDK3.2/Include_H/proto/cardres.h stage/ndk-include/proto/
install -p -m 0644 NDK3.2/Include_H/inline/alib.h stage/ndk-include/inline/
install -p -m 0644 NDK3.2/Include_H/inline/stubs.h stage/ndk-include/inline/
install -p -m 0644 NDK3.2/Include_H/inline/macros.h stage/ndk-include/inline/

NETINC="$(echo _netinc/amiga-netinclude-*)"
# Copy amiga-netinclude headers (excluding inline headers that sfdc will generate from NDK's Roadshow SFDs)
NET_EXCLUDES=""
for sfd in NDK3.2/SANA+RoadshowTCP-IP/sfd/*_lib.sfd; do
    [ -f "$sfd" ] || continue
    base=$(basename "$sfd" _lib.sfd)
    NET_EXCLUDES="$NET_EXCLUDES --exclude=/inline/${base}.h"
done
rsync -a --no-group $NET_EXCLUDES "$NETINC/include/" stage/ndk-include/

# Generate proto, inline, and lvo headers for NDK SFDs
for sfd in NDK3.2/SFD/*_lib.sfd; do
    [ -f "$sfd" ] || continue
    base=$(basename "$sfd" _lib.sfd)
    sfdc --target=m68k-amigaos     --mode=proto  --output="stage/ndk-include/proto/${base}.h"       "$sfd"
    sfdc --target=m68k-gcc-amigaos --mode=macros --output="stage/ndk-include/inline/${base}.h"      "$sfd"
    sfdc --target=m68kvbcc-amigaos --mode=macros --output="stage/ndk-include/inline/${base}_protos.h" "$sfd"
    sfdc --target=m68k-amigaos     --mode=lvo    --output="stage/ndk-include/lvo/${base}_lib.i"     "$sfd"
done

# Generate inline and lvo headers (not proto: amiga-netinclude supplies proto/) for Roadshow SFDs
for sfd in NDK3.2/SANA+RoadshowTCP-IP/sfd/*_lib.sfd; do
    [ -f "$sfd" ] || continue
    base=$(basename "$sfd" _lib.sfd)
    sfdc --target=m68k-gcc-amigaos --mode=macros --output="stage/ndk-include/inline/${base}.h"      "$sfd"
    sfdc --target=m68kvbcc-amigaos --mode=macros --output="stage/ndk-include/inline/${base}_protos.h" "$sfd"
    sfdc --target=m68k-amigaos     --mode=lvo    --output="stage/ndk-include/lvo/${base}_lib.i"     "$sfd"
done

# Populate ndk13-include (emulated NDK 1.3 from NDK 3.2, matching upstream Makefile)
mkdir -p stage/ndk13-include/inline stage/ndk13-include/proto stage/ndk13-include/lvo
mkdir -p stage/ndk/lib/fd13 stage/ndk/lib/sfd13
AG="$(echo _agcc/m68k-amigaos-gcc-*)"
while read -r p; do
    p=$(echo "$p" | tr -d '\r\n')
    [ -n "$p" ] || continue
    [ -f "stage/ndk-include/$p" ] || continue
    mkdir -p "stage/ndk13-include/$(dirname "$p")"
    install -p -m 0644 "stage/ndk-include/$p" "stage/ndk13-include/$p"
done < "$AG/patches/ndk13/hfiles"

while read -r p; do
    p=$(echo "$p" | tr -d '\r\n')
    [ -n "$p" ] || continue
    mkdir -p "stage/ndk13-include/$(dirname "$p")"
    if grep -q V36 "stage/ndk-include/$p"; then
        LC_CTYPE=C sed -n -e '/#ifndef[[:space:]]*CLIB/,/V36/p' "stage/ndk-include/$p" \
            | sed -e 's/__stdargs//g' > "stage/ndk13-include/$p"
        printf '#ifdef __cplusplus\n}\n#endif /* __cplusplus */\n#endif\n' >> "stage/ndk13-include/$p"
    else
        LC_CTYPE=C sed -e 's/__stdargs//g' "stage/ndk-include/$p" > "stage/ndk13-include/$p"
    fi
done < "$AG/patches/ndk13/chfiles"

while read -r p; do
    p=$(echo "$p" | tr -d '\r\n')
    [ -n "$p" ] || continue
    mkdir -p "stage/ndk13-include/$(dirname "$p")"
    echo "" > "stage/ndk13-include/$p"
done < "$AG/patches/ndk13/ehfiles"

printf '#undef\tEXECNAME\n#define\tEXECNAME\t"exec.library"\n' > stage/ndk13-include/exec/execname.h

while read -r p; do
    p=$(echo "$p" | tr -d '\r\n')
    [ -n "$p" ] || continue
    LC_CTYPE=C sed -n -e '/##base/,/V36/P' "NDK3.2/FD/$p" > "stage/ndk/lib/fd13/$p"
done < "$AG/patches/ndk13/fdfiles"

for i in stage/ndk/lib/fd13/*; do
    base=$(basename "$i" _lib.fd)
    fd2sfd "$i" "stage/ndk13-include/clib/${base}_protos.h" -o "stage/ndk/lib/sfd13/$(basename "$i" .fd).sfd"
done

for i in stage/ndk/lib/sfd13/*; do
    base=$(basename "$i" _lib.sfd)
    sfdc --target=m68k-gcc-amigaos --mode=macros --output="stage/ndk13-include/inline/${base}.h" "$i"
    sfdc --target=m68kvbcc-amigaos --mode=macros --output="stage/ndk13-include/inline/${base}_protos.h" "$i"
    sfdc --target=m68k-amigaos --mode=proto --output="stage/ndk13-include/proto/${base}.h" "$i"
done

for i in stage/ndk13-include/clib/*protos.h; do
    [ -f "$i" ] || continue
    LC_CTYPE=C sed -i -E 's/([a-zA-Z0-9 _]*)([[:blank:]]+|\*)([a-zA-Z0-9_]+)\(/\1\2 __stdargs \3(/g' "$i"
done


%install
install -d -m 0755 \
    %{buildroot}%{sdk_root}/include \
    %{buildroot}%{sdk_root}/ndk-include \
    %{buildroot}%{sdk_root}/ndk13-include \
    %{buildroot}%{sdk_root}/ndk/lib/fd \
    %{buildroot}%{sdk_root}/ndk/lib/fd13 \
    %{buildroot}%{sdk_root}/ndk/lib/sfd \
    %{buildroot}%{sdk_root}/ndk/lib/sfd13 \
    %{buildroot}%{sdk_root}/ndk/lib/libs

cp -a stage/ndk-include/.   %{buildroot}%{sdk_root}/ndk-include/
cp -a stage/ndk13-include/. %{buildroot}%{sdk_root}/ndk13-include/
cp -a NDK3.2/FD/.           %{buildroot}%{sdk_root}/ndk/lib/fd/
cp -a stage/ndk/lib/fd13/.  %{buildroot}%{sdk_root}/ndk/lib/fd13/
cp -a NDK3.2/SFD/.          %{buildroot}%{sdk_root}/ndk/lib/sfd/
cp -a stage/ndk/lib/sfd13/. %{buildroot}%{sdk_root}/ndk/lib/sfd13/
cp -a NDK3.2/lib/.          %{buildroot}%{sdk_root}/ndk/lib/libs/


%files
%dir %{sdk_root}/include
%{sdk_root}/ndk-include/
%{sdk_root}/ndk13-include/
%{sdk_root}/ndk/


%changelog
* Mon Dec 28 2026 Marcus Sundberg <marcus@marcussundberg.com> - 1:3.2-3
- Update to AmigaPorts m68k-amigaos-gcc v16.2-rc29.

* Mon Dec 21 2026 Marcus Sundberg <marcus@marcussundberg.com> - 1:3.2-2
- Update AmigaPorts patches and amiga-netinclude to v16.2-rc28.

* Wed Dec 09 2026 Marcus Sundberg <marcus@marcussundberg.com> - 1:3.2-1
- Upgrade to NDK 3.2 with AmigaPorts v16.2-rc27 patches, amiga-netinclude, and ndk13-include.

* Sun Dec 06 2026 Marcus Sundberg <marcus@marcussundberg.com> - 3.9-2
- Use inline/alib.h from the fd2sfd package.

* Sun Dec 06 2026 Marcus Sundberg <marcus@marcussundberg.com> - 3.9-1
- Complete NDK 3.9 packaging with sfdc-generated proto/inline/LVO headers.
