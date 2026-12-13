# Blackjack x64

![Status: Active](https://img.shields.io/badge/Status-Active-brightgreen.svg)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
![Build: Pending](https://img.shields.io/badge/Build-Pending-lightgrey.svg)

Blackjack is an independently developed, Unix-like operating system. This repository assembles the Blackjack distribution for Intel and AMD 64-bit systems from prebuilt packages and boot components.

**Status: Active development — pre-release.** The distribution builder is being established; a complete independent build is not yet available.

## Purpose

Blackjack is an educational operating system development project. Its purpose is to explore, understand and document how operating systems, kernels, toolchains, filesystems and distributions are built. The goal is learning through practical engineering, not creating another Unix-like operating system simply for the sake of having one.

## Design

Blackjack x64 is a distribution assembly project, not a compiler or kernel source tree. Guppy performs disk and filesystem construction and package installation. No C compiler or assembler should be required to assemble a release.

## Build prerequisites

- GNU Make
- Guppy (development environment currently uses 0.0.48, build 83)
- A compatible Blackjack package repository


Public tool download instructions and minimum supported versions will be documented in [BUILD.md](docs/BUILD.md).

## Running Blackjack (optional)

A hypervisor is not required to assemble the distribution. Intended runtime environments include:

- QEMU / KVM
- Oracle VirtualBox
- VMware ESXi and other compatible VMware products
- Bare-metal Intel/AMD x86-64 hardware (future installation and hardware compatibility testing)

QEMU is the current boot-test environment. Other platforms are targets, not yet certified or independently validated by this distribution builder. Select the appropriate image format for your environment.

## Planned build interface

```sh
make check
make
make FORMAT=vhd REPO=./packages
```

The intended default output is `dist/blackjack.vhd`. These commands are currently scaffolding and do not yet produce a complete image.

| Format | Roadmap |
| --- | --- |
| VHD | Initial target |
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
