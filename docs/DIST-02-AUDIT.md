# Initial inventory

Guppy 0.0.48 build 83: create advertises raw and VDI; MBR, partition, EXT2, pkg install, raw write and fsck commands exist. Native VHD creation is not advertised. Existing exemplar uses Python mkvhd.py for fixed 16 MiB VHD, MBR partition at LBA 2048, boot.bin 512 bytes and kernel.bin 61984 bytes at LBA 1 (160-sector maximum). Need approved boot artifacts and a VHD construction decision.

Existing exemplar directly copies hello, ls, sync, touch, stat, date, shutdown, true, false, clear, dmesg, argtest, pipetest, privtest, pid, cat, echo, more, hostname, rwtest and root profile. It installs sh, base-files, ansi-colors and dpkg from DEBs. Audit package contents, refresh outdated packages and separate test utilities from production. Kernel and coreutils package versions 0.0.1 are present but not validated. No base-passwd observed. Development packages libc-dev and libncurses-dev are not initial runtime requirements.

Gitea remote configured; GitHub exact owner URL pending. No image built.
