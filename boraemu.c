/* Original JNI bridge: PE architecture inspection, not an emulator engine. */
#include <jni.h>
#include <stddef.h>
#include <stdint.h>
#define API __attribute__((visibility("default")))
static uint16_t u16(const uint8_t *p) { return (uint16_t)(p[0] | ((uint16_t)p[1]<<8)); }
static uint32_t u32(const uint8_t *p) { return (uint32_t)p[0] | ((uint32_t)p[1]<<8) | ((uint32_t)p[2]<<16) | ((uint32_t)p[3]<<24); }
/* Returns IMAGE_FILE_MACHINE, or 0 if invalid/truncated. */
API int boraemu_probe_pe(const uint8_t *p, size_t n) {
    if (!p || n < 64 || p[0] != 'M' || p[1] != 'Z') return 0;
    uint32_t off = u32(p+60);
    if (off < 64 || off > n || n-off < 26) return 0;
    const uint8_t *h=p+off;
    if (u32(h) != 0x00004550u) return 0;
    uint16_t machine=u16(h+4), optsize=u16(h+20), magic=u16(h+24);
    if (optsize < 2 || (size_t)optsize > n-off-24) return 0;
    if (machine==0x014c && magic==0x010b) return machine;
    if ((machine==0x8664 || machine==0xaa64) && magic==0x020b) return machine;
    return 0;
}
API int boraemu_api_version(void) { return 1; }
JNIEXPORT jint JNICALL Java_com_boragames_emu_NativeBridge_nativeVersion(JNIEnv *env, jclass cls) {
    (void)env; (void)cls; return boraemu_api_version();
}
JNIEXPORT jint JNICALL Java_com_boragames_emu_NativeBridge_nativeProbe(JNIEnv *env, jclass cls, jobject buffer, jint length) {
    (void)cls;
    if (!buffer || length < 0) return 0;
    jlong cap=(*env)->GetDirectBufferCapacity(env,buffer);
    if (cap < length) return 0;
    void *p=(*env)->GetDirectBufferAddress(env,buffer);
    return boraemu_probe_pe((const uint8_t*)p,(size_t)length);
}
