/*
 * SPDX-License-Identifier: GPL-3.0-or-later
 *
 * Copyright (C) 2019, Harshit Jain
 */

#define LOG_TAG "android.hardware.light@2.0-service.msm8937"

#include <fcntl.h>
#include <log/log.h>
#include <sys/ioctl.h>
#include <unistd.h>
#include <fstream>
#include "Light.h"

namespace android {
namespace hardware {
namespace light {
namespace V2_0 {
namespace implementation {

#define LEDS                       "/sys/class/leds/"
#define LCD_LED                    LEDS "backlightinfo/"
#define BRIGHTNESS                 "brightness"
#define MAX_BRIGHTNESS             "max_brightness"
#define TRICOLOR                   LEDS "ledinfo/"
#define LEDLIGHT                   "/dev/leds-ledlight"

#define LEDLIGHT_BLINK_NUM         4
#define LEDLIGHT_SET_BLINK         _IOW('L', 0, struct ledlight_ioctl)

struct ledlight_ioctl {
    uint32_t data[LEDLIGHT_BLINK_NUM];
};

/*
 * Write value to path and close file.
 */
static void set(std::string path, std::string value) {
    std::ofstream file(path);
    /* Only write brightness value if stream is open, alive & well */
    if (file.is_open()) {
        file << value;
    } else {
        /* Fire a warning a bail out */
        ALOGE("failed to write %s to %s", value.c_str(), path.c_str());
        return;
    }
}

static void set(std::string path, int value) {
    set(path, std::to_string(value));
}

static uint32_t get(std::string path, uint32_t def) {
    std::ifstream file(path);
    uint32_t value;
    if (file.is_open() && (file >> value)) return value;
    return def;
}

static inline bool isLit(const LightState& state) {
    return state.color & 0x00ffffff;
}

/*
 * Device specific methods
 */
static uint32_t rgbToBrightness(const LightState& state) {
    uint32_t color = state.color & 0x00ffffff;
    return ((77 * ((color >> 16) & 0xff)) + (150 * ((color >> 8) & 0xff)) +
            (29 * (color & 0xff))) >> 8;
}

static void Backlight(const LightState& state) {
    uint32_t brightness = rgbToBrightness(state);
    uint32_t max = get(LCD_LED MAX_BRIGHTNESS, 255);
    if (max != 255 && max > 0) {
        brightness = (brightness * max + 127) / 255;
    }
    set(LCD_LED BRIGHTNESS, brightness);
}

static void setTricolor(const LightState& state) {
    uint32_t color = state.color & 0x00ffffff;
    struct ledlight_ioctl req = {};

    if (isLit(state) && state.flashMode == Flash::TIMED &&
            state.flashOnMs > 0 && state.flashOffMs > 0) {
        req.data[0] = 1; /* blink request */
        req.data[1] = state.flashOnMs;
        req.data[2] = state.flashOffMs;
        req.data[3] = 0; /* off color */
    }

    int fd = open(LEDLIGHT, O_RDWR | O_CLOEXEC);
    if (fd >= 0) {
        if (ioctl(fd, LEDLIGHT_SET_BLINK, &req) < 0) {
            ALOGE("LEDLIGHT_SET_BLINK failed");
        }
        close(fd);
    }

    set(TRICOLOR BRIGHTNESS, color);
}

static std::map<Type, LightState> notifStates;

static void updateNotificationLed() {
    /* Priority: attention > notifications > battery */
    static const Type order[] = {Type::ATTENTION, Type::NOTIFICATIONS, Type::BATTERY};
    for (Type t : order) {
        auto it = notifStates.find(t);
        if (it != notifStates.end() && isLit(it->second)) {
            setTricolor(it->second);
            return;
        }
    }
    LightState off = {};
    setTricolor(off);
}

static void Notification(const LightState& state) {
    notifStates[Type::NOTIFICATIONS] = state;
    updateNotificationLed();
}

static void Attention(const LightState& state) {
    notifStates[Type::ATTENTION] = state;
    updateNotificationLed();
}

static void ChargingNotification(const LightState& state) {
    notifStates[Type::BATTERY] = state;
    updateNotificationLed();
}

static std::map<Type, std::function<void(const LightState&)>> lights = {
    {Type::BACKLIGHT, Backlight},
    {Type::NOTIFICATIONS, Notification},
    {Type::BATTERY, ChargingNotification},
    {Type::ATTENTION, Attention},
};

Light::Light() {}

Return<Status> Light::setLight(Type type, const LightState& state) {
    auto it = lights.find(type);

    if (it == lights.end()) {
        return Status::LIGHT_NOT_SUPPORTED;
    }

    /*
     * Lock global mutex until light state is updated.
     */

    std::lock_guard<std::mutex> lock(globalLock);
    it->second(state);
    return Status::SUCCESS;
}

Return<void> Light::getSupportedTypes(getSupportedTypes_cb _hidl_cb) {
    std::vector<Type> types;

    for (auto const& light : lights) types.push_back(light.first);

    _hidl_cb(types);

    return Void();
}
/* Close all the namespaces */
}
}
}
}
}
