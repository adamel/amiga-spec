%global gdb_ver 18.0.50
%global gdb_snap 20261220git0f83cca5
%global rc_tag m68k-amigaos-gcc-v16.2-rc29

%global cross_target m68k-amigaos
%global _lto_cflags %{nil}

Name:           amigaos-m68k-gdb
Version:        %{gdb_ver}^%{gdb_snap}
Release:        1%{?dist}
Summary:        Cross-debugger GDB for AmigaOS m68k
License:        GPL-3.0-or-later
URL:            https://github.com/AmigaPorts/binutils-gdb
Source0:        https://github.com/AmigaPorts/binutils-gdb/archive/refs/tags/%{rc_tag}/binutils-gdb-%{rc_tag}.tar.gz

BuildRequires:  bison
BuildRequires:  expat-devel
BuildRequires:  flex
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  gmp-devel
BuildRequires:  make
BuildRequires:  mpfr-devel
BuildRequires:  ncurses-devel
BuildRequires:  perl-interpreter
BuildRequires:  perl-podlators
BuildRequires:  xz-devel
BuildRequires:  zlib-devel

%description
Cross-debugging GNU Debugger (GDB %{gdb_ver}, AmigaPorts %{rc_tag}) targeting
AmigaOS on Motorola 680x0 (m68k), supporting remote debugging against volamos
or bgdbserver on AmigaOS.


%prep
%autosetup -n binutils-gdb-%{rc_tag} -p1


%build
mkdir -p _build
cd _build
CFLAGS="%{optflags}" CXXFLAGS="%{optflags}" ../configure \
    --prefix=%{_prefix} \
    --libdir=%{_libdir} \
    --datadir=%{_datadir}/%{name} \
    --mandir=%{_mandir} \
    --infodir=%{_infodir} \
    --target=%{cross_target} \
    --program-prefix=%{cross_target}- \
    --enable-targets=m68k-elf \
    --disable-binutils \
    --disable-gas \
    --disable-ld \
    --disable-gprof \
    --disable-gprofng \
    --disable-gold \
    --disable-sim \
    --disable-nls \
    --disable-rpath \
    --disable-werror \
    --with-expat \
    --without-msgpack \
    --without-python \
    --without-guile \
    --disable-source-highlight
%make_build all-gdb MAKEINFO=true


%install
make -C _build install-gdb DESTDIR=%{buildroot} MAKEINFO=true

# Remove host headers, info pages, and unprefixed man pages that conflict with native gdb.
rm -rf %{buildroot}%{_includedir} \
       %{buildroot}%{_infodir} \
       %{buildroot}%{_mandir}/man5 \
       %{buildroot}%{_datadir}/locale


%files
%license COPYING COPYING3
%{_bindir}/%{cross_target}-*
%{_datadir}/%{name}/
%{_mandir}/man1/%{cross_target}-*.1*


%changelog
* Mon Dec 28 2026 Marcus Sundberg <marcus@marcussundberg.com> - 18.0.50^20261220git0f83cca5-1
- Update to AmigaPorts m68k-amigaos-gcc v16.2-rc29.

* Mon Dec 21 2026 Marcus Sundberg <marcus@marcussundberg.com> - 18.0.50^20261205gitaa875d54-1
- Initial RPM packaging of AmigaPorts GDB at tag m68k-amigaos-gcc-v16.2-rc28.
