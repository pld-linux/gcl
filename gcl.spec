# NOTE: during build gcl0 processes take >1.7GB RAM each, so be careful with -j and low memory
# TODO:
# - package emacs-lisp files (if building with xemacs)
#
# Conditional build:
%bcond_with	sse2	# x86-32 SSE2 instructions for math
%bcond_without	xemacs	# emacs-lisp parts
#
%ifarch pentium4
%define	with_sse2
%endif
%define	tk_ver	8.5
Summary:	GNU Common Lisp system
Summary(pl.UTF-8):	System GNU Common Lisp
Name:		gcl
Version:	2.7.1
Release:	1
License:	LGPL v2
Group:		Development/Languages
Source0:	https://ftp.gnu.org/gnu/gcl/%{name}-%{version}.tar.gz
# Source0-md5:	e947f9e97302200c1e85f77ffe357b9b
Patch0:		%{name}-info.patch
Patch1:		%{name}-2.7.1-errata.patch
URL:		http://www.gnu.org/software/gcl/
BuildRequires:	autoconf >= 2.61
BuildRequires:	automake >= 1:1.16
# -std=gnu17
BuildRequires:	gcc >= 6:7
BuildRequires:	gmp-devel >= 4.0
BuildRequires:	libtirpc-devel
BuildRequires:	readline-devel
BuildRequires:	tcl-devel >= %{tk_ver}
BuildRequires:	texinfo
BuildRequires:	tk-devel >= %{tk_ver}
%{?with_xemacs:BuildRequires:	xemacs}
BuildRequires:	xorg-lib-libX11-devel
%if %{with sse2}
Requires:	cpuinfo(sse2)
%endif
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
The GNU Common Lisp system, based on KCL.

%description -l pl.UTF-8
System GNU Common Lisp, oparty na KCL.

%package tk
Summary:	Tcl/Tk bindings for GNU Common Lisp
Summary(pl.UTF-8):	Interfejs Tcl/Tk do GNU Common Lisp
Group:		Development/Languages
Requires:	%{name} = %{version}-%{release}

%description tk
Tcl/Tk bindings for GNU Common Lisp.

%description tk -l pl.UTF-8
Interfejs Tcl/Tk dla GNU Common Lisp.

%prep
%setup -q
%patch -P0 -p1
%patch -P1 -p1

%ifarch %{ix86}
%if %{without sse2}
%{__sed} -i -e 's/if ! add_arg_to_cflags -msse2 .*then/if true; then/' configure.ac
%endif
%endif

%build
%{__aclocal}
%{__autoconf}
%{__autoheader}
%{__automake}
%configure \
	%{?with_xemacs:EMACS=/usr/bin/xemacs} \
	--enable-tclconfig=%{_prefix}/lib \
	--enable-tcltk \
	--enable-tkconfig=%{_prefix}/lib

%{__make} \
	SHELL=bash

%install
rm -rf $RPM_BUILD_ROOT

%{__make} install \
	DESTDIR=$RPM_BUILD_ROOT

cp -p $RPM_BUILD_ROOT%{_bindir}/{gcl,gcl-tk}
%{__sed} -i -e '/setq.*tk-library/d' $RPM_BUILD_ROOT%{_bindir}/gcl

install -d $RPM_BUILD_ROOT%{_examplesdir}/%{name}-%{version}
%{__mv} $RPM_BUILD_ROOT%{_docdir}/gcl/{gcl-tk,xgcl-2} $RPM_BUILD_ROOT%{_examplesdir}/%{name}-%{version}

%clean
rm -rf $RPM_BUILD_ROOT

%post	-p /sbin/postshell
-/usr/sbin/fix-info-dir -c %{_infodir}

%postun	-p /sbin/postshell
-/usr/sbin/fix-info-dir -c %{_infodir}

%post	tk -p /sbin/postshell
-/usr/sbin/fix-info-dir -c %{_infodir}

%postun	tk -p /sbin/postshell
-/usr/sbin/fix-info-dir -c %{_infodir}

%files
%defattr(644,root,root,755)
%doc ChangeLog README
%attr(755,root,root) %{_bindir}/gcl
%dir %{_libdir}/gcl-%{version}
%{_libdir}/gcl-%{version}/clcs
%{_libdir}/gcl-%{version}/cmpnew
%{_libdir}/gcl-%{version}/h
%{_libdir}/gcl-%{version}/lsp
%{_libdir}/gcl-%{version}/pcl
%{_libdir}/gcl-%{version}/xgcl-2
%dir %{_libdir}/gcl-%{version}/unixport
%attr(755,root,root) %{_libdir}/gcl-%{version}/unixport/saved_ansi_gcl
%attr(755,root,root) %{_libdir}/gcl-%{version}/unixport/saved_gcl
%{_libdir}/gcl-%{version}/unixport/*.lsp
%{_libdir}/gcl-%{version}/unixport/gcl.script
%{_libdir}/gcl-%{version}/unixport/libboot.so
# to -devel?
%{_libdir}/gcl-%{version}/unixport/libansi_gcl.a
%{_libdir}/gcl-%{version}/unixport/libgcl.a
%dir %{_examplesdir}/%{name}-%{version}
%{_examplesdir}/%{name}-%{version}/xgcl-2
%{_infodir}/gcl.info*
%{_infodir}/gcl-dwdoc.info*
%{_infodir}/gcl-si.info*
%{_mandir}/man1/gcl.1*

%files tk
%defattr(644,root,root,755)
%attr(755,root,root) %{_bindir}/gcl-tk
%dir %{_libdir}/gcl-%{version}/gcl-tk
%attr(755,root,root) %{_libdir}/gcl-%{version}/gcl-tk/gcltkaux
%attr(755,root,root) %{_libdir}/gcl-%{version}/gcl-tk/gcltksrv
%{_libdir}/gcl-%{version}/gcl-tk/*.o
%{_libdir}/gcl-%{version}/gcl-tk/*.tcl
%{_libdir}/gcl-%{version}/gcl-tk/tk-package.lsp
%{_examplesdir}/%{name}-%{version}/gcl-tk
%{_infodir}/gcl-tk.info*
