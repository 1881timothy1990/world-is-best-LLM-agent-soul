# CI compatibility

Initial run 46800991085 failed at checkout (Git could not find the 64-character remote commit). No tests ran. Upgraded checkout to pinned v7.0.1 (includes the SHA-256 initialization fix from v6.0.3) and setup-python to pinned v7.1.0, verified release tags against GitHub. Added LF checkout policy to preserve catalogue SHA-256 on Windows. These are candidate fixes; check the actual subsequent Actions run before declaring remote CI success.

References: https://github.com/actions/checkout/releases and https://github.com/actions/setup-python/releases.
