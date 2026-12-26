#!/bin/bash
#
# Copyright (C) 2016 The CyanogenMod Project
# Copyright (C) 2017-2020 The LineageOS Project
#
# SPDX-License-Identifier: Apache-2.0
#

set -e

DEVICE=kyt32
VENDOR=kyocera

# Load extract_utils and do some sanity checks
MY_DIR="${BASH_SOURCE%/*}"
if [[ ! -d "${MY_DIR}" ]]; then MY_DIR="${PWD}"; fi

ANDROID_ROOT="${MY_DIR}/../../.."

HELPER="${ANDROID_ROOT}/tools/extract-utils/extract_utils.sh"
if [ ! -f "${HELPER}" ]; then
    echo "Unable to find helper script at ${HELPER}"
    exit 1
fi
source "${HELPER}"

function blob_fixup() {
    case "${1}" in
        vendor/bin/hw/android.hardware.drm@1.0-service.widevine | vendor/bin/slim_daemon | vendor/lib/hw/android.hardware.bluetooth@1.0-impl-qti.so | vendor/lib64/hw/android.hardware.bluetooth@1.0-impl-qti.so | vendor/lib/hw/android.hardware.sensors@1.0-impl.so | vendor/lib64/hw/android.hardware.sensors@1.0-impl.so | vendor/lib/vendor.qti.gnss@1.0_vendor.so | vendor/lib64/vendor.qti.gnss@1.0_vendor.so)
            "${PATCHELF}" --add-needed "libkyt32_compat.so" "${2}"
            ;;

        vendor/lib64/hw/gatekeeper.msm8937.so)
            "${PATCHELF}" --set-soname gatekeeper.msm8937.so "${2}"
            ;;

        vendor/lib64/hw/keystore.msm8937.so)
            "${PATCHELF}" --set-soname keystore.msm8937.so "${2}"
            ;;

        vendor/lib/libfastcvopt.so)
            "${PATCHELF}" --add-needed "libexidx_shim.so" "${2}"
            ;;

        vendor/lib/libpredtm.so | vendor/lib/libpredtm_hw.so | vendor/lib64/libpredtm.so | vendor/lib64/libpredtm_hw.so)
            "${PATCHELF}" --replace-needed libnativehelper.so libjnithrow_shim.so "${2}"
            ;;

        vendor/lib/libprotobuf-cpp-full-oreo.so | vendor/lib64/libprotobuf-cpp-full-oreo.so)
            "${PATCHELF}" --set-soname libprotobuf-cpp-full-oreo.so "${2}"
            ;;

        vendor/lib/libprotobuf-cpp-lite-oreo.so | vendor/lib64/libprotobuf-cpp-lite-oreo.so)
            "${PATCHELF}" --set-soname libprotobuf-cpp-lite-oreo.so "${2}"
            ;;

        vendor/lib/libsettings.so | vendor/lib64/libsettings.so)
            "${PATCHELF}" --replace-needed libprotobuf-cpp-full.so libprotobuf-cpp-full-oreo.so "${2}"
            ;;

        vendor/lib/libwvhidl.so | vendor/lib/mediadrm/libwvdrmengine.so | vendor/lib64/mediadrm/libwvdrmengine.so)
            "${PATCHELF}" --replace-needed libprotobuf-cpp-lite.so libprotobuf-cpp-lite-oreo.so "${2}"
            ;;

        vendor/lib64/libril-qc-qmi-1.so)
            for LIBCUTILS_SHIM in $(grep -L "libcutils_shim.so" "${2}"); do
                "${PATCHELF}" --add-needed "libcutils_shim.so" "${LIBCUTILS_SHIM}"
            done
            ;;
    esac

    # Android 11 folded android.hidl.base@1.0 into libhidlbase
    if "${PATCHELF}" --print-needed "${2}" 2>/dev/null | grep -qx "android.hidl.base@1.0.so"; then
        "${PATCHELF}" --replace-needed "android.hidl.base@1.0.so" "libhidlbase.so" "${2}"
    fi
}

# Default to sanitizing the vendor folder before extraction
CLEAN_VENDOR=true

KANG=
SECTION=

while [ "${#}" -gt 0 ]; do
    case "${1}" in
        -n | --no-cleanup )
                CLEAN_VENDOR=false
                ;;
        -k | --kang )
                KANG="--kang"
                ;;
        -s | --section )
                SECTION="${2}"; shift
                CLEAN_VENDOR=false
                ;;
        * )
                SRC="${1}"
                ;;
    esac
    shift
done

if [ -z "${SRC}" ]; then
    SRC="adb"
fi

# Initialize the helper
setup_vendor "${DEVICE}" "${VENDOR}" "${ANDROID_ROOT}" false "${CLEAN_VENDOR}"

extract "${MY_DIR}/proprietary-files.txt" "${SRC}" ${KANG} --section "${SECTION}"

"${MY_DIR}/setup-makefiles.sh"
