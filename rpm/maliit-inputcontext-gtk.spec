Name:		maliit-inputcontext-gtk
Summary:	Maliit input method plugin for GTK
Version:	0.99.1
Release:	1
License:	LGPLv2
URL:		https://github.com/maliit/inputcontext-gtk/
Source0:	%{name}-%{version}.tar.bz2
Patch1:		0001-Update-the-widget-state-more-often.patch
Patch2:		0002-Use-asynchronous-D-Bus-calls.patch
Patch3:		0003-Use-keysym-defines-from-GDK-instead-of-X11.patch

BuildRequires:	pkgconfig(gtk+-3.0)
BuildRequires:	pkgconfig(maliit-glib)

%description
Input context implementation allowing to use Maliit as an input method in GTK.

%prep
%autosetup -p1 -n %{name}-%{version}/inputcontext-gtk

%build
%cmake -DCMAKE_INSTALL_PREFIX=/usr -DENABLE_GTK2=OFF
%cmake_build

%install
%cmake_install

%post
if [ -x %{_bindir}/gtk-query-immodules-3.0 ]; then
  %{_bindir}/gtk-query-immodules-3.0 --update-cache >/dev/null 2>&1 || :
fi

%postun
if [ -x %{_bindir}/gtk-query-immodules-3.0 ]; then
  %{_bindir}/gtk-query-immodules-3.0 --update-cache >/dev/null 2>&1 || :
fi

%files
%license LICENSE.LGPL
%{_libdir}/gtk-3.0/3.0.0/immodules/im-maliit.so

%changelog

