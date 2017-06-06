Name:		amigaos-m68k-ndk
Version:	3.9
Release:	1%{?dist}
Summary:	AmigaOS NDK
Group:		Development/Languages
License:	Proprietary
URL:		http://www.haage-partner.de/amiga/aos39/index-e.html
Source0:	http://www.haage-partner.de/download/AmigaOS/NDK39.lha
Source1:	lhaextract

BuildRequires:	python

%description


%prep
%setup -q


%build
%configure
make %{?_smp_mflags}


%install
rm -rf $RPM_BUILD_ROOT
%make_install


%files
%doc



%changelog
