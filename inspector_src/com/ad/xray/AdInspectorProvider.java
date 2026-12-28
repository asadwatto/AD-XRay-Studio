package com.ad.xray;

import android.content.ContentProvider;
import android.content.ContentValues;
import android.content.Context;
import android.database.Cursor;
import android.net.Uri;
import android.os.Handler;
import android.os.Looper;

public class AdInspectorProvider extends ContentProvider {
    private static boolean started = false;
    @Override
    public boolean onCreate() {
        if (!started) {
            started = true;
            final Context ctx = getContext();
            new Handler(Looper.getMainLooper()).postDelayed(new Runnable() {
                @Override
                public void run() {
                    if (ctx != null) AdInspectorEngine.init(ctx);
                }
            }, 600L);
        }
        return true;
    }
    @Override public Cursor query(Uri u, String[] p, String s, String[] sa, String so) { return null; }
    @Override public String getType(Uri u) { return null; }
    @Override public Uri insert(Uri u, ContentValues v) { return null; }
    @Override public int delete(Uri u, String s, String[] sa) { return 0; }
    @Override public int update(Uri u, ContentValues v, String s, String[] sa) { return 0; }
}
