%global agcc_tag v16.2-rc28

# Target libraries are m68k AmigaOS archives; do not run host strip/debuginfo.
%global debug_package %{nil}
%global __os_install_post %{nil}

Name:           amigaos-m68k-vbcc
Version:        0.9h
Release:        1%{?dist}
Summary:        AmigaOS and Kickstart 1.3 target libraries, headers, and configs for vbcc
License:        LicenseRef-vbcc
URL:            https://aminet.net/package/dev/c/vbcc_target_m68k-amiga
Source0:        https://aminet.net/dev/c/vbcc_target_m68k-amiga.lha
Source1:        https://aminet.net/dev/c/vbcc_target_m68k-kick13.lha
Source2:        https://github.com/AmigaPorts/m68k-amigaos-gcc/archive/refs/tags/%{agcc_tag}/m68k-amigaos-gcc-%{agcc_tag}.tar.gz
BuildArch:      noarch

BuildRequires:  lha
BuildRequires:  rsync
Requires:       vbcc
Requires:       vasm
Requires:       vlink
Requires:       amigaos-m68k-ndk

%description
Target headers, startup objects, C runtime libraries, and vc configuration
files for building AmigaOS 2.x/3.x (vc.config, aos68k, aos68km, aos68kr) and
Kickstart 1.3 (kick13) m68k executables with vbcc.


%prep
%setup -q -c -T
mkdir -p _amiga _kick13 _agcc
(cd _amiga && lha xfq %{SOURCE0})
(cd _kick13 && lha xfq %{SOURCE1})
tar -xzf %{SOURCE2} -C _agcc


%build
# Prebuilt m68k target archives and static config templates.


%install
install -d -m 0755 \
    %{buildroot}%{_prefix}/m68k-amigaos/vbcc/include \
    %{buildroot}%{_prefix}/m68k-amigaos/vbcc/lib \
    %{buildroot}%{_prefix}/m68k-kick13/vbcc/include \
    %{buildroot}%{_prefix}/m68k-kick13/vbcc/lib \
    %{buildroot}%{_sysconfdir}

rsync -a --no-group _amiga/vbcc_target_m68k-amigaos/targets/m68k-amigaos/include/ \
    %{buildroot}%{_prefix}/m68k-amigaos/vbcc/include/
rsync -a --no-group _amiga/vbcc_target_m68k-amigaos/targets/m68k-amigaos/lib/ \
    %{buildroot}%{_prefix}/m68k-amigaos/vbcc/lib/

rsync -a --no-group _kick13/vbcc_target_m68k-kick13/targets/m68k-kick13/include/ \
    %{buildroot}%{_prefix}/m68k-kick13/vbcc/include/
rsync -a --no-group _kick13/vbcc_target_m68k-kick13/targets/m68k-kick13/lib/ \
    %{buildroot}%{_prefix}/m68k-kick13/vbcc/lib/

AG="$(echo _agcc/m68k-amigaos-gcc-*)"
tr -d '\r' < "$AG/patches/vbcc/vc.config" \
    | sed -e "s|PREFIX|%{_prefix}|g" > %{buildroot}%{_sysconfdir}/vc.config
for c in aos68k aos68km aos68kr kick13; do
    tr -d '\r' < "$AG/patches/vbcc/${c}.config" \
        | sed -e "s|PREFIX|%{_prefix}|g" > %{buildroot}%{_sysconfdir}/${c}
done
ln -s kick13 %{buildroot}%{_sysconfdir}/kick13.config
chmod 0644 \
    %{buildroot}%{_sysconfdir}/vc.config \
    %{buildroot}%{_sysconfdir}/aos68k \
    %{buildroot}%{_sysconfdir}/aos68km \
    %{buildroot}%{_sysconfdir}/aos68kr \
    %{buildroot}%{_sysconfdir}/kick13


%files
%{_prefix}/m68k-amigaos/vbcc/
%{_prefix}/m68k-kick13/vbcc/
%config(noreplace) %{_sysconfdir}/vc.config
%config(noreplace) %{_sysconfdir}/aos68k
%config(noreplace) %{_sysconfdir}/aos68km
%config(noreplace) %{_sysconfdir}/aos68kr
%config(noreplace) %{_sysconfdir}/kick13
%{_sysconfdir}/kick13.config


%changelog
* Mon Dec 21 2026 Marcus Sundberg <marcus@marcussundberg.com> - 0.9h-1
- Initial RPM packaging of vbcc m68k-amigaos and m68k-kick13 targets with AmigaPorts v16.2-rc28 configs.
