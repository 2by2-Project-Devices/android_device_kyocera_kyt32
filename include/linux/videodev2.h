/*
 * SPDX-FileCopyrightText: The LineageOS Project
 * SPDX-License-Identifier: Apache-2.0
 */

/* What the media HAL needs to build with the V4L2 headers of msm-4.19 */

#pragma once

#include_next <linux/videodev2.h>

/* msm-4.19 only changed the name */
#define V4L2_QCOM_BUF_DATA_CORRUPT V4L2_BUF_FLAG_DATA_CORRUPT

/* The HAL has a switch without the H.264 levels that are new in msm-4.19 */
#pragma clang diagnostic warning "-Wswitch"
