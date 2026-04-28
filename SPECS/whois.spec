Name:           whois
Version:        5.6.6
Release:        1%{?dist}
License:        GPL-2.0-or-later
URL:            https://github.com/rfc1036/whois
Source0:        https://github.com/rfc1036/whois/archive/refs/tags/v%{version}.tar.gz#%{name}-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

Summary:        A tool to retrieve information about domain and IP address owners
Summary(ru):    Инструмент для получения информации о владельцах доменов и IP-адресов

BuildRequires:  make
BuildRequires:  openssl-devel
BuildRequires:  perl
BuildRequires:  pkg-config
BuildRequires:  xz-devel

%description
The whois program retrieves information about domain names and IP address
allocations from WHOIS databases. It supports multiple query types and can be
used with various WHOIS servers worldwide.

%description -l ru
Программа whois позволяет получать информацию о владельцах доменных имён и
IP-адресов из соответствующих баз данных. Утилита поддерживает различные
протоколы и может использоваться для запросов к различным whois-серверам по
всему миру.

%package nls
Summary:        NLS support for the whois utility
Summary(ru):    Поддержка национальных языков (NLS) для whois
BuildArch:      noarch

%description -n %{name}-nls
This subpackage contains translation files for whois to provide localized
messages.

%description -l ru -n %{name}-nls
Подпакет содержит файлы переводов для whois, обеспечивающие локализованные
сообщения.

%prep
%autosetup -n %{name}-%{version}

%build
%make_build HAVE_LIBIDN2=1 HAVE_ICONV=1 HAVE_CRYPT_GENSALT=1

%install
%make_install
%find_lang %{name}

%files
%defattr(-,root,root,-)
%{_bindir}/whois
%{_mandir}/man1/whois.*
%{_mandir}/man5/whois.*
%{_datadir}/bash-completion/completions/whois
%exclude %{_bindir}/mkpasswd
%exclude %{_mandir}/man1/mkpasswd.*
%exclude %{_datadir}/bash-completion/completions/mkpasswd

%files nls -f %{name}.lang
%defattr(-,root,root,-)

%changelog
* Tue Apr 28 2026 ООО "НАЙС СОФТ ГРУПП" <niceos@ncsgp.ru> - 5.6.6-1
- EN: - Update whois to 5.6.6 (upstream minor update)
- RU: - Обновление whois до версии 5.6.6 (мелкое обновление от upstream)


* Sat Jan 10 2026 NiceOS Team <niceos@ncsgp.ru> - 5.5.23-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
