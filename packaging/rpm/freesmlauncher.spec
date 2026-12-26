%global qt_major 6
%global min_qt_version 6.8

Name:           freesmlauncher
Version:        3.1.0
Release:        1%{?dist}
Summary:        An open source launcher for Minecraft

License:        GPL-3.0-only AND Apache-2.0 AND LGPL-3.0-only AND LGPL-2.1 AND MIT AND BSD-3-Clause
URL:            https://freesmlauncher.org/
Source0:        https://github.com/FreesmTeam/FreesmLauncher/releases/download/%{version}/FreesmLauncher-%{version}.tar.gz

ExcludeArch:    %{ix86}

BuildRequires:  cmake >= 3.25
BuildRequires:  ninja-build
BuildRequires:  extra-cmake-modules
BuildRequires:  gcc-c++
%if 0%{?fedora} >= 43
BuildRequires:  java-25-openjdk-devel
%else
BuildRequires:  java-21-openjdk-devel
%endif
BuildRequires:  desktop-file-utils
BuildRequires:  pkgconfig(gamemode)
BuildRequires:  pkgconfig(libarchive)
BuildRequires:  pkgconfig(libcmark)
BuildRequires:  pkgconfig(libqrencode)
BuildRequires:  pkgconfig(scdoc)
BuildRequires:  pkgconfig(tomlplusplus)
BuildRequires:  pkgconfig(zlib)
BuildRequires:  cmake(Qt%{qt_major}Concurrent) >= %{min_qt_version}
BuildRequires:  cmake(Qt%{qt_major}Core) >= %{min_qt_version}
BuildRequires:  cmake(Qt%{qt_major}CoreTools) >= %{min_qt_version}
BuildRequires:  cmake(Qt%{qt_major}Network) >= %{min_qt_version}
BuildRequires:  cmake(Qt%{qt_major}NetworkAuth) >= %{min_qt_version}
BuildRequires:  cmake(Qt%{qt_major}OpenGL) >= %{min_qt_version}
BuildRequires:  cmake(Qt%{qt_major}Test) >= %{min_qt_version}
BuildRequires:  cmake(Qt%{qt_major}Widgets) >= %{min_qt_version}
BuildRequires:  cmake(Qt%{qt_major}Xml) >= %{min_qt_version}

Requires:       hicolor-icon-theme
Requires:       qt%{qt_major}-qtimageformats
Requires:       qt%{qt_major}-qtsvg
Requires:       pciutils
Recommends:     mesa-demos
%if 0%{?fedora} >= 43
Recommends:     java-25-openjdk
%else
Recommends:     java-21-openjdk
%endif
Suggests:       gamemode

%description
Freesm Launcher is a custom launcher for Minecraft that allows you to easily
manage multiple installations of Minecraft at once. It is based on Prism
Launcher and removes offline account restrictions.

%prep
%autosetup -n FreesmLauncher-%{version}

%build
%cmake \
  -G Ninja \
  -DLauncher_QT_VERSION_MAJOR=%{qt_major} \
  -DLauncher_BUILD_PLATFORM=Fedora \
  -DLauncher_ENABLE_JAVA_DOWNLOADER=ON
%cmake_build

%install
%cmake_install

%check
%ctest
desktop-file-validate %{buildroot}%{_datadir}/applications/org.freesmlauncher.FreesmLauncher.desktop

%files
%doc docs/README.md
%license LICENSE docs/COPYING.md
%{_bindir}/freesmlauncher
%{_datadir}/FreesmLauncher/
%{_datadir}/applications/org.freesmlauncher.FreesmLauncher.desktop
%{_datadir}/icons/hicolor/scalable/apps/org.freesmlauncher.FreesmLauncher.svg
%{_datadir}/icons/hicolor/256x256/apps/org.freesmlauncher.FreesmLauncher.png
%{_datadir}/mime/packages/org.freesmlauncher.FreesmLauncher.xml
%{_metainfodir}/org.freesmlauncher.FreesmLauncher.metainfo.xml
%{_datadir}/qlogging-categories*/FreesmLauncher.categories
%{_mandir}/man6/freesmlauncher.6*

%changelog
* Sat Dec 26 2026 Freesm Launcher Contributors <https://freesmlauncher.org/> - 3.1.0-1
- Initial Fedora package.
