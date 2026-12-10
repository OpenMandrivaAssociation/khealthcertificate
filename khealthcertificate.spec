%define plasmaver %(echo %{version} |cut -d. -f1-3)
%define stable %([ "$(echo %{version} |cut -d. -f2)" -ge 80 -o "$(echo %{version} |cut -d. -f3)" -ge 80 ] && echo -n un; echo -n stable)
%define libname %mklibname KHealthCertificate
%define develname %mklibname KHealthCertificate -d

Summary:	Digital vaccination, test and recovery certificate parsing
Name:		khealthcertificate
Version:	26.12.0
Release:	1
License:	LGPLv2+
Group:		System/Libraries
URL:		https://invent.kde.org/pim/khealthcertificate
Source0:	http://download.kde.org/%{stable}/release-service/%{version}/src/%{name}-%{version}.tar.xz

BuildSystem:	cmake
BuildOption:	-DKDE_INSTALL_USE_QT_SYS_PATHS:BOOL=ON
BuildOption:	-DBUILD_TESTING:BOOL=OFF

BuildRequires:	cmake(ECM)
BuildRequires:	cmake(Qt6Core)
BuildRequires:	cmake(Qt6Network)
BuildRequires:	cmake(Qt6Qml)
BuildRequires:	cmake(Qt6Test)
BuildRequires:	cmake(KF6Archive)
BuildRequires:	cmake(KF6Codecs)
BuildRequires:	cmake(KF6I18n)
BuildRequires:	pkgconfig(libcrypto)
BuildRequires:	pkgconfig(zlib)

%description
Library for parsing digital vaccination, test and recovery certificates
(EU DCC, SHC, DIVOC, ICAO VDS, NL CoronaCheck).

%package -n %{libname}
Summary:	Digital health certificate parsing library
Group:		System/Libraries

%description -n %{libname}
Shared library for parsing digital vaccination, test and recovery
certificates.

%package -n %{develname}
Summary:	Development files for %{name}
Group:		Development/KDE and Qt
Requires:	%{libname} = %{EVRD}

%description -n %{develname}
Headers and CMake files for %{name}.

%prep
%autosetup -p1

%files
%{_qtdir}/qml/org/kde/khealthcertificate
%{_datadir}/qlogging-categories6/*

%files -n %{libname}
%license LICENSES/*
%{_libdir}/libKHealthCertificate.so.*

%files -n %{develname}
%{_includedir}/KHealthCertificate
%{_libdir}/libKHealthCertificate.so
%{_libdir}/cmake/KHealthCertificate
