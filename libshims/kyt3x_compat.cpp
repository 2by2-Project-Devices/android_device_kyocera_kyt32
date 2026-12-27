/*
 * Symbols that Android 8.1 vendor blobs import but Android 11 no longer
 * exports (they became inline/static or changed signature).
 */
#include <new>
#include <string>

#include <android-base/logging.h>
#include <android/frameworks/sensorservice/1.0/types.h>
#include <android/hardware/gnss/1.0/IGnssNiCallback.h>

#define EXPORT __attribute__((visibility("default")))

using android::base::LogId;
using android::base::LogMessage;
using android::base::LogSeverity;
using android::hardware::gnss::V1_0::IGnssNiCallback;
namespace sensorservice = android::frameworks::sensorservice::V1_0;
namespace gnss = android::hardware::gnss::V1_0;

// O: LogMessage(const char* file, unsigned line, LogId, LogSeverity, int error)
// R added a tag argument. ARM32 constructors return `this`.
EXPORT void* LogMessage_O_ctor(void* self, const char* file, unsigned int line, LogId id,
                               LogSeverity severity, int error)
        __asm__("_ZN7android4base10LogMessageC1EPKcjNS0_5LogIdENS0_11LogSeverityEi");
void* LogMessage_O_ctor(void* self, const char* file, unsigned int line, LogId id,
                        LogSeverity severity, int error) {
    new (self) LogMessage(file, line, id, severity, nullptr, error);
    return self;
}

EXPORT std::string gnss_toString_NiEncodingType(IGnssNiCallback::GnssNiEncodingType o)
        __asm__("_ZN7android8hardware4gnss4V1_08toStringENS2_15IGnssNiCallback18GnssNiEncodingTypeE");
std::string gnss_toString_NiEncodingType(IGnssNiCallback::GnssNiEncodingType o) {
    return gnss::toString(o);
}

EXPORT std::string gnss_toString_UserResponseType(IGnssNiCallback::GnssUserResponseType o)
        __asm__("_ZN7android8hardware4gnss4V1_08toStringENS2_15IGnssNiCallback20GnssUserResponseTypeE");
std::string gnss_toString_UserResponseType(IGnssNiCallback::GnssUserResponseType o) {
    return gnss::toString(o);
}

EXPORT std::string gnss_toString_NiNotifyFlags(uint32_t o)
        __asm__("_ZN7android8hardware4gnss4V1_08toStringINS2_15IGnssNiCallback17GnssNiNotifyFlagsEEENSt3__112basic_stringIcNS6_11char_traitsIcEENS6_9allocatorIcEEEEj");
std::string gnss_toString_NiNotifyFlags(uint32_t o) {
    return gnss::toString<IGnssNiCallback::GnssNiNotifyFlags>(o);
}

EXPORT std::string sensorservice_toString_Result(sensorservice::Result o)
        __asm__("_ZN7android10frameworks13sensorservice4V1_08toStringENS2_6ResultE");
std::string sensorservice_toString_Result(sensorservice::Result o) {
    return sensorservice::toString(o);
}
