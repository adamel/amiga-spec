%define gitbase https://github.com/cnvogelg/amitools
%define gitdate 20170316
%define gitcommit fdc4d32d6cb418088771733cc82c379cd10ef4c4
%define unmangled_version %{gitcommit}
%define gitshort fdc4d32d

Summary: A package to support development with classic Amiga m68k systems
Name: amitools
Version: 0.1_%{gitdate}_%{gitshort}
Release: 1%{?dist}
Source0: %{gitbase}/archive/%{gitcommit}/%{name}-%{unmangled_version}.tar.gz
License: GPLv2
Group: Development/Tools
BuildRoot: %{_tmppath}/%{name}-%{version}-%{release}-buildroot
Vendor: Christian Vogelgsang <chris@vogelgsang.org>
URL: %{gitbase}

BuildRequires: python
BuildRequires: python-setuptools
BuildRequires: python-devel
BuildRequires: Cython >= 0.21

%description
amitools is a collection of (currently python 2.x only) tools that I've
written to work with Amiga OS binaries and files on Mac OS X. But they
should work on all other platforms supporting Pythons, too.

I focus with my tools on classic Amiga setups, i.e. a 680x0 based system with
Amiga OS 1.x - 3.x running on it. However, this is an open project, so you can
provide other Amiga support, too.

The tools are mostly developer-oriented, so a background in Amiga programming
will be very helpful.

%prep
%setup -n %{name}-%{unmangled_version} -n %{name}-%{unmangled_version}

%build
env CFLAGS="$RPM_OPT_FLAGS" python setup.py build

%install
python setup.py install --single-version-externally-managed -O1 --root=$RPM_BUILD_ROOT --record=INSTALLED_FILES

%clean
rm -rf $RPM_BUILD_ROOT

%files -f INSTALLED_FILES
%defattr(-,root,root)
