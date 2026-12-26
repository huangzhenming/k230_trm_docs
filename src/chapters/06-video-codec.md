# 6 Video Codec

## 6.1 Overview

&#8195; &#8195; The video is codec that supports H.264/H265/JPEG/MJPEG protocol and performs encode and decode by hardware. The design is half-duplex. At a low level, encoding and decoding never run simultaneously, instead they share hardware resources. When the processor is encoding, decoding, or both encoding and decoding multiple streams concurrently, the video processor is time-multiplexed by switching sessions between frames.

## 6.2 Block diagram

[Figure 6-2-1](#Figure_6-2-1) video core block diagram
<a id=Figure_6-2-1></a>

![](./pictures/picture/video/archi.jpeg)

## 6.3 Function description

### 6.3.1 Features

Video encoding
The video processor supports several video encoding formats.

General encoding features

- Stride support.
- Horizontal and vertical mirroring.
- Support for optional rotation of the source frame in 90 degree steps before encoding. Note If YUV422 is rotated by 90 degrees or 270 degrees and not converted to YUV420, the result is encoded as YUV440.

The video processor supports encoding the following source-frame input formats:

- 1-plane YUV422, scan-line format, interleaved in YUYV or UYVY order. Note YUV422 inputs can be converted to YUV420 format.
- 1-plane RGB, 8-bit, byte address order RGBA, BGRA, ARGB, or ABGR.
- 2-plane YUV420, scan-line format, chroma interleaved in UV or VU order.
- 3-plane YUV420, scan-line format.
- 3-plane YUV420 10-in-16 bit scan line format. Note Support for 3-plane formats is included to help you with testing. Do not use these for maximum performance.
- YUV420 10-bit, P010, little endian, MSB aligned.
- YUV420 10-bit, 2 × 2 tile format.

Supported codecs<br>
The following codec standards are supported for encoding:

- HEVC (H.265) Main.
- HEVC (H.265) Main 10 Profile.
- H.264 Baseline Profile (BP).
- H.264 Main Profile (MP).
- H.264 High Profile (HP).
- H.264 High 10 Profile.
- VP8.
- VP9 Profile 0.
- VP9 Profile 2 at 10-bit depth.
- JPEG, baseline sequential, YUV420 and YUV422. Note Only the JPEG codec can encode YUV422.

HEVC (H.265) encoding features

- The encoded bitstream complies with the HEVC (H.265) Main Profile.
- Encoding speed of 1080p30 for a single core at 300MHz.
- Bitrates up to 50MBit/s for a single core at 300MHz.
- Maximum frame width of 4,096 pixels.
- Maximum frame height of 4,096 pixels.
- 8-bit or 10-bit sample depth with I, P, and Bframes.
- Progressive encoding with 64 × 64 CTU size.
- Tiled mode, up to four tiles, horizontal splits only.
- Wavefront parallel encoding.
- The Motion Estimation (ME) search window is ±128 pixels horizontally, ±64 pixels vertically. - ME search down to Quarter Picture ELement (QPEL) resolution.
- 8 × 8, 16 × 16, and 32 × 32 luma intra-modes.
- 4 × 4, 8 × 8, and 16 × 16 chroma intra-modes.
- 8 × 8, 16 × 16, and 32 × 32 inter-modes.
- 8 × 8, 16 × 16, and 32 × 32 transform size for luma.
- 4 × 4, 8 × 8, and 16 × 16 transform size for chromas.
- Skipped CUs, Merge modes.
- Deblocking.
- Sample Adaptive Offset (SAO).
- Constrained intra-prediction selectable.
- Fixed Quantization Parameters (QP) operation or rate-controlled operation.
- Rate controlled based on bitrate and buffer size settings. This is also known as leaky bucket.
- Long term reference frame.
- Selectable intra-frame refresh interval.
- Slice insertion on a CTU row granularity.
- Possible to limit the search window and the split options.
- Encoders do not prevent the output from exceeding the maximum number of bits per CTU.

H.264 encoding features

- The encoded bitstream complies with the Baseline, Main, High, and High 10 Profiles.
- Encoding speed of 1080p30, single core at 300MHz.
- Bitrates up to 50MBit/s, single core at 300MHz.
- Maximum frame width of 4,096 pixels.
- Maximum frame height of 4,096 pixels.
- I, P, and B frames.
- Progressive encoding.
- Context Adaptive Binary Arithmetic Coding (CABAC) or Context Adaptive Variable Length Coding (CAVLC) entropy coding. Note B frames are not supported with CAVLC entropy coding.
- The Motion Estimation (ME) search window is ±128 pixels horizontally, ±64 pixels vertically.
- ME search down to Quarter Picture Element (QPEL) resolution.
- All 4 × 4, 8 × 8, 16 × 16 luma, and 8 × 8 chroma intra-modes evaluated.
- 8 × 8, and 16 × 16 inter-modes.
- 4 × 4 and 8 × 8 transform.
- Skipped macroblocks.
- Deblocking.
- Constrained intra-prediction selectable.
- Fixed QP operation or rate-controlled operation.
- Rate controlled based on bitrate and buffer size settings. This is also known as leaky bucket.
- Long term reference frame.
- Selectable intra-frame refresh interval.
- Slice insertion on 32-pixel high row granularity.
- Possible to limit the search window and the macroblock split options.
- Escaping to prevent Network Abstraction Layer (NAL) unit start code emulation. This is always enabled and is independent of the NAL packet format setting. For more information, see ITU-T H.264 Annex B. Note Encoders do not prevent the output from exceeding the maximum number of bits per macroblock.

VP8 encoding features

- Encoding speed of 1080p30, single core at 400MHz.
- Bitrates up to 50MBit/s, single core at 400MHz.
- Maximum frame width of 2,048 pixels.
- Maximum frame height of 2,048 pixels.
- I and P frames.
- Progressive encoding.
- The ME search window is ±128 pixels horizontally, ±64 pixels vertically.
- ME search down to QPEL resolution.
- All 4 × 4 and 16 × 16 luma, and 8 × 8 chroma intra-modes evaluated.
- 8 × 8, and 16 × 16 inter-modes.
- Skipped macroblocks.
- Deblocking.
- Fixed QP operation or rate-controlled operation.
- Rate controlled based on bitrate and buffer size settings. This is also known as leaky bucket.
- Selectable intra-frame refresh interval.
- Possible to limit the search window and the macroblock split options.

VP9 encoding features

- The encoded bitstream complies with the VP9 Profile 0 at 8-bit depth, or Profile 2 at 10-bit depth.
- Encoding speed of 1080p30, single core at 300MHz.
- Bitrates up to 50MBit/s, single core at 300MHz.
- Maximum frame width of 4,096 pixels.
- Maximum frame height of 4,096 pixels.
- 8-bit or 10-bit sample depth. I and P frames.
- Progressive encoding.
- Tiled rows and columns.
- The Motion Estimation (ME) search window is ± 128 pixels horizontally and ± 64 pixels vertically.
- ME search down to Quarter Picture ELement (QPEL) resolution.
- 8 × 8, 16 × 16, and 32 × 32 luma intra-modes.
- 4 × 4, 8 × 8, and 16 × 16 chroma intra-modes.
- 8 × 8, 16 × 16, and 32 × 32 inter-modes.
- 8 × 8, 16 × 16, and 32 × 32 transform size for luma.
- 4 × 4, 8 × 8, and 16 × 16 transform size for chroma.
- Skipped superblocks.
- Deblocking.
- Fixed QP operation or rate-controlled operation.
- Rate controlled based on bitrate and buffer size settings, this is also known as leaky bucket.
- Selectable intra-frame refresh interval.
- Implicit or explicit probability update, using delayed contexts.
- Encoding speed of 1080p40 for 4:2:2, single core at 300MHz.
- Bitrates up to 90MBit/s for 4:2:2, single core at 300MHz.
- 4:2:0 and 4:2:2 baseline sequential.
- Programmable full set of Huffman symbols, separate for luma and chroma.
- Programmable full set of quantization matrices, separate for all color components.
- Programmable DC restart interval.
- Maximum frame width of 8,192 pixels.
- Maximum frame height of 8,192 pixels.

Video decoding<br>
The video processor supports several video codecs for decoding.

General decoding features

- Supported source frame output formats are:
  - 2 plane YUV420 scan line format, chroma interleaved in UV or VU order.
  - 3 plane YUV420 scan line format. Note Support for 3-plane formats is included to help you with testing. Do not use these for maximum performance.
  - YUV420 10 bit, P010, little endian, MSB aligned.
  - YUV420 10 bit, 2 × 2 tile format. Note The YUV buffer and stride must have correct alignment for maximum performance.
- Stride support for scan-line formats only.
- Support for rotation of the decoded frame in 90 degree steps before output.
- Support for downscaling the decoded frame horizontally and vertically by a factor of 2 or 4.
- Support for downscaling the decoded frame horizontally and vertically by any factor individually.  The smallest resolution can be 2 x 2 pixels.
- Support for output of average frame luminance and chrominance for each 32 x 32 pixel block, for every output display frame.

Supported codecs<br>
The following codec standards are supported for decoding:

- HEVC (H.265) Main/Main10.
- H.264 Baseline, Main, High, and High10 Progressive Profile.
- AVS Part 2 (Jizhun).
- AVS Part 16 (AVS+, Guangdian).
- AVS2 Part 2 (GY/T 299.1) Main Picture/Main/Main10 bit profile.
- VP8.
- VP9 Profile 0 and VP9 Profile 2 at 10-bit depth, not 12-bit.
- JPEG, baseline sequential, YUV420 and YUV422. Note Only the JPEG codec can decode YUV422.
- VC 1 SP/MP/AP.
- MPEG4 SP/ASP.
- MPEG2 MP.
- H.263 Profile 0.
- RealVideo 8, 9, and 10.

HEVC (H.265) decoding features

- The decoder is fully compliant to the Main and Main10 Profiles.
- Decoding speed equals 2160p30, single core at 600MHz.
- Average bitrates up to 100MBit/s, single core at 600MHz.
- Maximum frame width is 4,096 pixels.
- Maximum frame height is 4,096 pixels.
- Error concealment is performed in case of bit errors.
- Stream parameter information is output. H.264 decoding features
- Baseline, Main, High, and High 10 progressive Profiles.
- If Flexible Macroblock Ordering (FMO) or Arbitrary Slice Ordering (ASO) are used for baseline streams, the decoding speed is WVGA at 30fps for a single core at 400MHz.
- If FMA and ASO are not used, the decoding speeds are:
  - 2160p30 for single core at 600MHz.
  - 1080i60 for single core at 400MHz.
- For progressive streams
  - Average bitrates up to 100MBit/s for a single core at 600MHz.
  - Maximum frame width is 4,096 pixels.
  - Maximum frame height is 4,096 pixels.
- For interlaced streams
  - Average bitrates up to 50MBit/s for a single core at 400MHz.
  - A maximum frame width of 2,048 pixels.
  - A maximum frame height of 4,096 pixels.
- Error concealment is performed in case of bit errors.
- Stream parameter information is output. Escaping to prevent NAL unit start code emulation is always expected. This is independent of the NAL packet format setting. For more information, see ITU T H.264 Annex B. AVS decoding features
- The decoder is fully compliant to AVS Part 2 (Jizhun) and Part 15 (AVS+, Guangdian) for YUV420 only.
- Decoding speed equals 1080p30, single core at 400MHz.
- Average bitrates up to 20MBit/s, single core at 400MHz.
- Maximum frame width is 1,920 pixels.
- Maximum frame height is 1,080 pixels.
- Error concealment is performed in case of bit errors. AVS2 decoding features
- The decoder is fully compliant to AVS2 Part 2 (GY/T 299.1) for YUV420 only.
- Decoding speed equals 2160p30, single core at 600MHz.
- Average bitrates up to 100MBit/s, single core at 600MHz.
- Maximum frame width is 4,096 pixels.
- Maximum frame height is 4,096 pixels.
- Error concealment is performed in case of bit errors.

VP8 decoding features

- The decoder is fully compliant to the VP8 Specification.
- Decoding speed equals 1080p30, single core at 400MHz.
- Average bitrates up to 50MBit/s, single core at 400MHz.
- Maximum frame width is 2,048 pixels.
- Maximum frame height is 2,048 pixels.
- Error concealment is performed in case of bit errors.

VP9 decoding features

- The decoder is fully compliant to Profile 0 and Profile 2, 10-bit. Profile 2 at 12-bit is not supported.
- Decoding speed equals 2160p30, single core at 600MHz assuming no non-visible, no AltRefframes.
- Decoding speed equals 2160p30, single core at 800MHz assuming an AltRef distance of 4.
- Average bitrates up to 60MBit/s, single core at 600MHz.
- Maximum frame width is 4,096 pixels.
- Maximum frame height is 4,096 pixels.
- Error concealment is performed in case of bit errors.
- Stream parameter information is output. VC-1 decoding features
- The decoder is fully compliant to VC-1 Simple, Main, and Advanced Profiles.
- Decoding speed equals 1080p30, or 1080i60, single core at 400MHz.
- Average bitrates up to 40MBit/s, single core at 400MHz.
- Maximum frame width is 2,048 pixels.
- Maximum frame height is 4,096 pixels.
- Error concealment is performed in case of bit errors. Advanced Profile bitstream data is always expected to include the Encapsulation Mechanism. This is independent of the NAL packet format setting. For more information see SMPTE-421M-2006 Annex E. Note The range mapping feature of the VC-1 Advanced Profile does not apply to AFBC output.

JPEG decoding features

- Decoding speed equals 1080p30, single core at 300MHz.
- Average bitrates up to 20MBit/s, single core at 300MHz.
- Support for 4:2:0 output by the video encoder, baseline sequential YYYYCbCr interleaved MCU format only.
- Support for 4:2:2 output by the video encoder, baseline sequential YYCbCr interleaved MCU format only.
- Maximum frame width is 8,192 pixels.
- Maximum frame height is 8,192 pixels.
- Error concealment is performed in case of bit errors.
-

MPEG4 decoding features

- The decoder is compliant to MPEG4 Simple Profile and Advanced Simple Profile.
- Global Motion Compensation (GMC) is limited to a single warp point.
- Decoding speed equals 1080p30, or 1080i60, single core at 400MHz.
- Average bitrates up to 20MBit/s, single core at 400MHz.
- Maximum frame width is 2,048 pixels.
- Maximum frame height is 2,048 pixels.
- Error concealment is performed in case of bit errors.

MPEG2 decoding features

- The decoder is compliant to MPEG2 Main Profile.
- Decoding speed equals 1080p30, or 1080i60, single core at 400MHz.
- Average bitrates up to 20MBit/s, single core at 400MHz.
- Maximum frame width is 4,096 pixels. A maximum frame width of 2048 pixels for interlaced streams.
- Maximum frame height is 4,096 pixels.
- Error concealment is performed in case of bit errors.

H.263 decoding features

- The decoder is compliant to H.263 Profile 0.
- Decoding speed equals 1080p30, single core at 400MHz.
- Average bitrates up to 20MBit/s, single core at 400MHz.
- Maximum frame width is 2,048 pixels.
- Maximum frame height is 2,048 pixels.
- Error concealment is performed in case of bit errors.

RealVideo decoding features

- The decoder is compliant to RealVideo 8, 9, and 10 streams.
- Decoding speed equals 1080p30, single core at 400MHz.
- Average bitrates up to 20MBit/s, single core at 400MHz.
- Maximum frame width is 2,048 pixels.
- Maximum frame height is 2,048 pixels.
- Error concealment is performed in case of bit errors.
- Video in the RealMedia format can be decoded on both single core and multicore configurations, but video in the start code format can only be decoded on a single core configuration.
