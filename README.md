# SSC for Linux
## Samsung Seamless Codec (ENCODER) 
**Stream to Galaxy Buds over Samsung Scalable Codec from Linux.**

![Silver Samsung Galaxy Buds3 Pro with illuminated blade lights](https://img.kr.news.samsung.com/kr/wp-content/uploads/2024/07/%EC%82%BC%EC%84%B1%EC%A0%84%EC%9E%90-%EB%AA%A8%EB%B0%94%EC%9D%BC-%EA%B0%A4%EB%9F%AD%EC%8B%9C-%EB%B2%84%EC%A6%883%ED%94%84%EB%A1%9C-%EC%96%B8%ED%8C%A92024-2.png)

*Official Galaxy Buds3 Pro product image: © Samsung Electronics, [Samsung Newsroom Korea](https://news.samsung.com/kr/%EC%82%BC%EC%84%B1%EC%A0%84%EC%9E%90-%EA%B0%A4%EB%9F%AD%EC%8B%9C-z-%ED%8F%B4%EB%93%9C6%C2%B7%EA%B0%A4%EB%9F%AD%EC%8B%9C-z-%ED%94%8C%EB%A6%BD6%C2%B7%EA%B0%A4%EB%9F%AD%EC%8B%9C-%EB%B2%84). Displayed unmodified under the [Newsroom’s reuse guidelines](https://news.samsung.com/kr/%EC%82%BC%EC%84%B1%EC%A0%84%EC%9E%90-%EB%89%B4%EC%8A%A4%EB%A3%B8-%EC%BD%98%ED%85%90%EC%B8%A0-%EC%9D%B4%EC%9A%A9%EC%97%90-%EB%8C%80%ED%95%9C-%EC%95%88%EB%82%B4); the repository’s software license does not apply to this image.*

A standalone C encoder plus a PipeWire A2DP plugin. Built on the CELT core from Opus, with no Samsung code included.

[Start here](#quick-start) · [Compatibility](#compatibility) · [Build and test](#build-and-test) · [How it works](#how-it-works)

## Quick start

> [!IMPORTANT]
> The plugin uses PipeWire’s **aptX slot**. It cannot coexist with a real aptX plugin, and it must be rebuilt after every PipeWire update.

On Fedora, the build needs Meson, a C compiler, `pipewire-devel` and `bluez-libs-devel`. From the repository root:

```bash
./install.sh --dry-run   # build and test without installing
./install.sh             # install with sudo and restart WirePlumber
```

Reconnect your earbuds, select **ssc** in sound settings, and run `./install.sh --status` to check which codec is active. Start with low volume if testing **ssc_uhq**. To remove the plugin, run `./install.sh --uninstall`.

## Compatibility

| Mode | Profiles | What has been verified |
| --- | --- | --- |
| Standard SSC | `ssc`, 44.1/48 kHz | Bluetooth streaming on Galaxy Buds3 Pro (Fedora 44, PipeWire 1.6.10, WirePlumber 0.5). Galaxy Buds2 Pro were also tested; the adaptive plugin skips the 192 kbit/s preset because it sounds wrong on this model. |
| UHQ | `ssc_uhq`, 96 kHz / 24-bit | Encoder round-trip tests; hardware playback has not been confirmed. |
| Decoder | Not available | This project sends audio to earbuds; it does not implement the receiving side. |

16-bit / 192 kHz is not supported. Other earbuds, firmware versions and distributions are untested. If the earbuds refuse the codec, PipeWire falls back to AAC or SBC.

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

The standard encoder accepts 16-bit, 32-bit and floating-point input. Its presets are 88, 96, 128, 192 and 229 kbit/s; UHQ offers 152, 291 and 584 kbit/s. The encoder does not yet implement Samsung’s high-band allocation boost or per-frame bandwidth detection. The [Arch package draft](packaging/arch/) is untested; its pacman hook replaces the aptX plugin and the package must be rebuilt after PipeWire updates.

## License and disclaimer

Original code: [GPL-3.0-or-later](LICENSE). Vendored CELT and PipeWire interface code retain their BSD-3-Clause and MIT licenses, respectively.

Independent interoperability project, not affiliated with or endorsed by Samsung. Samsung, Galaxy Buds and Seamless Codec are trademarks of their respective owners. Experimental software, provided as is and without warranty.
