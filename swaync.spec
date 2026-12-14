Name:		swaync
Version:	0.12.7
Release:	1
Source0:	https://github.com/ErikReider/SwayNotificationCenter/archive/v%{version}/SwayNotificationCenter-%{version}.tar.gz
Summary:	A simple GTK based notification daemon for any Wayland compositor
URL:		https://github.com/ErikReider/SwayNotificationCenter
License:	GPL-3.0
Group:		Window Manager/Utility

BuildSystem:	meson

BuildRequires:	vala
BuildRequires:	pkgconfig(wayland-scanner)
BuildRequires:	sassc
BuildRequires:	pkgconfig(blueprint-compiler)
BuildRequires:	pkgconfig(gio-2.0)
BuildRequires:	pkgconfig(gtk4-layer-shell-0)
BuildRequires:	pkgconfig(libadwaita-1)
BuildRequires:	pkgconfig(granite-7)
BuildRequires:	pkgconfig(libpulse)
BuildRequires:	pkgconfig(scdoc)

%description
A simple notification daemon with a GTK gui for notifications and the control center.

%prep
%autosetup -p1 -n SwayNotificationCenter-%{version}

%files
%{_sysconfdir}/xdg/swaync
%{_bindir}/swaync*
%{_userunitdir}/swaync.service
%{_datadir}/bash-completion/completions/swaync
%{_datadir}/bash-completion/completions/swaync-client
%{_datadir}/dbus-1/services/org.erikreider.swaync.service
%{_datadir}/dbus-1/services/org.erikreider.swaync.cc.service
%{_datadir}/fish/vendor_completions.d/swaync-client.fish
%{_datadir}/fish/vendor_completions.d/swaync.fish
%{_datadir}/glib-2.0/schemas/org.erikreider.swaync.gschema.xml
%{_mandir}/man1/swaync-client.1.zst
%{_mandir}/man1/swaync.1.zst
%{_mandir}/man5/swaync.5.zst
%{_datadir}/zsh/site-functions/_swaync
%{_datadir}/zsh/site-functions/_swaync-client
