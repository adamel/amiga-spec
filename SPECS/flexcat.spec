%define sddir %{_prefix}/lib/%{name}

Name:		flexcat
Version:	2.18
Release:	1%{?dist}
Summary:	Tool to create Amiga localization catalogs
Group:		Development/Tools
License:	GPLv2+
URL:		https://github.com/adtools/flexcat
Source0:	https://github.com/adtools/flexcat/archive/2.18/flexcat-2.18.tar.gz

BuildRequires:	texinfo

Requires(post):	info
Requires(preun):info

%description
FlexCat is a tool to create Amiga localization catalogs similar to
what the good-old CatComp tool does. However, it can also create
source and header files for developers and can be used on other
platforms (Unix, Windows, etc.)


%prep
%setup -q


%build
make %{?_smp_mflags}


%install
rm -rf $RPM_BUILD_ROOT
install -D -m 0755 src/bin_unix/flexcat $RPM_BUILD_ROOT%{_bindir}/flexcat
install -d -m 0755 $RPM_BUILD_ROOT%{sddir}
install -m 0644 src/sd/*.cc $RPM_BUILD_ROOT%{sddir}/
install -m 0644 src/sd/*.h $RPM_BUILD_ROOT%{sddir}/
install -m 0644 src/sd/*.sd $RPM_BUILD_ROOT%{sddir}/
makeinfo --force doc/FlexCat_english.texinfo > doc/%{name}.info
install -D -m 0644 doc/%{name}.info $RPM_BUILD_ROOT%{_infodir}/%{name}.info

%clean
rm -rf $RPM_BUILD_ROOT


%post
/sbin/install-info %{_infodir}/%{name}.info %{_infodir}/dir || :

%preun
if [ $1 = 0 ] ; then
	/sbin/install-info --delete %{_infodir}/%{name}.info %{_infodir}/dir || :
fi


%files
%doc COPYING
%doc doc/FlexCat.readme
%doc src/sd/*.readme
%doc %{_infodir}/%{name}.info.gz
%{_bindir}/flexcat
%dir %{sddir}
%{sddir}/*.cc
%{sddir}/*.h
%{sddir}/*.sd

%changelog
* Wed May 17 2017 Marcus Sundberg <marcus@marcussundberg.com> - 2.18-1
- Initial packaging of flexcat 2.18.
