%define pkgname faraday-net_http
Summary:	Faraday adapter for Net::HTTP
Name:		ruby-%{pkgname}
Version:	3.4.2
Release:	1
License:	MIT
Group:		Development/Languages
Source0:	https://rubygems.org/downloads/%{pkgname}-%{version}.gem
# Source0-md5:	e26dd63d13fa7e96d8138f4f258546e0
URL:		https://github.com/lostisland/faraday-net_http
BuildRequires:	rpm-rubyprov
BuildRequires:	rpmbuild(macros) >= 1.665
Requires:	ruby-net-http >= 0.5
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Faraday adapter for Net::HTTP.

%prep
%setup -q -n %{pkgname}-%{version}

%build
%__gem_helper spec

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT{%{ruby_vendorlibdir},%{ruby_specdir}}
cp -a lib/* $RPM_BUILD_ROOT%{ruby_vendorlibdir}
cp -p %{pkgname}-%{version}.gemspec $RPM_BUILD_ROOT%{ruby_specdir}

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc README.md LICENSE.md
%dir %{ruby_vendorlibdir}/faraday
%dir %{ruby_vendorlibdir}/faraday/adapter
%{ruby_vendorlibdir}/faraday/net_http.rb
%{ruby_vendorlibdir}/faraday/net_http
%{ruby_vendorlibdir}/faraday/adapter/net_http.rb
%{ruby_specdir}/%{pkgname}-%{version}.gemspec
