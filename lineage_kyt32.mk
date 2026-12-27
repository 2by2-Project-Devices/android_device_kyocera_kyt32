#
# Copyright (C) 2026 The LineageOS Project
#
# SPDX-License-Identifier: Apache-2.0
#

# Inherit from those products. Most specific first.
$(call inherit-product, $(SRC_TARGET_DIR)/product/core_64_bit.mk)
$(call inherit-product, $(SRC_TARGET_DIR)/product/full_base_telephony.mk)
$(call inherit-product, $(SRC_TARGET_DIR)/product/non_ab_device.mk)
$(call inherit-product, $(SRC_TARGET_DIR)/product/product_launched_with_n_mr1.mk)

# Inherit from KYT32 device
AB_OTA_UPDATER := false
$(call inherit-product, device/kyocera/kyt3x/kyt32/device.mk)

# Inherit some common Lineage stuff.
$(call inherit-product, vendor/lineage/config/common_full_tablet.mk)

# WitAqua stuff
PROCESSOR_INFO := Qualcomm Snapdragon 430
WITAQUA_MAINTAINER := kailua

# Device identifier. This must come after all inclusions.
PRODUCT_NAME := lineage_kyt32
PRODUCT_DEVICE := kyt32
PRODUCT_BRAND := KYOCERA
PRODUCT_MODEL := KYT32
PRODUCT_MANUFACTURER := KYOCERA

PRODUCT_BUILD_PROP_OVERRIDES += \
    BuildDesc="KYT32_jp_kdi-user 8.1.0 3.031SI.66.a 3.031SI.66.a release-keys" \
    BuildFingerprint=KYOCERA/KYT32_jp_kdi/KYT32:8.1.0/3.031SI.66.a/3.031SI.66.a:user/release-keys \
    DeviceName=KYT32 \
    DeviceProduct=KYT32_jp_kdi

PRODUCT_GMS_CLIENTID_BASE := android-kyocera
