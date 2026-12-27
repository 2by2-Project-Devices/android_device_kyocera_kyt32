#
# SPDX-FileCopyrightText: The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#

DEVICE_PATH := device/kyocera/kyt3x/kyt32

# Platform
TARGET_BOARD_PLATFORM := msm8937

# Partitions - dynamic
BOARD_SUPER_PARTITION_SYSTEM_DEVICE_SIZE := 5368709120

# Inherit from kyt3x common. It reads the variables above.
include device/kyocera/kyt3x/BoardConfigCommon.mk

# Assert
TARGET_OTA_ASSERT_DEVICE := KYT32,kyt32

# Bootloader
TARGET_BOOTLOADER_BOARD_NAME := MSM8937

# HIDL
DEVICE_MANIFEST_FILE += $(DEVICE_PATH)/manifest.xml

# Kernel
BOARD_KERNEL_CMDLINE += androidboot.usbcontroller=msm_hsusb
TARGET_KERNEL_CONFIG := KYT32_defconfig

# Partitions
BOARD_ROOT_EXTRA_SYMLINKS := \
    /mnt/vendor/persist:/persist

# Partitions - reserved size
BOARD_PRODUCTIMAGE_PARTITION_RESERVED_SIZE := 838860800

# Properties
TARGET_PRODUCT_PROP += $(DEVICE_PATH)/product.prop

# Security patch level
VENDOR_SECURITY_PATCH := 2018-07-01

# Inherit from the proprietary version
include vendor/kyocera/kyt32/BoardConfigVendor.mk
