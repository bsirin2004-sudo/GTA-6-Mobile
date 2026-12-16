package com.boragames.emu;

import java.nio.ByteBuffer;
import java.io.InputStream;
import java.io.IOException;

public final class NativeBridge {
    static { System.loadLibrary("boraemu"); }
    private NativeBridge() {}
    public static native int nativeVersion();
    private static native int nativeProbe(ByteBuffer buffer, int length);
    public static int probe(byte[] bytes) {
        ByteBuffer b = ByteBuffer.allocateDirect(bytes.length);
        b.put(bytes); b.flip();
        return nativeProbe(b, b.remaining());
    }
    // Only the first 1 MiB is read; unusual PE offsets may be unrecognized.
    public static int probe(InputStream in) throws IOException {
        byte[] buffer = new byte[1024 * 1024];
        int n = 0;
        while (n < buffer.length) {
            int count = in.read(buffer, n, buffer.length - n);
            if (count <= 0) break;
            n += count;
        }
        ByteBuffer b = ByteBuffer.allocateDirect(n);
        b.put(buffer, 0, n); b.flip();
        return nativeProbe(b, n);
    }
    public static String architecture(int machine) {
        switch (machine) {
            case 0x8664: return "Windows x86-64";
            case 0x014c: return "Windows x86";
            case 0xaa64: return "Windows ARM64";
            default: return "Unknown / unsupported / invalid PE header";
        }
    }
}
