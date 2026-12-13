"""Create a legacy-BIOS bootable fixed VHD (VPC footer, 16 MiB)."""
import argparse
import os
import uuid
import struct
import time

SIZE = 16 * 1024 * 1024

def footer():
    b = bytearray(512)
    b[0:8] = b'conectix'
    struct.pack_into('>I', b, 8, 2)
    struct.pack_into('>I', b, 12, 0x00010000)
    struct.pack_into('>Q', b, 16, 0xFFFFFFFFFFFFFFFF)
    struct.pack_into('>I', b, 24, max(0, int(time.time()) - 946684800))
    b[28:32] = b'BJ64'
    struct.pack_into('>I', b, 32, 0x00010000)
    b[36:40] = b'Wi2k'
    struct.pack_into('>Q', b, 40, SIZE)
    struct.pack_into('>Q', b, 48, SIZE)
    struct.pack_into('>H', b, 56, 32) # cylinders
    b[58] = 16 # heads
    b[59] = 63 # sectors/track (geometry informational)
    struct.pack_into('>I', b, 60, 2) # fixed disk
    # Stable UUID: VirtualBox registers the VHD by this identifier. Rebuilding
    # the image must not silently change the identity of an attached disk.
    b[68:84] = uuid.UUID('6c150068-59ad-0954-e685-abf44038ec37').bytes_le
    b[84] = 0
    struct.pack_into('>I', b, 64, (~sum(b)) & 0xFFFFFFFF)
    return b

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--boot', required=True)
    p.add_argument('--kernel', required=True)
    p.add_argument('--output', required=True)
    a = p.parse_args()
    boot = open(a.boot,'rb').read()
    kernel = open(a.kernel,'rb').read()
    if len(boot) != 512 or boot[510:] != b'\x55\xaa':
        raise SystemExit('boot sector must be 512 bytes ending 55 AA')
    if len(kernel) > 160*512:
        raise SystemExit('stage2 exceeds BIOS load limit of 160 sectors')
    # FS-01: reserve the first MiB for boot payload, put EXT2 on HDA1.
    # The first-stage boot code must fit before the MBR table at byte 446.
    if any(boot[446:510]):
        raise SystemExit('boot sector overlaps the MBR partition table')
    boot = bytearray(boot)
    boot[446+4] = 0x83  # Linux/EXT2 primary partition
    struct.pack_into('<II', boot, 446+8, 2048, SIZE//512-2048)
    os.makedirs(os.path.dirname(a.output), exist_ok=True)
    with open(a.output,'wb') as f:
        f.truncate(SIZE)
        f.seek(0)
        f.write(boot)
        f.write(kernel)
        f.seek(SIZE)
        f.write(footer())
    print(f'Created {a.output} ({SIZE+512} bytes, fixed VHD)')

if __name__ == '__main__':
    main()
