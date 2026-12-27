#
# SPDX-FileCopyrightText: The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#

DEVICE_PATH := device/kyocera/kyt3x/kyt33

# Platform
TARGET_BOARD_PLATFORM := msm8953

# Partitions - dynamic
BOARD_SUPER_PARTITION_SYSTEM_DEVICE_SIZE := 4831838208

# Inherit from kyt3x common. It reads the variables above.
include device/kyocera/kyt3x/BoardConfigCommon.mk

# Assert
TARGET_OTA_ASSERT_DEVICE := KYT33,kyt33

# Bootloader
TARGET_BOOTLOADER_BOARD_NAME := MSM8953

# Kernel
BOARD_KERNEL_CMDLINE += androidboot.usbcontroller=7000000.dwc3
TARGET_KERNEL_CONFIG := KYT33_defconfig

# Partitions
BOARD_ROOT_EXTRA_FOLDERS += persist

# Partitions - reserved size
# super is 512 MB smaller than on KYT32
$(foreach p, $(call to-upper, $(SSI_PARTITIONS)), \
    $(eval BOARD_$(p)IMAGE_PARTITION_RESERVED_SIZE := 83886080)) # 80 MB

BOARD_PRODUCTIMAGE_PARTITION_RESERVED_SIZE := 419430400

# Properties
TARGET_PRODUCT_PROP += $(DEVICE_PATH)/product.prop

# Security patch level
VENDOR_SECURITY_PATCH := 2019-04-01

# Inherit from the proprietary version
include vendor/kyocera/kyt33/BoardConfigVendor.mk
