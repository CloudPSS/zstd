{
    "targets": [
        {
            "target_name": "binding",
            "cflags!": ["-fno-exceptions"],
            "cflags_cc!": ["-fno-exceptions"],
            "sources": ["lib/binding.cc"],
            "include_dirs": [
                "<!(node -p \"require('node-addon-api').include_dir\")",
                "lib",
            ],
            "defines": [
                "NAPI_DISABLE_CPP_EXCEPTIONS",
                "NODE_ADDON_API_ENABLE_MAYBE",
                "NDEBUG",
                # zstd explicitly marks its public APIs visible by default.
                "ZSTDLIB_VISIBLE=ZSTDLIB_HIDDEN",
                "ZSTDERRORLIB_VISIBLE=ZSTDERRORLIB_HIDDEN",
                "ZDICTLIB_VISIBLE=ZDICTLIB_HIDDEN",
            ],
            "conditions": [
                [
                    "OS == 'linux'",
                    {
                        "cflags_cc": ["-fvisibility=hidden"],
                    },
                ],
                # zstd 1.6.0 has a narrowing initializer in its ARM64 NEON code.
                [
                    "OS == 'linux' and target_arch == 'arm64'",
                    {
                        "cflags_cc": ["-Wno-error=narrowing"],
                    },
                ],
                [
                    "OS == 'mac' and target_arch == 'arm64'",
                    {
                        "xcode_settings": {
                            "OTHER_CPLUSPLUSFLAGS": ["-Wno-error=narrowing"],
                        },
                    },
                ],
            ],
        }
    ]
}
