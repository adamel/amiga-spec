Name:           amitools
Version:        0.11.0
Release:        1%{?dist}
Summary:        Tools to support development with classic Amiga m68k systems
License:        GPL-2.0-or-later
URL:            https://github.com/cnvogelg/amitools
Source0:        https://github.com/cnvogelg/amitools/archive/refs/tags/v%{version}/%{name}-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  pyproject-rpm-macros
BuildRequires:  python3-cython >= 3.0
BuildRequires:  python3-devel
BuildRequires:  python3-pip
BuildRequires:  python3-setuptools
BuildRequires:  python3-setuptools_scm
BuildRequires:  python3-wheel

Requires:       python3-greenlet
Requires:       python3-machine68k >= 0.5.3

%description
amitools is a collection of Python tools to work with AmigaOS binaries, disk
images, ROMs, and files on Linux (xdftool, xdfscan, hunktool, rdbtool,
romtool, fdtool, icontool, geotool, typetool, and vamos).


%prep
%autosetup -n %{name}-%{version}
%if 0%{?rhel} && 0%{?rhel} <= 10
# EL10 ships setuptools 69, which does not support PEP 639 string license syntax.
sed -i \
    -e 's/^license = "GPL-2\.0-or-later"$/license = {text = "GPL-2.0-or-later"}/' \
    pyproject.toml
%endif


%build
export SETUPTOOLS_SCM_PRETEND_VERSION=%{version}
%pyproject_wheel


%install
%pyproject_install
%pyproject_save_files amitools


%files -f %{pyproject_files}
%doc README.md
%{_bindir}/fdtool
%{_bindir}/geotool
%{_bindir}/hunktool
%{_bindir}/icontool
%{_bindir}/rdbtool
%{_bindir}/romtool
%{_bindir}/typetool
%{_bindir}/vamos
%{_bindir}/vamos-rcli
%{_bindir}/vamosd
%{_bindir}/vamospath
%{_bindir}/vamostool
%{_bindir}/xdfscan
%{_bindir}/xdftool


%changelog
* Mon Dec 28 2026 Marcus Sundberg <marcus@marcussundberg.com> - 0.11.0-1
- Update to amitools 0.11.0 (noarch, PEP 517 build, requires python3-machine68k).

* Sun Dec 06 2026 Marcus Sundberg <marcus@marcussundberg.com> - 0.1^20170316gitfdc4d32d-1
- Update spec file to conform to current Fedora packaging guidelines.

* Sun Apr 09 2017 Marcus Sundberg <marcus@marcussundberg.com> - 0.1_20170316_fdc4d32d-1
- Initial RPM packaging.
