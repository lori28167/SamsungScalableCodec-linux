![SSC for Linux: Galaxy Buds3 Pro between the codec's 22 frequency bands, left channel in blue and right channel in orange](img/banner.svg)

# SSC for Linux: Samsung Galaxy Buds codec for PipeWire
## Samsung Seamless Codec (ENCODER) 
**Stream to Galaxy Buds over Samsung Scalable Codec from Linux.**

Without this plugin, Galaxy Buds on Linux play over AAC or SBC. It adds the Samsung Scalable Codec (SSC, also known as Samsung Seamless Codec) as a Bluetooth codec in PipeWire and WirePlumber, on distributions such as Fedora, Ubuntu and Arch Linux.

A standalone C encoder plus a PipeWire A2DP plugin. Built on the CELT core from Opus, with no Samsung code included.

[Start here](#quick-start) · [Compatibility](#compatibility) · [Build and test](#build-and-test) · [How it works](#how-it-works) · [FAQ](#faq)

## Quick start

> [!IMPORTANT]
> The plugin uses PipeWire’s **aptX slot**. It cannot coexist with a real aptX plugin, and it must be rebuilt after every PipeWire update.

### Arch Linux

Install [ssc-codec-git](https://aur.archlinux.org/packages/ssc-codec-git) from the AUR with an AUR helper such as `yay`:

```bash
yay -S ssc-codec-git
systemctl --user restart wireplumber
```

The package replaces the aptX plugin of `pipewire-audio`. Rebuild it after every PipeWire update.

### Ubuntu

Packages for Ubuntu 26.04 and 26.10 (amd64) are attached to the [latest release](https://github.com/lori28167/SamsungScalableCodec-linux/releases/latest). Download the one for your version, then run this in the folder that contains it, with the name of your file:

```bash
sudo apt install ./ssc-codec_0.1.0_ubuntu26.04_amd64.deb
systemctl --user restart wireplumber
```

Each package only fits the PipeWire version of its Ubuntu release. aptX stops working while it is installed and comes back with `sudo apt remove ssc-codec`. Ubuntu 24.04 is not supported because its PipeWire (1.0) is too old. To build the package yourself, see [build-deb.sh](packaging/build-deb.sh).

### Debian

The package needs PipeWire 1.6. On Debian 13 (amd64), [enable trixie-backports](https://backports.debian.org/Instructions/) and install PipeWire from there first:

```bash
sudo apt install -t trixie-backports pipewire-audio
```

Then restart your session, download the Debian package from the [latest release](https://github.com/lori28167/SamsungScalableCodec-linux/releases/latest) and run this in the folder that contains it:

```bash
sudo apt install ./ssc-codec_0.1.0_debian13-backports_amd64.deb
systemctl --user restart wireplumber
```

On Debian testing and unstable, PipeWire changes often: build the package yourself with [build-deb.sh](packaging/build-deb.sh). As on Ubuntu, aptX stops working while the package is installed and comes back when you remove it.

### Fedora

Packages for Fedora 44 and 45 (x86_64) are attached to the [latest release](https://github.com/lori28167/SamsungScalableCodec-linux/releases/latest). Download the one for your version (`fc44` or `fc45`), then run this in the folder that contains it, with the name of your file:

```bash
sudo dnf install ./ssc-codec-0.1.0-1.fc45.x86_64.rpm
systemctl --user restart wireplumber
```

The package works with PipeWire 1.6.x and conflicts with `pipewire-codec-aptx`. If you installed the plugin with `install.sh` before, run `./install.sh --uninstall` first. To remove the package, run `sudo dnf remove ssc-codec`.

### Other distributions

The build needs Meson, a C compiler, and the development packages of PipeWire (`libspa-0.2`) and BlueZ, called `pipewire-devel` and `bluez-libs-devel` on Fedora. From the repository root:

```bash
./install.sh --dry-run   # build and test without installing
./install.sh             # install with sudo and restart WirePlumber
```

### After installing

Reconnect your earbuds and select **ssc** in sound settings. From the repository root, `./install.sh --status` shows which codec is active. Start with low volume if testing **ssc_uhq**. To remove a plugin installed with the script, run `./install.sh --uninstall`.

## Compatibility

### Supported earbuds

| Earbuds | `ssc` (44.1/48 kHz) | `ssc_uhq` (96 kHz / 24-bit) | Bitrates and notes |
| --- | --- | --- | --- |
| Galaxy Buds3 Pro | ✅ Works | ⚠️ Experimental: offered by the earbuds, sound quality not confirmed | Up to 229 kbit/s. Tested at 48 kHz on Fedora 44, PipeWire 1.6.10. |
| Galaxy Buds2 Pro | ✅ Works | ❌ Not offered by the earbuds | 88, 96, 128 and 229 kbit/s sound right. 192 kbit/s [sounds wrong](https://github.com/lori28167/SamsungScalableCodec-linux/issues/3), so bitrate adaptation skips it. |
| Galaxy Buds (1st gen, SM-R170) | ✅ Works, up to 128 kbit/s | ❌ Not offered by the earbuds | 192 and 229 kbit/s [sound wrong](https://github.com/lori28167/SamsungScalableCodec-linux/issues/7), so a device rule caps this model at 128 kbit/s. Tested at 48 kHz; the automatic cap itself is not yet confirmed on hardware. |
| Other Galaxy Buds | ❔ Untested | ❔ Untested | Reports and PRs are welcome in [issues](https://github.com/lori28167/SamsungScalableCodec-linux/issues) and [PRs](https://github.com/lori28167/SamsungScalableCodec-linux/pulls). |

### Tested Wi-Fi/Bluetooth cards

| Card | Bluetooth ID | Tested with | Result |
| --- | --- | --- | --- |
| Intel Wi-Fi 7 BE213 | `8086:e476` (PCIe) | Galaxy Buds (1st gen), Fedora 45 Kinoite, PipeWire 1.6.12 | ✅ Works at 128 kbit/s, the limit of these earbuds ([issue #7](https://github.com/lori28167/SamsungScalableCodec-linux/issues/7)) |
| Intel Wi-Fi 6E AX210 | `8087:0032` (USB) | Galaxy Buds2 Pro, CachyOS, PipeWire 1.6.10 | ✅ Works up to 229 kbit/s. Short stutters at a fixed 229 kbit/s led to the bitrate adaptation ([issue #1](https://github.com/lori28167/SamsungScalableCodec-linux/issues/1)) |
| Intel Wi-Fi 6 AX200 | `8087:0029` (USB) | Galaxy Buds2 Pro, Ubuntu 26.04, PipeWire 1.6.2 | ✅ Works up to 229 kbit/s ([issue #3](https://github.com/lori28167/SamsungScalableCodec-linux/issues/3)) |
| Realtek RTL8852BT | `13d3:3619` (USB) | Galaxy Buds3 Pro, Fedora 44, PipeWire 1.6.10 | ⚠️ Works, with occasional disconnections of unknown cause, also seen with AAC and SBC |
| Realtek RTL8852BE | Not reported | Galaxy Buds3 Pro | ⚠️ Works after [disabling the automatic headset profile](#troubleshoot-audio-drops-on-realtek-rtl8852be) ([issue #4](https://github.com/lori28167/SamsungScalableCodec-linux/issues/4)) |

Other cards are untested.

The plugin only sends audio to the earbuds. It does not include a decoder and does not handle the microphone.

16-bit / 192 kHz is not supported. Other firmware versions and distributions may behave differently. If the earbuds refuse the codec, PipeWire falls back to AAC or SBC.

## Build and test

```bash
meson setup build
meson compile -C build
meson test -C build
```

The encoder builds without the PipeWire and BlueZ development headers. The plugin uses PipeWire’s private codec interface, so build it against the version you plan to use.

## Troubleshoot audio drops on Realtek RTL8852BE

If Galaxy Buds3 Pro drop out during playback and the Bluetooth card goes to
`bluez5.profile = "off"`, try disabling automatic headset-profile switching
in WirePlumber 0.5. This helped in [issue #4](https://github.com/lori28167/SamsungScalableCodec-linux/issues/4),
where a capture request during playback appeared to interrupt the A2DP transport.

Try the setting for the current WirePlumber session, then reconnect the earbuds
and play audio while opening an app that requests microphone access:

```sh
wpctl settings bluetooth.autoswitch-to-headset-profile false
```

If that helps, create
`~/.config/wireplumber/wireplumber.conf.d/50-bluez-no-autoswitch.conf` with:

```ini
wireplumber.settings = {
    bluetooth.autoswitch-to-headset-profile = false
}
```

Restart WirePlumber with `systemctl --user restart wireplumber`, then reconnect
the earbuds. A value previously saved with `wpctl settings --save` takes
precedence over the config file. If it overrides the fragment, remove that
saved value with `wpctl settings --delete bluetooth.autoswitch-to-headset-profile`
and restart WirePlumber again.

This setting applies to the whole user session. To use a Bluetooth microphone,
select the headset profile manually. To restore automatic behavior, remove the
fragment and restart WirePlumber.

## How it works

The Samsung Scalable Codec bitstream (A2DP vendor codec `0x0075:0x0103`) is based on CELT with a small set of differences. Comparing symbols from the emulated Samsung encoder with an Opus decoder guided this independent implementation. The band layout, allocation table and pulse-cache index were extracted as data from Samsung’s encoder. Its shared library is not distributed here and is only needed by the comparison and table-regeneration tools.

The plugin adapts bitrate when the Bluetooth send queue fills. See [the encoder](src/ssc.c), [the PipeWire plugin](src/pipewire/), [the tests](tests/) and [the research tools](tools/). WirePlumber logs bitrate changes. Set `SSC_PRESET` in WirePlumber’s environment to cap the bitrate at `88k`, `96k`, `128k`, `192k`, `229k`, `uhq152k`, `uhq291k` or `uhq584k`.

To cap one model only, set `bluez5.a2dp.ssc.max-preset` to one of the same names in a WirePlumber device rule; `SSC_PRESET` takes precedence over it. `install.sh` installs the rules for models with known problems, [60-ssc-codec.conf](src/pipewire/60-ssc-codec.conf), in `/usr/share/wireplumber/wireplumber.conf.d/`. If you install the plugin by hand, or `/usr` is read-only, copy that file to `~/.config/wireplumber/wireplumber.conf.d/` and restart WirePlumber.

The standard encoder accepts 16-bit, 32-bit and floating-point input. Its presets are 88, 96, 128, 192 and 229 kbit/s; UHQ offers 152, 291 and 584 kbit/s. The encoder does not yet implement Samsung’s high-band allocation boost or per-frame bandwidth detection. The [Arch package](packaging/arch/) uses a pacman hook to put the plugin back after `pipewire-audio` updates.

## FAQ

### How do I use the Samsung Seamless Codec with Galaxy Buds on Linux?

On Arch Linux, install `ssc-codec-git` from the AUR. On Fedora 44 and 45, Ubuntu 26.04 and 26.10, or Debian 13 with backports, install the package from the latest release. On other distributions, build and install the plugin with `./install.sh`. Then reconnect the earbuds and select **ssc** in your sound settings. See [Quick start](#quick-start).

### Which Galaxy Buds work?

Galaxy Buds3 Pro, Galaxy Buds2 Pro and the first Galaxy Buds (SM-R170) have been tested. Other models, such as Galaxy Buds FE, Buds Live, Buds2, Buds Pro and Buds3, are untested. See [Supported earbuds](#supported-earbuds).

### Is SSC lossless?

No. It is a lossy codec, and the standard presets here go up to 229 kbit/s.

### Does it support 24-bit / 96 kHz UHQ audio on Linux?

Experimentally. The `ssc_uhq` profile appears only on earbuds that offer it, and its sound quality has not been confirmed.

### Do I need a Samsung phone or Samsung's software?

No. The encoder is an independent implementation that runs entirely on your computer.

## License and disclaimer

Original code: [GPL-3.0-or-later](LICENSE). Vendored CELT and PipeWire interface code retain their BSD-3-Clause and MIT licenses, respectively.

Independent interoperability project, not affiliated with or endorsed by Samsung. Samsung, Galaxy Buds and Seamless Codec are trademarks of their respective owners. Experimental software, provided as is and without warranty.
