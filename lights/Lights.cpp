/*
 * SPDX-License-Identifier: GPL-3.0-or-later
 *
 * Copyright (C) 2019, Harshit Jain
 * Copyright (C) 2019 The Android Open Source Project
 * Copyright (C) 2020-2022 The LineageOS Project
 */

#define LOG_TAG "android.hardware.lights-service.kyt32"

#include "Lights.h"
#include <android-base/file.h>
#include <android-base/logging.h>
#include <android-base/parseint.h>
#include <android-base/strings.h>
#include <android-base/unique_fd.h>
#include <fcntl.h>
#include <sys/ioctl.h>

#define LEDS "/sys/class/leds/"
#define LCD_LED LEDS "backlightinfo/"
#define TRICOLOR LEDS "ledinfo/"
#define BRIGHTNESS "brightness"
#define MAX_BRIGHTNESS "max_brightness"
#define LEDLIGHT "/dev/leds-ledlight"

#define LEDLIGHT_BLINK_NUM 4
#define LEDLIGHT_SET_BLINK _IOW('L', 0, struct ledlight_ioctl)

struct ledlight_ioctl {
    uint32_t data[LEDLIGHT_BLINK_NUM];
};

namespace aidl {
namespace android {
namespace hardware {
namespace light {

namespace {

// Write value to path and close file.
void WriteToFile(const std::string& path, uint32_t content) {
    if (!::android::base::WriteStringToFile(std::to_string(content), path)) {
        PLOG(ERROR) << "Failed to write " << content << " to " << path;
    }
}

uint32_t ReadFromFile(const std::string& path, uint32_t def) {
    std::string content;
    uint32_t value;
    if (::android::base::ReadFileToString(path, &content) &&
        ::android::base::ParseUint(::android::base::Trim(content), &value)) {
        return value;
    }
    return def;
}

uint32_t RgbToBrightness(uint32_t color) {
    uint32_t red = (color >> 16) & 0xFF;
    uint32_t green = (color >> 8) & 0xFF;
    uint32_t blue = color & 0xFF;

    return (77 * red + 150 * green + 29 * blue) >> 8;
}

inline bool IsLit(uint32_t color) {
    return color & 0x00ffffff;
}

void ApplyBacklightState(const HwLightState& state) {
    uint32_t brightness = RgbToBrightness(state.color);
    uint32_t max = ReadFromFile(LCD_LED MAX_BRIGHTNESS, 255);
    if (max != 255 && max > 0) {
        brightness = (brightness * max + 127) / 255;
    }
    WriteToFile(LCD_LED BRIGHTNESS, brightness);
}

void ApplyNotificationState(const HwLightState& state) {
    struct ledlight_ioctl req = {};

    if (IsLit(state.color) && state.flashMode == FlashMode::TIMED && state.flashOnMs > 0 &&
        state.flashOffMs > 0) {
        req.data[0] = 1; /* blink request */
        req.data[1] = state.flashOnMs;
        req.data[2] = state.flashOffMs;
        req.data[3] = 0; /* off color */
    }

    ::android::base::unique_fd fd(open(LEDLIGHT, O_RDWR | O_CLOEXEC));
    if (fd.ok() && ioctl(fd.get(), LEDLIGHT_SET_BLINK, &req) < 0) {
        PLOG(ERROR) << "LEDLIGHT_SET_BLINK failed";
    }

    // The LED takes all three colors in one value
    WriteToFile(TRICOLOR BRIGHTNESS, state.color & 0x00ffffff);
}

}  // anonymous namespace

ndk::ScopedAStatus Lights::setLightState(int id, const HwLightState& state) {
    static_assert(kAvailableLights.size() == std::tuple_size_v<decltype(notif_states_)>);

    std::lock_guard<std::mutex> lock(lock_);

    if (id == static_cast<int32_t>(LightType::BACKLIGHT)) {
        ApplyBacklightState(state);
        return ndk::ScopedAStatus::ok();
    }

    // Update saved state first
    bool found = false;
    for (size_t i = 0; i < notif_states_.size(); ++i) {
        if (kAvailableLights[i].id == id) {
            notif_states_[i] = state;
            found = true;
            break;
        }
    }
    if (!found) {
        LOG(ERROR) << "Light not supported";
        return ndk::ScopedAStatus::fromExceptionCode(EX_UNSUPPORTED_OPERATION);
    }

    // Lit up in order or fallback to battery light if others are dim
    for (size_t i = 0; i < notif_states_.size(); ++i) {
        auto&& cur_state = notif_states_[i];
        auto&& cur_light = kAvailableLights[i];
        if (IsLit(cur_state.color) || cur_light.type == LightType::BATTERY) {
            ApplyNotificationState(cur_state);
            break;
        }
    }

    return ndk::ScopedAStatus::ok();
}

ndk::ScopedAStatus Lights::getLights(std::vector<HwLight>* lights) {
    lights->insert(lights->end(), kAvailableLights.begin(), kAvailableLights.end());
    lights->push_back({static_cast<int32_t>(LightType::BACKLIGHT), 0, LightType::BACKLIGHT});
    return ndk::ScopedAStatus::ok();
}

}  // namespace light
}  // namespace hardware
}  // namespace android
}  // namespace aidl
