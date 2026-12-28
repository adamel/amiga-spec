Name:           volamos
Version:        0.28.0
Release:        1%{?dist}
Summary:        Rust-native user-mode runtime for classic AmigaOS m68k CLI binaries
License:        MIT OR Apache-2.0
URL:            https://github.com/sidick/volamos
Source0:        https://github.com/sidick/volamos/archive/refs/tags/v%{version}/volamos-%{version}.tar.gz

BuildRequires:  cargo
BuildRequires:  rust >= 1.85

%description
volamos is a Rust-native, Wine-style runtime for classic AmigaOS m68k CLI
binaries. It runs 68k console programs (compilers, assemblers, linkers,
and testsuite binaries) directly on Linux by emulating the m68k CPU and
reimplementing exec.library and dos.library calls at the API boundary.


%prep
%autosetup -n volamos-%{version}


%build
CARGO_PROFILE_RELEASE_DEBUG=2 cargo build --release --locked


%install
install -p -D -m 0755 target/release/volamos %{buildroot}%{_bindir}/volamos
target/release/volamos --man-page > volamos.1
install -p -D -m 0644 volamos.1 %{buildroot}%{_mandir}/man1/volamos.1
target/release/volamos --completions bash > volamos.bash
install -p -D -m 0644 volamos.bash %{buildroot}%{_datadir}/bash-completion/completions/volamos


%files
%doc README.md
%{_bindir}/volamos
%{_mandir}/man1/volamos.1*
%{_datadir}/bash-completion/completions/volamos


%changelog
* Mon Dec 28 2026 Marcus Sundberg <marcus@marcussundberg.com> - 0.28.0-1
- Update to volamos 0.28.0.

* Mon Dec 21 2026 Marcus Sundberg <marcus@marcussundberg.com> - 0.25.0-1
- Initial RPM packaging of volamos 0.25.0.
