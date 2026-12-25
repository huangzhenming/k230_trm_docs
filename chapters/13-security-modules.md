# 13 Security Modules

## 13.1 Overview

&#8195; &#8195;The security subsystem supports the functional specifications of the symmetric algorithm, asymmetric algorithm and hash algorithm.

- Support following symmetric algorithm
  - AES128/192/256
  - CMAC128/192/256
  - SM4-128

- Support following asymmetric algorithm
  - RSA-1024/2048/3072/4096
  - RSA encrypt/decrypt/signature/verify
  - ECC-163/233/283/409/571/192/224/256/384/521
  - ECDSA-233/283/409/571/224/256/384/521
  - ECC CDH-163/233/283/409/571/192/224/256/384/521
  - SM2 encrypt/decrypt/signature/verify

- Support following hash algorithm
- HMAC
- SHA224/256/384/512, SHA_512/224, SHA_512/256
- SM3

## 13.2 features

- TRNG with a PUF-based refinement engine. PUFtrng leverages 1Kb of PUF data for initial seeding.
  - 160Mbps@20Mhz
  - Stabilization time minimum than 50us
- OTP program region has raw OTP density 32Kbits, with security protection
- Support security boot with signature
- Public Key Cryptography (digital signature, key agreement)
  - NIST standard Elliptic Curve (up to P521, B571)
  - ECDSA: FIPS 186-4 Elliptic Curve Digital Signature Algorithm
  - ECDH: NIST SP800-56A Elliptic Curve Diffie-Hellman
  - RSA: FIPS 186-4 (digital signature, validation only) (up to 4096)
  - SM2: GMT-0003
- Private Key Cryptography (encryption, decryption, key wrapping)
  - Cipher: AES128/192/256 , SM4 (GMT-0002)
  - Mode of operation: NIST SP800-38A/B/C/D/E
  - Key wrapping: NIST SP800-38F
- Hash Function (data integrity, message authentication code, key derivation)
  - Hash, HMAC: SHA224/256/384/512, SHA512_224/256, SM3 (GMT-0004)
  - KDF: KBKDF (CTR/FB), PBKDF
