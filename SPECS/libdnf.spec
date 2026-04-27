%global libsolv_version        0.7.31
%global libmodulemd_version    2.13.0
%global librepo_version        1.18.0
%global dnf_conflict           4.11.0
%global swig_version           3.0.12
%global libdnf_major_version   0
%global libdnf_minor_version   75
%global libdnf_micro_version   0

%define __cmake_in_source_build 1

Name:           libdnf
Version:        %{libdnf_major_version}.%{libdnf_minor_version}.%{libdnf_micro_version}
Release:        1%{?dist}
Summary:        Utilities and libraries for package management
Summary(ru):    Утилиты и библиотеки для управления пакетами

License:        LGPL-2.1-or-later
URL:            https://github.com/rpm-software-management/libdnf
Source0:        %{url}/archive/%{version}/%{name}-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  cmake
BuildRequires:  gcc
BuildRequires:  gettext
BuildRequires:  libsolv-devel >= %{libsolv_version}
BuildRequires:  pkgconfig(cppunit)
BuildRequires:  pkgconfig(gio-unix-2.0) >= 2.46.0
BuildRequires:  pkgconfig(json-c)
BuildRequires:  pkgconfig(librepo) >= %{librepo_version}
BuildRequires:  pkgconfig(modulemd-2.0) >= %{libmodulemd_version}
BuildRequires:  pkgconfig(smartcols)
BuildRequires:  pkgconfig(sqlite3)
BuildRequires:  rpm-devel >= 4.15.0

Requires:       libmodulemd%{?_isa} >= %{libmodulemd_version}
Requires:       librepo%{?_isa} >= %{librepo_version}
Requires:       libsolv%{?_isa} >= %{libsolv_version}

%description
libdnf provides a high-level API for package management on RPM-based systems. It
is used by tools such as DNF and related package managers to perform package
operations like install, remove, and upgrade, and to work efficiently with
repositories.

%description -l ru
libdnf предоставляет высокоуровневый API для управления пакетами в системах на
базе RPM. Используется такими инструментами, как dnf и другими менеджерами
пакетов, для операций установки, удаления и обновления, а также для эффективной
работы с репозиториями.

%package        devel
Summary:        Development files for libdnf library
Summary(ru):    Файлы разработки для библиотеки libdnf
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       libsolv-devel%{?_isa} >= %{libsolv_version}

%description -n %{name}-devel
Header files, pkg-config metadata and development symlinks for building
applications against libdnf.

%description -l ru -n %{name}-devel
Заголовочные файлы, метаданные pkg-config и ссылки для разработки, необходимые
для сборки приложений, использующих libdnf.

%package        -n python3-%{name}
Summary:        Python 3 bindings for the libdnf library
Summary(ru):    Python 3 привязки для библиотеки libdnf
Requires:       %{name}%{?_isa} = %{version}-%{release}

BuildRequires:  python3-devel
BuildRequires:  python3-sphinx
BuildRequires:  swig >= %{swig_version}

%description -n python3-%{name}
Python 3 bindings for libdnf, allowing applications and tools written in Python
to use libdnf functionality.

%description -l ru -n python3-%{name}
Python 3 привязки для libdnf, позволяющие приложениям и инструментам на Python
использовать функциональность libdnf.

%package        -n python3-hawkey
Summary:        Python 3 library for working with the libdnf package management system
Summary(ru):    Python 3 библиотека для работы с системой управления пакетами libdnf
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       python3-%{name} = %{version}-%{release}
Obsoletes:      platform-python-hawkey < %{version}-%{release}

BuildRequires:  python3-devel

%description -n python3-hawkey
Python 3 bindings for the Hawkey API contained within libdnf, providing a lower
level interface for package queries and dependency handling.

%description -l ru -n python3-hawkey
Python 3 привязки для API Hawkey, входящего в состав libdnf, предоставляющие
низкоуровневый интерфейс для запросов к пакетам и обработки зависимостей.

%prep
%autosetup -p1
mkdir -p build-py3

%build
pushd build-py3
%cmake -DPYTHON_DESIRED:FILEPATH=%{__python3} \
       -DLIBDNF_MAJOR_VERSION=%{libdnf_major_version} \
       -DLIBDNF_MINOR_VERSION=%{libdnf_minor_version} \
       -DLIBDNF_MICRO_VERSION=%{libdnf_micro_version} \
       -DWITH_GIR=0 \
       -DWITH_MAN=0 \
       -Dgtkdoc=0 \
       ../
%make_build
popd

%check
pushd build-py3
%{__make} ARGS="-V" test
popd

%install
pushd build-py3
%make_install
popd

%find_lang %{name}

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files -f %{name}.lang
%license COPYING
%doc AUTHORS README.md
%attr(0755,root,root) %{_libdir}/%{name}.so.*
%dir %{_libdir}/libdnf/
%dir %{_libdir}/libdnf/plugins/
%{_libdir}/libdnf/plugins/README

%files devel
%doc %{_datadir}/gtk-doc/html/%{name}/
%{_includedir}/%{name}/
%{_libdir}/%{name}.so
%{_libdir}/pkgconfig/%{name}.pc

%files -n python3-%{name}
%{python3_sitearch}/%{name}/
%{python3_sitearch}/%{name}-*.dist-info

%files -n python3-hawkey
%{python3_sitearch}/hawkey/*

%changelog
* Fri Jan 09 2026 NiceOS Team <niceos@ncsgp.ru> - 0.75.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
