#!/usr/bin/env -S PYTHONPATH=../../../tools/extract-utils python3
#
# SPDX-FileCopyrightText: The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#

from extract_utils.fixups_blob import (
    blob_fixup,
    blob_fixups_user_type,
)
from extract_utils.main import (
    ExtractUtils,
    ExtractUtilsModule,
)

namespace_imports = [
    'device/kyocera/kyt3x',
    'hardware/qcom-caf/msm8953',
    'hardware/qcom-caf/wlan',
    'vendor/qcom/opensource/dataservices',
    'vendor/qcom/opensource/display',
]

# The device modules use these too, for the blobs that differ between devices
blob_fixups: blob_fixups_user_type = {
    (
        'vendor/bin/ATFWD-daemon',
        'vendor/bin/dpmQmiMgr',
        'vendor/bin/hw/android.hardware.bluetooth@1.0-service-qti',
        'vendor/bin/hw/vendor.kyocera.hardware.sensors@1.0-service',
        'vendor/bin/hw/vendor.qti.gnss@1.0-service',
        'vendor/bin/hw/vendor.qti.hardware.tui_comm@1.0-service-qti',
        'vendor/bin/netmgrd',
        'vendor/lib/hw/android.hardware.gnss@1.0-impl-qti.so',
        'vendor/lib/hw/vendor.kyocera.hardware.sensors@1.0-impl.so',
        'vendor/lib/libGPTEE_vendor.so',
        'vendor/lib/libSecureUILib.so',
        'vendor/lib/libbt-hidlclient.so',
        'vendor/lib/libcamerahal_gyro.so',
        'vendor/lib/libmmcamera2_stats_modules.so',
        'vendor/lib/libril-qc-hal-qmi.so',
        'vendor/lib/libril-qc-qmi-1.so',
        'vendor/lib/libril.so',
        'vendor/lib/libsecureui.so',
        'vendor/lib/libsecureui_svcsock.so',
        'vendor/lib64/com.quicinc.cne.api@1.0.so',
        'vendor/lib64/com.quicinc.cne.constants@1.0.so',
        'vendor/lib64/hw/android.hardware.gnss@1.0-impl-qti.so',
        'vendor/lib64/hw/vendor.kyocera.hardware.sensors@1.0-impl.so',
        'vendor/lib64/libGPTEE_vendor.so',
        'vendor/lib64/libSecureUILib.so',
        'vendor/lib64/libbt-hidlclient.so',
        'vendor/lib64/libcneapiclient.so',
        'vendor/lib64/libdpmqmihal.so',
        'vendor/lib64/libqalog.so',
        'vendor/lib64/libril-qc-hal-qmi.so',
        'vendor/lib64/libril.so',
        'vendor/lib64/libsecureui.so',
        'vendor/lib64/libsecureui_svcsock.so',
    ): blob_fixup()
        .patchelf_version('0_9')
        .replace_needed('libhidlbase.so', 'libhidlbase-v32.so'),
    'vendor/bin/hw/android.hardware.drm@1.0-service.widevine': blob_fixup()
        .patchelf_version('0_9')
        .replace_needed('android.hidl.base@1.0.so', 'libhidlbase-v32.so')
        .add_needed('libkyt3x_compat.so'),
    (
        'vendor/bin/hw/vendor.qti.hardware.qteeconnector@1.0-service',
        'vendor/lib/com.qualcomm.qti.ant@1.0.so',
        'vendor/lib/hw/vendor.qti.gnss@1.0-impl.so',
        'vendor/lib/libQTEEConnector_vendor.so',
        'vendor/lib/liblocationservice_glue.so',
        'vendor/lib/vendor.kyocera.hardware.kcjprop@1.0.so',
        'vendor/lib/vendor.kyocera.hardware.sensors@1.0_vendor.so',
        'vendor/lib/vendor.qti.hardware.fm@1.0.so',
        'vendor/lib/vendor.qti.hardware.qteeconnector@1.0_vendor.so',
        'vendor/lib/vendor.qti.hardware.radio.am@1.0_vendor.so',
        'vendor/lib/vendor.qti.hardware.radio.atcmdfwd@1.0_vendor.so',
        'vendor/lib/vendor.qti.hardware.radio.ims@1.0_vendor.so',
        'vendor/lib/vendor.qti.hardware.radio.lpa@1.0_vendor.so',
        'vendor/lib/vendor.qti.hardware.radio.qcrilhook@1.0_vendor.so',
        'vendor/lib/vendor.qti.hardware.radio.qtiradio@1.0_vendor.so',
        'vendor/lib/vendor.qti.hardware.radio.uim@1.0_vendor.so',
        'vendor/lib/vendor.qti.hardware.radio.uim_remote_client@1.0_vendor.so',
        'vendor/lib/vendor.qti.hardware.radio.uim_remote_server@1.0_vendor.so',
        'vendor/lib/vendor.qti.hardware.sensorscalibrate@1.0.so',
        'vendor/lib/vendor.qti.hardware.tui_comm@1.0_vendor.so',
        'vendor/lib64/com.qualcomm.qti.ant@1.0.so',
        'vendor/lib64/com.qualcomm.qti.ant@1.0_vendor.so',
        'vendor/lib64/com.qualcomm.qti.dpm.api@1.0_vendor.so',
        'vendor/lib64/hw/vendor.qti.gnss@1.0-impl.so',
        'vendor/lib64/libQTEEConnector_vendor.so',
        'vendor/lib64/liblocationservice_glue.so',
        'vendor/lib64/vendor.kyocera.hardware.kcjprop@1.0.so',
        'vendor/lib64/vendor.kyocera.hardware.qalog@1.0.so',
        'vendor/lib64/vendor.kyocera.hardware.sensors@1.0_vendor.so',
        'vendor/lib64/vendor.qti.hardware.fm@1.0.so',
        'vendor/lib64/vendor.qti.hardware.fm@1.0_vendor.so',
        'vendor/lib64/vendor.qti.hardware.qteeconnector@1.0_vendor.so',
        'vendor/lib64/vendor.qti.hardware.radio.am@1.0_vendor.so',
        'vendor/lib64/vendor.qti.hardware.radio.atcmdfwd@1.0_vendor.so',
        'vendor/lib64/vendor.qti.hardware.radio.ims@1.0_vendor.so',
        'vendor/lib64/vendor.qti.hardware.radio.lpa@1.0_vendor.so',
        'vendor/lib64/vendor.qti.hardware.radio.qcrilhook@1.0_vendor.so',
        'vendor/lib64/vendor.qti.hardware.radio.qtiradio@1.0_vendor.so',
        'vendor/lib64/vendor.qti.hardware.radio.uim@1.0_vendor.so',
        'vendor/lib64/vendor.qti.hardware.radio.uim_remote_client@1.0_vendor.so',
        'vendor/lib64/vendor.qti.hardware.radio.uim_remote_server@1.0_vendor.so',
        'vendor/lib64/vendor.qti.hardware.sensorscalibrate@1.0.so',
        'vendor/lib64/vendor.qti.hardware.tui_comm@1.0_vendor.so',
    ): blob_fixup()
        .patchelf_version('0_9')
        .remove_needed('android.hidl.base@1.0.so')
        .replace_needed('libhidlbase.so', 'libhidlbase-v32.so'),
    (
        'vendor/bin/slim_daemon',
        'vendor/lib/hw/android.hardware.bluetooth@1.0-impl-qti.so',
        'vendor/lib/hw/android.hardware.sensors@1.0-impl.so',
        'vendor/lib64/hw/android.hardware.bluetooth@1.0-impl-qti.so',
        'vendor/lib64/hw/android.hardware.sensors@1.0-impl.so',
    ): blob_fixup()
        .patchelf_version('0_9')
        .replace_needed('libhidlbase.so', 'libhidlbase-v32.so')
        .add_needed('libkyt3x_compat.so'),
    (
        'vendor/lib/hw/vendor.qti.hardware.qteeconnector@1.0-impl.so',
        'vendor/lib64/hw/vendor.qti.hardware.qteeconnector@1.0-impl.so',
    ): blob_fixup()
        .patchelf_version('0_9')
        .remove_needed('android.hidl.base@1.0.so')
        .replace_needed('libhidlbase.so', 'libhidlbase-v32.so')
        .remove_needed('libicuuc.so'),
    (
        'vendor/lib/libCipo_ae.so',
        'vendor/lib/libCipo_awb.so',
        'vendor/lib/libchromaflash.so',
        'vendor/lib/libmmcamera_hdr_gb_lib.so',
        'vendor/lib/liboptizoom.so',
        'vendor/lib/libseemore.so',
        'vendor/lib/libtrueportrait.so',
        'vendor/lib/libts_detected_face_hal.so',
        'vendor/lib/libts_face_beautify_hal.so',
        'vendor/lib/libubifocus.so',
        'vendor/lib64/liboptizoom.so',
        'vendor/lib64/libseemore.so',
        'vendor/lib64/libts_detected_face_hal.so',
        'vendor/lib64/libts_face_beautify_hal.so',
        'vendor/lib64/libubifocus.so',
    ): blob_fixup()
        .patchelf_version('0_9')
        .replace_needed('libstdc++.so', 'libstdc++_vendor.so'),
    # QCamera2Factory() hardcodes CAMERA_DEVICE_API_VERSION_1_0, use 3_0
    (
        'vendor/lib/hw/camera.msm8937.so',
        'vendor/lib/hw/camera.msm8953.so',
    ): blob_fixup()
        .sig_replace('4F F4 80 71 00 22 A0 60', '4F F4 40 71 00 22 A0 60')
        # registerBuffer() reads private_handle_t::size from its old offset, 0x34
        .sig_replace('49 6B CB F8 14 10', '89 6C CB F8 14 10'),
    'vendor/lib/libfastcvopt.so': blob_fixup()
        .patchelf_version('0_9')
        .add_needed('libexidx_shim.so'),
    # Without block encryption, checkEncryptionCompleted() never returns true
    'vendor/lib/libmmcamera_interface.so': blob_fixup()
        .sig_replace('40 B1 00 24 30 68', '40 B1 01 24 30 68'),
    (
        'vendor/lib/libpredtm.so',
        'vendor/lib64/libpredtm.so',
    ): blob_fixup()
        .patchelf_version('0_9')
        .replace_needed('libnativehelper.so', 'libjnithrow_shim.so'),
    (
        'vendor/lib/libpredtm_hw.so',
        'vendor/lib64/libpredtm_hw.so',
    ): blob_fixup()
        .patchelf_version('0_9')
        .replace_needed('libhidlbase.so', 'libhidlbase-v32.so')
        .replace_needed('libnativehelper.so', 'libjnithrow_shim.so'),
    (
        'vendor/lib/libprotobuf-cpp-full-oreo.so',
        'vendor/lib/libprotobuf-cpp-lite-oreo.so',
        'vendor/lib64/libprotobuf-cpp-full-oreo.so',
        'vendor/lib64/libprotobuf-cpp-lite-oreo.so',
    ): blob_fixup()
        .patchelf_version('0_9')
        .fix_soname(),
    (
        'vendor/lib/libsettings.so',
        'vendor/lib64/libsettings.so',
    ): blob_fixup()
        .patchelf_version('0_9')
        .replace_needed('libprotobuf-cpp-full.so', 'libprotobuf-cpp-full-oreo.so'),
    'vendor/lib/libwvhidl.so': blob_fixup()
        .patchelf_version('0_9')
        .remove_needed('android.hidl.base@1.0.so')
        .replace_needed('libhidlbase.so', 'libhidlbase-v32.so')
        .replace_needed('libprotobuf-cpp-lite.so', 'libprotobuf-cpp-lite-oreo.so'),
    (
        'vendor/lib/mediadrm/libwvdrmengine.so',
        'vendor/lib64/mediadrm/libwvdrmengine.so',
    ): blob_fixup()
        .patchelf_version('0_9')
        .replace_needed('libprotobuf-cpp-lite.so', 'libprotobuf-cpp-lite-oreo.so'),
    (
        'vendor/lib/vendor.qti.gnss@1.0_vendor.so',
        'vendor/lib64/vendor.qti.gnss@1.0_vendor.so',
    ): blob_fixup()
        .patchelf_version('0_9')
        .remove_needed('android.hidl.base@1.0.so')
        .replace_needed('libhidlbase.so', 'libhidlbase-v32.so')
        .add_needed('libkyt3x_compat.so'),
    'vendor/lib64/libril-qc-qmi-1.so': blob_fixup()
        .patchelf_version('0_9')
        .replace_needed('libhidlbase.so', 'libhidlbase-v32.so')
        .add_needed('libcutils_shim.so'),
}  # fmt: skip

module = ExtractUtilsModule(
    'kyt3x',
    'kyocera',
    blob_fixups=blob_fixups,
    namespace_imports=namespace_imports,
)

if __name__ == '__main__':
    utils = ExtractUtils.device(module)
    utils.run()
