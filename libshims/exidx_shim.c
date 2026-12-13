/*
 * Old libfastcvopt.so references __exidx_start/__exidx_end, which the
 * Android 8.1 camera daemon used to export. libc provides
 * __gnu_Unwind_Find_exidx, so these are only a fallback and never used.
 */
__attribute__((visibility("default"))) int __exidx_start = 0;
__attribute__((visibility("default"))) int __exidx_end = 0;
