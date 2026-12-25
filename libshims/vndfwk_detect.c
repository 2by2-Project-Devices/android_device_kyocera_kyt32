/*
 * The audio HAL asks libqti_vndfwk_detect.so whether the framework has the
 * CAF additions. USE_CUSTOM_AUDIO_POLICY builds the CAF audio policy manager,
 * which opens mono VoIP outputs, so the answer is yes. Without it the HAL
 * forces them to stereo, and then writes mono samples to the stereo PCM.
 *
 * hardware/qcom-caf/common has the real library, but only builds it for
 * system_ext when there is no VNDK.
 */
#define VND_ENHANCED_SYS_STATUS_BIT 0x02

int isRunningWithVendorEnhancedFramework(void) {
    return 1;
}

int getVendorEnhancedInfo(void) {
    return VND_ENHANCED_SYS_STATUS_BIT;
}
