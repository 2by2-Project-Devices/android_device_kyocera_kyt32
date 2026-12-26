# Copyright (C) 2021 The LineageOS Project
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#      http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import common
import struct

# KYT32 has no fastboot mode and the bootloader power-on write-protects the
# boot/recovery partitions on a normal boot, so the recovery partition can
# only be updated from within recovery. Ship recovery.img in the OTA package
# and flash it during install.

RECOVERY_PARTITION = "/dev/block/bootdevice/by-name/recovery"

# The updater can only change an existing super partition. Without fastboot
# nothing else creates it, so the OTA package has to do that when it is
# installed over a system without dynamic partitions. Super lives on the
# system partition.
CREATE_SUPER = """#!/system/bin/sh
# create_super.sh <size of system>

partition() {
    for i in /sys/class/block/mmcblk0p*; do
        grep -qx "PARTNAME=$1" $i/uevent && echo /dev/block/${i##*/}
    done
}

fail() {
    echo "create_super: $1"
    exit 1
}

SYSTEM=$(partition system)
LOGDUMP=$(partition logdump)
[ -b "$SYSTEM" ] && [ -b "$LOGDUMP" ] || fail "partitions not found"
[ "$(blockdev --getsize64 $SYSTEM)" = "$1" ] || fail "unexpected size of system"

# device-mapper can not claim a partition that is mounted.
while grep -q "^$SYSTEM " /proc/mounts; do
    umount $SYSTEM || fail "$SYSTEM is busy"
done
for i in $(grep -E "^/dev/block/([^ ]*/)?by-name/system " /proc/mounts | cut -d " " -f 2); do
    umount $i || fail "$i is busy"
done

# The kernel command line of recovery images from before super does not name
# the super partition.
mkdir -p /dev/block/by-name
ln -sf $SYSTEM /dev/block/by-name/system
grep -q androidboot.super_partition= /proc/cmdline || ln -sf $SYSTEM /dev/block/by-name/super

# Android formats /metadata only when the partition is blank. Clear logdump
# unless it has an ext4 magic number.
if [ "$(dd if=$LOGDUMP bs=2 skip=540 count=1 2>/dev/null | xxd -p)" != 53ef ]; then
    dd if=/dev/zero of=$LOGDUMP bs=4096 count=256 conv=fsync 2>/dev/null || fail "cannot write $LOGDUMP"
fi

[ "$(dd if=$SYSTEM bs=4096 skip=1 count=1 2>/dev/null | head -c 4)" = "gDla" ] && exit 0

echo "create_super: creating super on $SYSTEM"
blockdev --setrw $SYSTEM
dd if=/tmp/super_head.img of=$SYSTEM bs=4096 conv=fsync 2>/dev/null || fail "cannot write $SYSTEM"
echo 3 > /proc/sys/vm/drop_caches
head -c $(stat -c %s /tmp/super_head.img) $SYSTEM | cmp -s - /tmp/super_head.img || fail "read back differs"
exit 0
"""

def MakeSuperHead(super_empty):
  """Turns super_empty.img into the first bytes of the super partition.

  super_empty.img holds the geometry and one copy of the metadata. On disk
  there are 4 KiB of zeroes, the geometry twice, then the metadata of all slots
  twice. See system/core/fs_mgr/liblp/include/liblp/metadata_format.h.
  """
  geometry = super_empty[:4096]
  metadata = super_empty[4096:]
  magic, _, _, max_size, slots, _ = struct.unpack("<II32sIII", geometry[:52])
  assert magic == 0x616c4467
  assert len(metadata) <= max_size
  return (b"\0" * 4096 + geometry * 2 +
          metadata.ljust(max_size, b"\0") * slots * 2)

def FullOTA_InstallBegin(info):
  head = MakeSuperHead(info.input_zip.read("IMAGES/super_empty.img"))
  common.ZipWriteStr(info.output_zip, "super_head.img", head)
  common.ZipWriteStr(info.output_zip, "create_super.sh", CREATE_SUPER)
  info.script.Print("Preparing the dynamic partitions...")
  info.script.AppendExtra("""package_extract_file("super_head.img", "/tmp/super_head.img");
package_extract_file("create_super.sh", "/tmp/create_super.sh");
set_metadata("/tmp/create_super.sh", "uid", 0, "gid", 0, "mode", 0755);
run_program("/tmp/create_super.sh", "%s") == "0" ||
    abort("E3001: Cannot prepare the dynamic partitions.");""" %
                          info.info_dict["super_system_device_size"])

def FullOTA_InstallEnd(info):
  try:
    data = info.input_zip.read("IMAGES/recovery.img")
  except KeyError:
    print("WARNING: IMAGES/recovery.img not found; not flashing recovery")
    return
  common.ZipWriteStr(info.output_zip, "recovery.img", data)
  info.script.Print("Flashing recovery...")
  info.script.AppendExtra('package_extract_file("recovery.img", "%s");' %
                          RECOVERY_PARTITION)
