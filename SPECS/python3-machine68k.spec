Name:           python3-machine68k
Version:        0.5.3
Release:        1%{?dist}
Summary:        Cython binding for the Musashi m68k CPU/system emulator
License:        GPL-2.0-or-later
URL:            https://github.com/cnvogelg/machine68k
Source0:        https://github.com/cnvogelg/machine68k/archive/refs/tags/v%{version}/machine68k-%{version}.tar.gz

BuildRequires:  gcc
BuildRequires:  pyproject-rpm-macros
BuildRequires:  python3-cython >= 3.0
BuildRequires:  python3-devel
BuildRequires:  python3-packaging >= 24.2
BuildRequires:  python3-pip
BuildRequires:  python3-setuptools
BuildRequires:  python3-setuptools_scm >= 8
BuildRequires:  python3-wheel

%description
machine68k provides Python/Cython bindings for the Musashi Motorola 680x0 CPU
and memory/traps system emulator, used by amitools (vamos).


%prep
%autosetup -n machine68k-%{version}
%if 0%{?rhel} && 0%{?rhel} <= 10
# EL10 ships setuptools 69, which does not support PEP 639 string license syntax.
sed -i \
    -e 's/setuptools>=77/setuptools/' \
    -e 's/^license = "GPL-2\.0-or-later"$/license = {text = "GPL-2.0-or-later"}/' \
    pyproject.toml
%endif


%build
export SETUPTOOLS_SCM_PRETEND_VERSION=%{version}
%pyproject_wheel


%install
%pyproject_install
rm -rf %{buildroot}%{python3_sitearch}/musashi \
       %{buildroot}%{python3_sitearch}/win
%pyproject_save_files machine68k


%files -f %{pyproject_files}
%doc README.md


%changelog
* Mon Dec 28 2026 Marcus Sundberg <marcus@marcussundberg.com> - 0.5.3-1
- Initial RPM packaging of cnvogelg/machine68k 0.5.3.
