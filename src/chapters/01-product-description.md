# 1 Product Description

## 1.1 Description

&#8195; &#8195; K230 is an on-device AI chip for intelligent door locks, dictionary pens, consumer IPC, payment modules, entrance guards, and industrial code readers. It introduces a new generation ISP that can access up to three channels simultaneously, supports multi-channel codecs including H265, depth map extraction unit (DPU), and high-performance neural network processor (KPU), giving K230 paytion-level recognition accuracy. Integrated with PMU, audio codec and security modules, K230 can greatly help users reduce the cost of EBOM.

## 1.2 Application Scenarios

### 1.2.1 K230 intelligent door locks solution

  [Figure 1-1](#3d-struct_hardware_scheme) shows intelligent door locks solution of K230
<a id=3d-struct_hardware_scheme></a>

![](./pictures/top/3d-struct_hardware_scheme.jpg)

### 1.2.2 K230 dictionary pens solution

  [Figure 1-2](#dictionary_pen_hardware_scheme) shows dictionary pens solution of K230
<a id=dictionary_pen_hardware_scheme></a>

![](./pictures/top/dictionary_pen_hardware_scheme.jpg)

### 1.2.3 K230 IPC solution

  [Figure 1-3](#IPC_hardware_scheme) shows IPC solution of K230
<a id=IPC_hardware_scheme></a>

![](./pictures/top/IPC_hardware_scheme.jpg)

## 1.3 Architecture

### 1.3.1 Overview

  [Figure 1-4](#Figure_1-4) shows the logic block diagram of K230
<a id=Figure_1-4></a>

![](./pictures/top/k230_architecture.jpg)

### 1.3.2 Process Core

- Big core(CPU1) XuanTie C908@ 1600 Mhz, 32KB I-cache, 32KB D-cache, 256KB L2 Cache with 128bits vector extension unit
- Small core(CPU0) XuanTie C908@ 800Mhz, 32KB I-cache, 32KB D-cache, 128KB L2 Cache

### 1.3.3 KPU

- Supports multiple precision data types: Compatible with int8 and int16 to meet diverse model requirements.
- Enables weight sparsification and compression: Optimizes weight storage and computation for improved efficiency and resource utilization.
- Performance:
  - mobilenetv2@560fps
  - resnet50@70fps
- Framework compatibility: Fully supports popular deep learning frameworks and model formats, including TVM, TensorFlow, PyTorch, and ONNX.

### 1.3.4 Video CODEC

- Up to 4096 x 4096 resolution for integrated H.264/H.265 encoding and decoding.
- Real-time multi-stream
  - 2960x1666@25fps H.264/H.265 encoding + 720x576@30fps H.264/H.265 encoding + 2960x1666@5fps JPEG encoding
  - 2960x1666@25fps H.264/H.265 decoder + 2960x1666@5fps JPEG decoder
- JPEG encoding and decoding support up to 8K (8192 x 8192) resolution
- Support Fixed QP operation or rate-controlled operation
- Up to 50MBps output bit rate
- Support for rotation of the decoded frame in 90 degree steps before output.
- Support for downscaling the decoded frame horizontally and vertically by a factor of 2 or 4

### 1.3.5 ISP

#### 1.3.5.1 ISP

- Support input format  8/10/12/14 bit Bayer RAW
- Support Output Format YCbCr,RAW, RGB
- 3A functions (AE,AF,and AWB)
- 2DNR and 3DNR
- Mechanical shutter control
- WDR in single wide dynamic frame
- multi-exposure HDR, includes multi exposure stitching and local tone mapping
  - 2960x1666@60fps, DOL2
  - 1920x1080@90fps, DOL3
- Multi-context management to support up to three sensors within a single ISP
- Performance:
  - 3840x2160@30fps
  - 2*1280x1080@30fps + 1920x1080@30fps；

#### 1.3.5.2 DW

- Fisheye correction
- Wide Field of View (FOV) correction
- Keystone correction
- Scaling up from 1x to 4x, apply in dewarp images
- Fisheye 180° /360° view
- 4PTZ view
- Mirror, Flip
- Multi-resize outputs, arbitrary scale ratio

### 1.3.6 Video Interfaces

- VI
  - 1x4 channel and 1x2 channel, or 3x2 channel MIPI VI
  - RAW-8/10/12/14/16
  - Compatibility with mainstream HDR sensors such as Sony, OV, semiconshop, SmartSens
  - Support flash trigger
  - Programmable sensor clock output
  - Configurable hardware frame drop
  - Hardware time stamp
- VO
  - 1x4 channel, or 1x2 channel DSI MIPI VO
  - 4 video layers, 1 backgroud layer, 8 OSD layers
    - video layer0 and layer1 support rotation, x-mirror, and flip, resize
  - Hardware time stamp
  - Maximum resolution of 1080P30

### 1.3.7 3D Processing Engine

- Using 3D structured light depth calculation
- Support multiple operators, including Img_check / LCN / SAD / Post_proc / Align/ Disptodepth
- The maximum resolution of the landscape image is 1920*1080, and the maximum resolution of the portrait image is 1080*1440
- Typical performance is 1280\*800@30fps, 1280\*1080@15fps,1920\*1080@9fps

### 1.3.8 Aduio Interface

- Audio codec, supporting 24-bit input and output
- Stereo and mono modes PDM
- support two differential or single-end dual-channel input, and two signle-end dual-channel output
- support 2 I2S MIC interface
- support up to 8 PDM MIC interface

### 1.3.9 Peripherals

- I2C
  - 5 I2C master interfaces
- UART
  - 5 UART interfaces
- SPI
  - SPI interface
- eMMC/SD/SDIO
  - Two eMMC/SD/SDIO interfaces with protocol SDIO3.0 and eMMC5.1, supporting the 3.3V/1.8V level
  - SDO support 1/4/8bits
  - SD1 support 1/4 bits
- SPI
  - OSPI master with 4/8bits, supporting SDR 166Mhz and DTR 200Mhz
  - Two QSPI master with 1/2/4bits, supporting SDR 104Mhz
- GPIO
  - 64 GPIOs
- USB
  - Two USB2.0 OTG
- PWM
  - 4 PWM interfaces

### 1.3.10 Security

- Secure boot
- Hardware-based encryption and decryption algorithms (including AES, SM4
RSA, SM2,  ECC)
- Hardware-based HASH algorithms (SHA256/SHA512/HMAC_SHA/SM3)
- Hardware TRNG
- 4K bits storage OTP

### 1.3.11 PMU

- Ultra-low power PMU @ uAs

### 1.3.12 Memory Interface

- SDRAM interface
  - Support 16/32-bit LPDDR4 and 32-bit LPDDR3
  - Support dram max capacity 2GB
  - Up to 3200Mbps for LPDDR4
  - Up to 2133Mbps for LPDDR3

### 1.3.13 Startup

&#8195; &#8195; Booting from SPI NOR flash, SPI NAND Flash, or eMMC.

### 1.3.14 Physical Specifications

- Power Consumption
  -2MP@30fps+1280*800@60fps, typical power consumption(TBD)
- Operating voltaqe
  - 0.8V core voltage
  - 1.8/3.3V IO voltage
  - 1.35V/1.2V/1.1V LPDDR3/LPDDR4 SDRAM interface voltage
- package
  - BGA, 0.65mm pitch
  - 13 x 13mm
  - 11 x 11mm (SIP 128MB 16bit LPDDR4)

## 1.4 Boot and Upgrade Modes

### 1.4.1 Overview

&#8195; &#8195; The chip has two CPUs named CPU0 (Small Core) and CPU1 (Big Core).  During the startup, the embedded boot ROM (BOOTROM) starts on CPU0 (small core) after chip reset is deasserted. The dereset of CPU1 (large core) is controlled by the CPU0 (small core).

**Boot media Selection**
The chip can be booted from the following storage media:

- SPI NorFLASH
- SPI NandFLASH
- SD Card
- eMMC Card

The boot medium selection is determined by BOOT signal.

**Burnig(Upgrade) Mode**
The chip can also burn (upgrade) boot media through a USB port, or a serial port. The update mode priority is first through USB port, then serial port when the chip hasn't booted from storage media.

### 1.4.2 Mapping Relation Between Boot Modes

&#8195; &#8195; The boot is determined by BOOT signals. These signals can be obtained by querying PADs level status.

[Table 1-1](#Table_1-1) describes the relationship between boot modes signals.

<a id="Table_1-1"></a> Boot mode

|BOOT1|BOOT0|Boot Mode|
|-----|-----|---------|
|0|0|Boot from SPI NorFlash memory|
|0|1|Boot from SPI NandFlash memory|
|1|0|Boot from eMMC|
|1|1|Boot from SD card|

### 1.4.3 Secure Boot

&#8195; &#8195; K230 supports both secure and non-secure boot modes. The value (obtained from the secure boot flag bit in the OTP module) determines whether the secure or non-secure boot mode is preferred.

In secure boot mode, the chip verifies signatures for the U-Boot. If the signature verification
succeeds, the system starts. Otherwise, the system does not start.

In non-secure boot mode, the chip does not verify signatures for the U-Boot.

## 1.5 Address Space mapping

For details about the address space, see [Table 1-2](#Table_1-2)

<a id="Table_1-2"></a> Address space mapping

|Start Address|End Address|Function|Size|
|-------------|-----------|--------|----|
|0x0000_0000|  0x8000_0000   |DDRC                           |    2GB    |
|0x8000_0000|  0x8020_0000   |KPU L2 Cache|                       2MB    |
|0x8020_0000|  0x8040_0000   |SRAM|                               2MB    |
|0x8040_0000|  0x8040_0800   |KPU Congfiguration|                 2KB    |
|0x8040_0800|  0x8040_0C00   |FFT|                                1KB    |
|0x8040_0C00|  0x8040_1000   |AI 2D Engine|                       2KB    |
|0x8080_0000|  0x8080_4000   |gsdma|                              16KB   |
|0x8080_4000|  0x8080_8000   |DMA|                                16KB   |
|0x8080_8000|  0x8080_C000   |decomp_gzip|                        16KB   |
|0x8080_C000|  0x8081_0000   |non_ai_2d|                          16KB   |
|0x9000_0000|  0x9000_8000   |ISP|                                32KB   |
|0x9000_8000|  0x9000_9000   |DeWarp|                             4KB    |
|0x9000_9000|  0x9000_B000   |RX CSI|                             8KB    |
|0x9040_0000|  0x9041_0000   |H264/HEVC/JPEG Encoder/Decoder|     64KB   |
|0x9080_0000|  0x9084_0000   |2.5D|                               256KB  |
|0x9084_0000|  0x9085_0000   |VO|                                 64KB   |
|0x9085_0000|  0x9085_1000   |VO_cfg/DSI|                         4KB    |
|0x90A0_0000|  0x90A0_0800   |3D Engine|                          2KB    |
|0x9100_0000|  0x9100_0C00   |PMU|                                3KB    |
|0x9100_0C00|  0x9100_1000   |RTC|                                1KB    |
|0x9110_0000|  0x9110_1000   |<a id=cmu_base></a>CMU|             4KB    |
|0x9110_1000|  0x9110_2000   |<a id=rmu_base></a>RMU|             4KB    |
|0x9110_2000|  0x9110_3000   |<a id=boot_base></a>BOOT|           4KB    |
|0x9110_3000|  0x9110_4000   |<a id=pwr_base></a>PWR|             4KB    |
|0x9110_4000|  0x9110_5000   |mailbox|                            4KB    |
|0x9110_5000|  0x9110_5800   |iomux|                              2KB    |
|0x9110_5800|  0x9110_6000   |<a id=timer_base></a>timer|         2KB    |
|0x9110_6000|  0x9110_6800   |wdt0|                               2KB    |
|0x9110_6800|  0x9110_7000   |wdt1|                               2KB    |
|0x9110_7000|  0x9110_7800   |TS|                                 2KB    |
|0x9110_7800|  0x9110_8000   |HDI|                                2KB    |
|0x9110_8000|  0x9110_9000   |<a id=stc_base></a>STC|             4KB    |
|0x9120_0000|  0x9121_0000   |BootRom|                            64KB   |
|0x9121_0000|  0x9121_8000   |Security|                           32KB   |
|0x9140_0000|  0x9140_1000   |UART0|                              4KB    |
|0x9140_1000|  0x9140_2000   |UART1|                              4KB    |
|0x9140_2000|  0x9140_3000   |UART2|                              4KB    |
|0x9140_3000|  0x9140_4000   |UART3|                              4KB    |
|0x9140_4000|  0x9140_5000   |UART4|                              4KB    |
|0x9140_5000|  0x9140_6000   |I2C0|                               4KB    |
|0x9140_6000|  0x9140_7000   |I2C1|                               4KB    |
|0x9140_7000|  0x9140_8000   |I2C2|                               4KB    |
|0x9140_8000|  0x9140_9000   |I2C3|                               4KB    |
|0x9140_9000|  0x9140_A000   |I2C4|                               4KB    |
|0x9140_A000|  0x9140_B000   |PWM|                                4KB    |
|0x9140_B000|  0x9140_C000   |GPIO0|                              4KB    |
|0x9140_C000|  0x9140_D000   |GPIO1|                              4KB    |
|0x9140_D000|  0x9140_E000   |ADC|                                4KB    |
|0x9140_E000|  0x9140_F000   |CODEC|                              4KB    |
|0x9140_F000|  0x9141_0000   |Audio (I2S)|                        4KB    |
|0x9150_0000|  0x9158_0000   |USB2.0 OTG x2|                      256KB  |
|0x9158_0000|  0x9158_2000   |SD HC X2|                           8KB    |
|0x9158_2000|  0x9158_4000   |SPI QOPI x2|                        9KB    |
|0x9158_4000|  0x9158_5000   |SPI OPI |                           4kB    |
|0x9158_5000|  0x9158_5400   |Hi_sys_config space|                1KB    |
|0x9800_0000|  0x9A00_0000   |DDRC  configuration space|          32MB   |
|0xC000_0000|  0xC800_0000   |SPI OPI XIP FLASH|                  128MB  |
|0xf_0000_0000|0xf_0020_3004 |CPU0 (Small core)Plic             | ~2MB   |
|0xf_0000_0000|0xf_0020_3004 |CPU1 (Big core)Plic               | ~2MB   |
