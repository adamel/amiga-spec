# amiga-spec

RPM spec files and build automation for an AmigaOS m68k cross-development
toolchain targeting Enterprise Linux 10 (`x86_64_v2` and `aarch64`), based on
[AmigaPorts/m68k-amigaos-gcc](https://github.com/AmigaPorts/m68k-amigaos-gcc).

## Packages

| Package | Description | Upstream |
| --- | --- | --- |
| `amigaos-m68k-binutils` | Cross-compiling GNU binutils and `gprof` for `m68k-amigaos` | [AmigaPorts/binutils-gdb](https://github.com/AmigaPorts/binutils-gdb) |
| `amigaos-m68k-gdb` | Cross-debugging GNU Debugger (`m68k-amigaos-gdb`) for remote debugging against `volamos` or `bgdbserver` | [AmigaPorts/binutils-gdb](https://github.com/AmigaPorts/binutils-gdb) |
| `amigaos-m68k-gcc` | Cross-compiling GCC (C/C++) for `m68k-amigaos` | [AmigaPorts/gcc](https://github.com/AmigaPorts/gcc) |
| `amigaos-m68k-gcc-libs` | Target GCC runtime libraries (`libatomic`, `libstdc++`, C++ headers) | [AmigaPorts/gcc](https://github.com/AmigaPorts/gcc) |
| `amigaos-m68k-ndk` | AmigaOS 3.2 NDK headers, AmigaPorts patches, Roadshow netinclude, and NDK 1.3 headers | [Aminet NDK3.2](https://aminet.net/package/dev/misc/NDK3.2), [AmigaPorts/amiga-netinclude](https://github.com/AmigaPorts/amiga-netinclude) |
| `amigaos-m68k-newlib` | Newlib C runtime (`-mcrt=newlib`, default CRT) | [AmigaPorts/newlib-cygwin](https://github.com/AmigaPorts/newlib-cygwin) |
| `amigaos-m68k-libnix` | libnix 4 standalone C runtime (`-mcrt=nix20`, `-noixemul`, `-mcrt=nix13`) and `mkstub` | [AmigaPorts/libnix](https://github.com/AmigaPorts/libnix) |
| `amigaos-m68k-libnix4` | `libnix4.library` shared C runtime and link stubs (`-mcrt=library`) | [AmigaPorts/libnix](https://github.com/AmigaPorts/libnix) |
| `amigaos-m68k-libpthread` | POSIX Threads (`libpthread.a`) for `m68k-amigaos` | [AmigaPorts/aros-stuff](https://github.com/AmigaPorts/aros-stuff) |
| `amigaos-m68k-libdebug` | AmigaOS serial debug library (`libdebug.a`) | [AmigaPorts/libdebug](https://github.com/AmigaPorts/libdebug) |
| `amigaos-m68k-clib2` | clib2 ISO C runtime (`-mcrt=clib2`) | [AmigaPorts/clib2](https://github.com/AmigaPorts/clib2) |
| `amigaos-m68k-ixemul` | ixemul C runtime SDK and runtime libraries (`-mcrt=ixemul`) | [AmigaPorts/ixemul](https://github.com/AmigaPorts/ixemul) |
| `vbcc` | Portable ISO C compiler (`vc`, `vbccm68k`, `vprof`) | [AmigaPorts/vbcc](https://github.com/AmigaPorts/vbcc) |
| `amigaos-m68k-vbcc` | vbcc AmigaOS and Kickstart 1.3 target headers, libraries, and `/etc` `vc` configs | [Aminet vbcc_target_m68k-amiga](https://aminet.net/package/dev/c/vbcc_target_m68k-amiga), [vbcc_target_m68k-kick13](https://aminet.net/package/dev/c/vbcc_target_m68k-kick13) |
| `vasm` | Portable MC680x0 assembler (`vasmm68k_mot`) and `vobjdump` | [AmigaPorts/vasm](https://github.com/AmigaPorts/vasm) |
| `vlink` | Portable multi-format linker supporting Amiga hunk and vobj | [AmigaPorts/vlink](https://github.com/AmigaPorts/vlink) |
| `ira` | MC680x0 interactive reassembler for AmigaOS and Atari binaries | [AmigaPorts/ira](https://github.com/AmigaPorts/ira) |
| `volamos` | Rust-native user-mode runtime for running AmigaOS m68k CLI binaries on Linux | [sidick/volamos](https://github.com/sidick/volamos) |
| `amitools` | AmigaOS developer tools (`vamos`, `xdftool`, `hunktool`, `rdbtool`, `romtool`, `typetool`) | [cnvogelg/amitools](https://github.com/cnvogelg/amitools) |
| `python3-machine68k` | Musashi M68K CPU emulator Python bindings (runtime dependency of `amitools` `vamos`) | [cnvogelg/machine68k](https://github.com/cnvogelg/machine68k) |
| `sfdc` | SFD-to-header/stub generator | [AmigaPorts/sfdc](https://github.com/AmigaPorts/sfdc) |
| `lha` | LHa archiver with LHa 2.x support | [AmigaPorts/lha](https://github.com/AmigaPorts/lha) |
| `fd2pragma` | FD-to-pragma/inline header converter | [adtools/fd2pragma](https://github.com/adtools/fd2pragma) |
| `fd2sfd` | FD-to-SFD converter | [adtools/fd2sfd](https://github.com/adtools/fd2sfd) |
| `flexcat` | AmigaOS catalog compiler | [adtools/flexcat](https://github.com/adtools/flexcat) |

## Prebuilt EL10 DNF Repository

Signed EL10 RPMs (`x86_64_v2` / `x86_64` and `aarch64`) are published at:

```bash
sudo curl -fsSL https://marcussundberg.com/rpms/marcussundberg.repo \
  -o /etc/yum.repos.d/marcussundberg.repo
sudo dnf install amigaos-m68k-gcc amigaos-m68k-newlib
```

Optional alternative C runtimes and tools (`amigaos-m68k-gdb`,
`amigaos-m68k-libnix`, `amigaos-m68k-libnix4`, `amigaos-m68k-libpthread`, `amigaos-m68k-libdebug`, `amigaos-m68k-clib2`,
`amigaos-m68k-ixemul`, `amigaos-m68k-vbcc`, `vbcc`, `vasm`, `vlink`, `ira`,
`volamos`, `amitools`, `flexcat`, `sfdc`, `fd2pragma`, `fd2sfd`, `lha`) can be installed
from the same repository.

## Building Locally

```bash
make            # download and verify sources against sources.sha256
make mockbuild  # build all RPMs in mock (default DIST=alma+epel-10-x86_64_v2)
```

## License

Packaging files in this repository are licensed under the MIT License (see
[LICENSE](LICENSE)). Built RPMs remain subject to the respective upstream
software licenses.
