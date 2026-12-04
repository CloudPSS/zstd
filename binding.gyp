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
            ],
            # zstd 1.6.0 has a narrowing initializer in its ARM64 NEON code.
            "conditions": [
                ["OS == 'linux' and target_arch == 'arm64'", {
                    "cflags_cc": ["-Wno-error=narrowing"],
                }],
                ["OS == 'mac' and target_arch == 'arm64'", {
                    "xcode_settings": {
                        "OTHER_CPLUSPLUSFLAGS": ["-Wno-error=narrowing"],
                    },
                }],
            ],
        }
    ]
}
