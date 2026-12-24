# 5.3 Secure Connectivity

The MyDrive® Insight PC tool creates a secure connection to the device using the standard TLS protocol and a Danfoss proprietary HMI protocol. Authentication is performed via a null identity certificate from MyDrive® Insight that the device accepts. In the future, it will be possible to replace this with a custom certificate signed by a root certificate authority that the device trusts. This enables mutual authentication, and the device denies connections without a trusted certificate chain.

The HMI connection supports the following cipher suites:

- TLS_CHACHA20_POLY1305_SHA256

- TLS_AES_256_GCM_SHA384

- TLS_AES_128_GCM_SHA256
