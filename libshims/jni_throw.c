/*
 * The stock libpredtm libraries take this from libnativehelper, which is not
 * available to vendor processes. None of those has a Java VM, so it only has
 * to be there for the linker.
 */
#include <jni.h>

int jniThrowException(JNIEnv* env, const char* class_name, const char* message) {
    jclass exception = (*env)->FindClass(env, class_name);
    if (exception == NULL) {
        return -1;
    }
    return (*env)->ThrowNew(env, exception, message);
}
