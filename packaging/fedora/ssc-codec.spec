# SPDX-License-Identifier: GPL-3.0-or-later
%global gitname     SamsungScalableCodec-linux

Name:           ssc-codec
Version:        0.1.0
Release:        1%{?dist}
Summary:        Samsung Seamless Codec (SSC) for Galaxy Buds in PipeWire

# original code GPL-3.0-or-later; vendored CELT (Opus) BSD-3-Clause; PipeWire headers MIT
License:        GPL-3.0-or-later AND BSD-3-Clause AND MIT
URL:            https://github.com/lori28167/%{gitname}
Source0:        %{url}/archive/refs/tags/v%{version}/%{gitname}-%{version}.tar.gz

BuildRequires:  gcc
BuildRequires:  meson
BuildRequires:  pkgconfig(libspa-0.2)
BuildRequires:  bluez-libs-devel

# The plugin uses PipeWire's private codec interface, which is the same in all of 1.6.x
Requires:       pipewire >= 1.6
Requires:       pipewire < 1.7
Recommends:     wireplumber
# the plugin takes PipeWire's "aptx" slot (same file name)
Conflicts:      pipewire-codec-aptx
Provides:       bundled(opus-celt) = 1.5.2

%description
Streams Bluetooth A2DP audio to Samsung Galaxy Buds with the Samsung Scalable
Codec (SSC, also known as Samsung Seamless Codec), including an experimental
96 kHz UHQ profile.

The plugin takes the aptX slot of PipeWire, so it cannot be installed together
with pipewire-codec-aptx.

This is experimental, independent software, not affiliated with Samsung.

%prep
%autosetup -n %{gitname}-%{version}

%build
%meson
%meson_build

%check
%meson_test

%install
%meson_install

%post
echo "ssc-codec: restart WirePlumber (systemctl --user restart wireplumber), then reconnect the earbuds"

%files
%license LICENSE third_party/celt/COPYING.opus third_party/pipewire-bluez5/COPYING.pipewire
%doc README.md
%{_libdir}/spa-0.2/bluez5/libspa-codec-bluez5-aptx.so
%{_datadir}/wireplumber/wireplumber.conf.d/60-ssc-codec.conf

%changelog
* Tue Dec 22 2026 lori28167 <info@lori28167.it> - 0.1.0-1
- Update to the 0.1.0 release
- Install the WirePlumber rules with the limits per earbuds model
- Accept every PipeWire 1.6.x

* Sat Oct 31 2026 lori28167 <lori28167@users.noreply.github.com> - 0.1.0-0.1.gitac65b5b
- First package: SSC and SSC UHQ A2DP codec plugin
