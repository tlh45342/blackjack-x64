# Blackjack x64

![Status: Active](https://img.shields.io/badge/Status-Active-brightgreen.svg)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Build](https://github.com/tlh45342/blackjack-x64/actions/workflows/build.yml/badge.svg)](https://github.com/tlh45342/blackjack-x64/actions/workflows/build.yml)

Blackjack is an independently developed, Unix-like operating system. This repository assembles the Blackjack distribution for Intel and AMD 64-bit systems from prebuilt packages and boot components.

**Status: Active development — pre-release.** The distribution builder is being established; an initial package-based VHD has been assembled and booted in QEMU; broader testing remains pending.

## Downloads

- [Latest release](https://github.com/tlh45342/blackjack-x64/releases/latest) (pending first release)
- [Development builds](https://github.com/tlh45342/blackjack-x64/actions/workflows/build.yml)

## Purpose

Blackjack is an educational operating system development project. Its purpose is to explore, understand and document how operating systems, kernels, toolchains, filesystems and distributions are built. The goal is learning through practical engineering, not creating another Unix-like operating system simply for the sake of having one.

## Package compatibility and development status

Blackjack remains an experimental, developmental operating system. Although it uses Debian-style package archives and familiar Unix command names, its packages are not complete replicas of standard Debian packages. Package names do not imply equivalent functionality, binary compatibility, or the availability of every application or command-line option found in Debian.

The package sources are intended to be as architecture-independent as practical, with architecture-specific ports where necessary. The wider Blackjack project targets x86-64, ARMv7 (ARM7 project), AArch64, x86 and T32. Availability and functionality vary by architecture and development stage.

Networking is under active development. Its architecture and implementation approach remain subjects of ongoing discussion and experimentation. A complete networking stack should not be assumed to be available.

## Design

Blackjack x64 is a distribution assembly project, not a compiler or kernel source tree. Guppy performs disk and filesystem construction and package installation. No C compiler or assembler should be required to assemble a release.

## Build prerequisites

- GNU Make
- Guppy (development environment currently uses 0.0.48, build 83)
- Python 3
- Prebuilt Blackjack packages (included in this repository)


Public tool download instructions and minimum supported versions will be documented in [BUILD.md](docs/BUILD.md).

## Running Blackjack (optional)

A hypervisor is not required to assemble the distribution. Intended runtime environments include:

- QEMU / KVM
- Oracle VirtualBox
- VMware ESXi and other compatible VMware products
- Bare-metal Intel/AMD x86-64 hardware (future installation and hardware compatibility testing)

QEMU is the current boot-test environment. Other platforms are targets, not yet certified or independently validated by this distribution builder. Select the appropriate image format for your environment.

## Build

```sh
make check
make
make FORMAT=vhd REPO=./packages
```

The default output is `dist/blackjack.vhd`. Defaults are defined in `config.mk`. The initial image has booted in QEMU.

| Format | Roadmap |
| --- | --- |
| VHD | Implemented |
| VMDK | Planned |
| VDI | Planned |
| ISO | Planned bootable installation media |
| QCOW2 | Future |

## OX

OX is a related graphical desktop initiative for Blackjack. An x64 graphical edition is being discussed and developed separately. The initial Blackjack x64 distribution focuses on the console environment; OX is not a prerequisite for building or running it.

## Documentation

- [Build prerequisites](docs/BUILD.md)
- [Build contract](docs/BUILD-CONTRACT.md)
- [Initial component audit](docs/DIST-02-AUDIT.md)

## License

See [LICENSE](LICENSE). Individual distribution components retain their respective licenses.

**Author:** Tom Hamilton
