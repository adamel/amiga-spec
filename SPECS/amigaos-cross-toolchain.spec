%global gitdate 20170513
%global gitrev 7366ec9c00288a66baed6ad1d29f8efc554ab507
%global gitshort 7366ec9c

Name:           amigaos-cross-toolchain
Version:        0^%{gitdate}git%{gitshort}
Release:        1%{?dist}
Summary:        AmigaOS cross-compiler toolchain
License:        GPL-2.0-or-later
URL:            https://github.com/cahirwpz/amigaos-cross-toolchain
Source0:        %{name}-%{gitdate}.tar.gz
Source10:       http://ftp.gnu.org/gnu/m4/m4-1.4.17.tar.gz
Source11:       http://ftp.gnu.org/gnu/gawk/gawk-3.1.8.tar.gz
Source12:       http://ftp.gnu.org/gnu/autoconf/autoconf-2.13.tar.gz
Source13:       http://ftp.gnu.org/gnu/bison/bison-1.35.tar.gz
Source14:       http://ftp.gnu.org/gnu/texinfo/texinfo-4.12.tar.gz
Source15:       http://ftp.gnu.org/gnu/automake/automake-1.15.tar.gz
Source16:       http://ftp.uk.freesbie.org/sites/distfiles.gentoo.org/distfiles/flex-2.5.4a.tar.gz
Source17:       http://www.haage-partner.de/download/AmigaOS/NDK39.lha
Source18:       ftp://ftp.exotica.org.uk/mirrors/geekgadgets/amiga/m68k/snapshots/990529/bin/libamiga-bin.tgz
Source19:       ftp://ftp.exotica.org.uk/mirrors/geekgadgets/amiga/m68k/snapshots/990529/src/libm-5.4-src.tgz
Source20:       http://downloads.sf.net/project/amiga/ixemul.library/48.2/ixemul-src.lha
Source21:       http://sun.hasenbraten.de/vasm/release/vasm.tar.gz
Source22:       http://sun.hasenbraten.de/vlink/release/vlink.tar.gz
Source23:       http://www.ibaug.de/vbcc/vbcc.tar.gz
Source24:       http://aminet.net/dev/asm/ira.lha
Source25:       http://sun.hasenbraten.de/~frank/projects/download/vdam68k.tar.gz
Source26:       http://mail.pb-owl.de/~frank/vbcc/current/vbcc_target_m68k-amigaos.lha

BuildRequires:  byacc
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  git-core
BuildRequires:  gperf
BuildRequires:  make
BuildRequires:  ncurses-devel
BuildRequires:  python3
BuildRequires:  python3-devel

%description
Cross-toolchain build wrapper for AmigaOS m68k targets.


%prep
%autosetup -n %{name}
mkdir -p .build-m68k/archives
cp -p %{SOURCE10} .build-m68k/archives/
cp -p %{SOURCE11} .build-m68k/archives/
cp -p %{SOURCE12} .build-m68k/archives/
cp -p %{SOURCE13} .build-m68k/archives/
cp -p %{SOURCE14} .build-m68k/archives/
cp -p %{SOURCE15} .build-m68k/archives/
cp -p %{SOURCE16} .build-m68k/archives/flex-2.5.4.tar.gz
cp -p %{SOURCE17} .build-m68k/archives/NDK_3.9.lha
cp -p %{SOURCE18} .build-m68k/archives/libamiga.tar.gz
cp -p %{SOURCE19} .build-m68k/archives/libm-5.4.tar.gz
cp -p %{SOURCE20} .build-m68k/archives/ixemul-48.2.lha
cp -p %{SOURCE21} .build-m68k/archives/
cp -p %{SOURCE22} .build-m68k/archives/
cp -p %{SOURCE23} .build-m68k/archives/
cp -p %{SOURCE24} .build-m68k/archives/
cp -p %{SOURCE25} .build-m68k/archives/
cp -p %{SOURCE26} .build-m68k/archives/vclib.lha


%build


%install
RPM_BUILD_ROOT=%{buildroot} ./toolchain-m68k --prefix=%{_prefix} build


%files


%changelog
* Sun Dec 06 2026 Marcus Sundberg <marcus@marcussundberg.com> - 0^20170513git7366ec9c-1
- Update spec file to conform to current Fedora packaging guidelines.

* Sun May 14 2017 Marcus Sundberg <marcus@marcussundberg.com> - 20170513_7366ec9c-1
- Initial build.
