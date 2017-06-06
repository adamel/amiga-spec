%define gitdate 20170513
%define gitrev 7366ec9c00288a66baed6ad1d29f8efc554ab507
%define gitshort 7366ec9c

Summary: AmigaOS cross compiler
Name: amigaos-cross-toolchain
Version: %{gitdate}_%{gitshort}
Release: 1%{?dist}
License: GPLv2+ and others
Group: Development/Languages
URL: https://github.com/cahirwpz/amigaos-cross-toolchain
Source0: %{name}-%{gitdate}.tar.gz
Source10: http://ftp.gnu.org/gnu/m4/m4-1.4.17.tar.gz
Source11: http://ftp.gnu.org/gnu/gawk/gawk-3.1.8.tar.gz
Source12: http://ftp.gnu.org/gnu/autoconf/autoconf-2.13.tar.gz
Source13: http://ftp.gnu.org/gnu/bison/bison-1.35.tar.gz
Source14: http://ftp.gnu.org/gnu/texinfo/texinfo-4.12.tar.gz
Source15: http://ftp.gnu.org/gnu/automake/automake-1.15.tar.gz
Source16: http://ftp.uk.freesbie.org/sites/distfiles.gentoo.org/distfiles/flex-2.5.4a.tar.gz
Source17: http://www.haage-partner.de/download/AmigaOS/NDK39.lha
Source18: ftp://ftp.exotica.org.uk/mirrors/geekgadgets/amiga/m68k/snapshots/990529/bin/libamiga-bin.tgz
Source19: ftp://ftp.exotica.org.uk/mirrors/geekgadgets/amiga/m68k/snapshots/990529/src/libm-5.4-src.tgz
Source20: http://downloads.sf.net/project/amiga/ixemul.library/48.2/ixemul-src.lha
Source21: http://sun.hasenbraten.de/vasm/release/vasm.tar.gz
Source22: http://sun.hasenbraten.de/vlink/release/vlink.tar.gz
Source23: http://www.ibaug.de/vbcc/vbcc.tar.gz
Source24: http://aminet.net/dev/asm/ira.lha
Source25: http://sun.hasenbraten.de/~frank/projects/download/vdam68k.tar.gz
Source26: http://mail.pb-owl.de/~frank/vbcc/current/vbcc_target_m68k-amigaos.lha
BuildRoot: %{_tmppath}/%{name}-%{version}-%{release}-root

BuildRequires: python
BuildRequires: git
BuildRequires: gperf
BuildRequires: byacc
BuildRequires: ncurses-devel
BuildRequires: python-devel

%description

%prep
%setup -q -n %{name}
mkdir -p .build-m68k/archives
cp %SOURCE10 .build-m68k/archives/
cp %SOURCE11 .build-m68k/archives/
cp %SOURCE12 .build-m68k/archives/
cp %SOURCE13 .build-m68k/archives/
cp %SOURCE14 .build-m68k/archives/
cp %SOURCE15 .build-m68k/archives/
cp %SOURCE16 .build-m68k/archives/flex-2.5.4.tar.gz
cp %SOURCE17 .build-m68k/archives/NDK_3.9.lha
cp %SOURCE18 .build-m68k/archives/libamiga.tar.gz
cp %SOURCE19 .build-m68k/archives/libm-5.4.tar.gz
cp %SOURCE20 .build-m68k/archives/ixemul-48.2.lha
cp %SOURCE21 .build-m68k/archives/
cp %SOURCE22 .build-m68k/archives/
cp %SOURCE23 .build-m68k/archives/
cp %SOURCE24 .build-m68k/archives/
cp %SOURCE25 .build-m68k/archives/
cp %SOURCE26 .build-m68k/archives/vclib.lha

%build

%install
rm -rf $RPM_BUILD_ROOT
RPM_BUILD_ROOT=$$RPM_BUILD_ROOT ./toolchain-m68k --prefix=/usr build

%clean
rm -rf $RPM_BUILD_ROOT


%files
%defattr(-,root,root,-)
%doc


%changelog
* Sun May 14 2017 Marcus Sundberg <marcus@marcussundberg.com> - cross-toolchain
- Initial build.

