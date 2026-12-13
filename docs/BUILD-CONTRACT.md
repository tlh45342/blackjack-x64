# Build contract

make assembles prebuilt components; make check validates prerequisites without changing images. FORMAT selects delivery format independently of REPO. Default VHD, EXT2, MBR, BIOS. Guppy performs storage and package operations. No compiler, assembler or exemplar dependency. Unsupported formats must fail explicitly. VMDK, VDI, ISO and QCOW2 are future targets; VHDX deferred. Candidate packages must be validated and locked before release.
