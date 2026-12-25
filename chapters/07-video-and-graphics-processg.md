# 7 Video and Graphics Processg

## 7.1 2.5D GPU

### 7.1.1 Overview

&#8195; &#8195; 2.5D GPU defines a next generation high-performance/area UI graphics core designed for hardware acceleration of Graphics API for vector graphics display on a variety of consumer devices.

### 7.1.2 Function description

|Feature |Description|
| -- | --|
|Area | Feature set optimized for small footprint|
|Blending |8 Porter Duff blending modes|
|Rotation |To any angle|
|Fill rules |Odd/even and non-zero|
|Paint paths |Linear and curved paint paths|
|Compression Options| ETC2/DEC600Nano|
|Coordinate systems and transformations |Tessellation uses 3x3 affine transformation.<br>Image drawing uses a 3x3 perspective transformation matrix|
|Paints| Solid and linear paint|
|Pixel formats for image interpolation| 14 pixel formats for image interpolation, including A4/A8|
|Maximum performance| Maximum support 640*480@30fps|

## 7.2 Dewarp

### 7.2.1 Overview

&#8195; &#8195; Dewarp provides both dewarp processing and scalar functionality in a single module. The high performance dewarp processing module allows for the correction of the distortion that is introduced in images produced by fisheye and wide angle lenses. It is implemented with a line/tile-cache based architecture. With configurable address mapping look up tables and per tile processing, it successfully generates a corrected output image.<br>
The scalar processing module provides high-performance scalar processing for YUV images. Three scalar engines and dual AXI master write interfaces provide efficient throughput with a maximum output size of 4096x2160.

### 7.2.2 Block diagram

[Figure 7-2-1](#Figure_7-2-1) dewarp block diagram
<a id=Figure_7-2-1></a>

![](./pictures/picture/isp/DW.jpeg)

### 7.2.3 Function description

#### 7.2.3.1 dewarp

- Line based architecture and configurable map to support various lens distortions
- YUV422 and YUV420 inputs and outputs
- Configurable bilinear interpolation engine
- Grid map with 16x16 pixel macroblocks indexed using X, Y vertex coordinates
- Fisheye correction
- Wide Field of View (FOV) correction
- Keystone correction
- Scaling and 4PTZ view

#### 7.2.3.2 Scaler

- support three scaler engine,with maximum resolutions of: 4K
- Supports YCbCr 4:2:2 and YCbCr 4:2:0 semi-planar inputs
  - For data from DDR: supports YUV422sp, YUV422 interleave and YUV420sp
  - For data from the ISP stream interface: supports YUV420sp and YUV422 sp
  - For data from Dewarp: supports YUV422sp
- Supports YUV and RGB888 output
- Supportw different output formats by choosing different scaling factors for luminance and chrominance components: YUV444, YUV422, YUV420, RGB888
- Support for co-sited and non-co-sited output formats by programmable phase offsets.
- Supports 8 bit or 10 bit component data
- Bypass support
- Separate scaling in horizontal and vertical directions, and for chrominance and luminance components
- Lookup table for programmable scaling characteristics
- Shadow registers for on-the-fly reprogramming of control registers
- Low power design techniques

## 7.3 AI2D Accelerator

### 7.3.1 overview

&#8195; &#8195; The AI2D accelerator is mainly used to realize the calculation of image resize/affine, crop, and pad by hardware, and is used to reduce the workload of the CPU. The CPU or GNNE sends a command to the AI2D accelerator and starts the calculation. After the calculation is completed, the AI2D accelerator will send an interrupt to the CPU or send a done signal to the GNNE.

### 7.3.2 Functional description

- resize
- affine
- The calculation of resize and affine coordinates supports opencv's round, as well as ceil and floor
- pad
Support four edge parts to complement constant pads, the pad value can be specified, and the maximum number of pads on a single side is 1023
- csc
Both input and output images support the following formats
YUV420_NV12
YUV420_NV12
YUV420_I420
YUV400
RGB_packed
RGB_planar
NCHW
- shift
RAW16 input -> shift to RAW8 output
- Support CPU to read internal registers
- The accelerator can access the system SRAM(2MB).
- Support software reset through configuration register
- Support clk gating

**NOTE**
    - Note1: The highest source image resolution supports 4K
    - Note2: All configured ddr addresses follow 16B align, which is friendly to performance
    - Note3: A configuration register cannot exceed 1KB
    - Note4: When configuring cpu, configure 32bit each time, and configure 4 times for each 128bit, and must configure 4 times, the order is from low to high; when configuring GNNE, configure 128bit at a time

### 7.3.3 Register description

Table 7-1 AI2D register list

Offset Address: 0x0 Total Reset Value: 0x0

| Bits | Name | Mode | Description |
| ---- | ----- | ----------- | -------------------- |
| [127:96] | 2d1_src_ch3_addr | RW | Start address of source data channel 3 (larger image)|
| [95:64] | 2d1_src_ch2_addr | RW | Start address of source data channel 2 (larger image)|
| [63:32] | 2d1_src_ch1_addr | RW | Start address of source data channel 1 (larger image)|
| [31:0] | 2d1_src_ch0_addr | RW | Start address of source data channel 0 (larger image)|

<br>

Offset Address: 0x10 Total Reset Value: 0x0

| Bits | Name | Mode | Description |
| ---- | ----- | ----------- | -------------------- |
| [127:96] | 2d1_dst_ch3_addr | RW | Start address of destination data channel 3 (larger image)|
| [95:64] | 2d1_dst_ch2_addr | RW | Start address of destination data channel 2 (larger image)|
| [63:32] | 2d1_dst_ch1_addr | RW | Start address of destination data channel 1 (larger image)|
| [31:0] | 2d1_dst_ch0_addr | RW | The start address of destination data channel 0 (larger picture)|

<br>

Offset Address: 0x20 Total Reset Value: 0x0

| Bits | Name | Mode | Description |
| ---- | ----- | ----------- | -------------------- |
| [127:112] | 2d1_dst_ch3_line_stride | RW | line byte stride of destination data channel 3|
| [111:96] | 2d1_dst_ch2_line_stride | RW | line byte stride of destination data channel 2|
| [95:80] | 2d1_dst_ch1_line_stride | RW | line byte stride of destination data channel 1|
| [79:64] | 2d1_dst_ch0_line_stride | RW | Line byte stride of destination data channel 0|
| [63:48] | 2d1_src_ch3_line_stride | RW | Line byte stride of source data channel 3|
| [47:32] | 2d1_src_ch2_line_stride | RW | Line byte stride of source data channel 2|
| [31:16] | 2d1_src_ch1_line_stride | RW | Line byte stride of source data channel 1|
| [15:0] | 2d1_src_ch0_line_stride | RW | Line byte stride of source data channel 0|

<br>

Offset Address: 0x30 Total Reset Value: 0x0

| Bits | Name | Mode | Description |
| ---- | ----- | ----------- | -------------------- |
| [127:96] | 2d1_coef_m4 | RW | Affine Variation Matrix Coefficient M4|
| [95:64] | 2d1_coef_m3 | RW | Affine Variation Matrix Coefficient M3|
| [63:32] | 2d1_coef_m1 | RW | Affine Variation Matrix Coefficient M1|
| [31:0] | 2d1_coef_m0 | RW | Affine variation matrix coefficient M0|

<br>

Offset Address: 0x40 Total Reset Value: 0x0

| Bits | Name | Mode | Description |
| ---- | ----- | ----------- | -------------------- |
| [127:113] | reserved|||
| [112] | 2d1_bound_smooth | RW | 0: no interpolation smoothing between boundary points and bound, 1: interpolation smoothing between boundary points and bound|
| [111:96] | 2d1_bound_val | RW | When bound_ind==0, the value of the boundary padding|
| [95:92] | 2d1_dst_format | RW | 0-yuv_420_nv12 1-yuv_420_nv21 2-yuv420_i420 3-nchw 4-rgb888 5-raw16|
| [91:88] | 2d1_src_format | RW | 0-yuv_420_nv12 1-yuv_420_nv21 2-yuv420_i420 3-nchw 4-rgb888 5-raw16|
| [87:84] | 2d1_bound_ind | RW | When bilinear interpolation. 0: Complement constant beyond the boundary, 1: Copy boundary beyond the boundary|
| [80:76] | 2d1_shift | RW | Negative 8 to 8. If shift is less than 0, shift left; if shift is greater than 0, shift right with round, for raw16 to raw8|
| [75:74] | 2d1_pad_mode | RW | 0: const mode, 1: copy mode, 2: mirror mode|
| [73:72] | 2d1_inter_mode | RW | 0: nearest neighbor; 1: bilinear|
| [71:70] | 2d1_cord_round | RW | Rounding method for coordinate calculations. 0: round 1: ceil, 2: floor. Configure according to tf/opencv|
| [69:67] | 2d1_dst_channel_num | RW | Number of channels, used in nchw and raw16 formats|
| [66:64] | 2d1_src_channel_num | RW | Channel number, used in nchw and raw16 formats|
| [63:32] | reserved|||
| [31:0] | reserved|||

<br>

Offset Address: 0x50 Total Reset Value: 0x0

| Bits | Name | Mode | Description |
| ---- | ----- | ----------- | -------------------- |
| [127:120] | reserved|||
| [119:108] | 2d1_csc_coef7 | RW | Color gamut conversion coefficient|
| [107:96] | 2d1_csc_coef6 | RW | Color gamut conversion coefficient|
| [87:76] | 2d1_csc_coef5 | RW | Color gamut conversion coefficient|
| [75:64] | 2d1_csc_coef4 | RW | Color gamut conversion coefficient|
| [55:44] | 2d1_csc_coef3 | RW | Color gamut conversion coefficient|
| [43:32] | 2d1_csc_coef2 | RW | Color gamut conversion coefficient|
| [23:12] | 2d1_csc_coef1 | RW | Color gamut conversion coefficient|
| [11:0] | 2d1_csc_coef0 | RW | Color gamut conversion coefficient|

<br>

Offset Address: 0x60 Total Reset Value: 0x0

| Bits | Name | Mode | Description |
| ---- | ----- | ----------- | -------------------- |
| [127:88] | reserved|||
| [87:76] | 2d1_csc_coef9 | RW | Color gamut conversion coefficient|
| [75:64] | 2d1_csc_coef8 | RW | Color gamut conversion coefficient|
| [59] | input_data_signed | RW | input data sign, 0: unsigned input 1: signed input|
| [58] | 2d1_cmd_id | RW | 0: cpu ,1: kpu|
| [57] | 2d1_dst_id | RW | 0: GLB, 1: DDR|
| [56] | 2d1_src_id | RW | 0: GLB, 1: DDR|
| [55:48] | 2d1_pad_value_ch3 | RW | ch3 constant pad value when pad_mod=0|
| [47:40] | 2d1_pad_value_ch2 | RW | ch2 constant pad value when pad_mod=0|
| [39:32] | 2d1_pad_value_ch1 | RW | ch1 constant pad value when pad_mod=0|
| [31:24] | 2d1_pad_value_ch0 | RW | ch0 constant pad value when pad_mod=0|
| [23:12] | 2d1_csc_coef11 | RW | Color gamut conversion coefficient|
| [11:0] | 2d1_csc_coef10 | RW | Color gamut conversion coefficient|

<br>

Offset Address: 0x70 Total Reset Value: 0x0

| Bits | Name | Mode | Description |
| ---- | ----- | ----------- | -------------------- |
| [127] | 2d1_csc_en | RW | Whether to enable the conversion from yuv to rgb domain|
| [126] | 2d1_intr_mask | RW | Whether the mask is interrupted or the done signal returned to the kpu, with 1 means mask off interrupt or done signal, with 0 means no mask|
| [124:112] | 2d1_dst_slice_height | RW | The width of the dst slice|
| [108:96] | 2d1_dst_slice_width | RW | The width of the dst slice|
| [92:80] | 2d1_src_slice_height | RW | height of src slice|
| [76:64] | 2d1_src_slice_width | RW | Width of the src slice|
| [57:48] | 2d1_pad_right | RW | pad right points|
| [41:32] | 2d1_pad_left | RW | pad left points|
| [25:16] | 2d1_pad_down | RW | pad down points|
| [9:0] | 2d1_pad_top | RW | pad top points|

<br>

Offset Address: 0x80 Total Reset Value: 0x0

| Bits | Name | Mode | Description |
| ---- | ----- | ----------- | -------------------- |
| [127] | 2d1_calc_en | WO | 2d1 calculation enable|
| [126:125] | reserved|||
| [124:112] | 2d1_dst_slice_offset_y | RW | The starting offset of the current slice in the y direction of the target image (pixel offset)|
| [108:96] | 2d1_dst_slice_offset_x | RW | The starting offset of the current slice in the target x direction (pixel offset)|
| [92:80] | 2d1_src_slice_offset_y | RW | The starting offset of the current slice in the y direction of the original image (pixel offset)|
| [76:64] | 2d1_src_slice_offset_x | RW | The starting offset of the current slice in the x direction of the original image (pixel offset)|
| [63:32] | 2d1_coef_m5 | RW | Affine Variation Matrix Coefficient M5|
| [31:0] | 2d1_coef_m2 | RW | Affine variation matrix coefficient M2|

<br>

Offset Address: 0x90 Total Reset Value: 0x0

| Bits | Name | Mode | Description |
| ---- | ----- | ----------- | -------------------- |
| [127:32] | reserved |||
| [31:16] | wt_os_cnt| RO | Write bus outstanding counter value|
| [15:0] | 2d1_intr_num| RO| Interrupt number register, 0 means normal interrupt, 1 means timeout interrupt, 2 means write exception interrupt|

<br>

Offset Address: 0xa0 Total Reset Value: 0x0

| Bits | Name | Mode | Description |
| ---- | ----- | ----------- | -------------------- |
| [127:1] | reserved |||
| [0] | 2d1_intr_clear |WO| Write 1 to clear interrupt|

<br>

Offset Address: 0xb0 Total Reset Value: 0x0

| Bits | Name | Mode | Description |
| ---- | ----- | ----------- | -------------------- |
| [127:1] | reserved |||
| [0] | stop_busy |RO| Hardware internal self-clearing|

<br>

Offset Address: 0xc0 Total Reset Value: 0x0

| Bits | Name | Mode | Description |
| ---- | ----- | ----------- | -------------------- |
| [127:33] | reserved|||
| [32] | disable_auto_cg | RW | Not configured by default, with 1 means disable clock gating inside the hardware|
|[31:0] | wcd_num | RW | Hardware watchdog timeout upper limit|

<br>

Offset Address: 0xd0 Total Reset Value: 0x0

| Bits | Name | Mode | Description |
| ---- | ----- | ----------- | -------------------- |
| [127:0] | debug_reg| RO| debug register|

<br>

## 7.4 NONAI-2D

### 7.4.1 Overview

The 2D accelerator is mainly used for hardware realization of image OSD, CSC calculation and draw border,the external interface is the standard axi4 master interface (data interface), apb3 interface (configuration path) and interrupt output.

### 7.4.2 Features

- Support OSD mode
- ​Support CSC mode
- ​Support draw border mode
- ​Support corp operation

### 7.4.3 Block Diagram

[Figure 7-4-1](#Figure_7-4-1) noai-2d block diagram
<a id=Figure_7-4-1></a>

![](./pictures/kpu/noai-2d.png)

<br>

**Submodule description**
<br>
1.cmd_ctrl module, the instruction analysis module, receives the configuration information from the bus, analyzes the relevant parameters, and completes the interrupt interaction.

2.rx_ctrl module, the main job of this module is to generate addresses according to the input image and various parameters of osd; and cache the loaded data and output it to the computing module.

3.CSC module, the main function of the csc module is to convert the input data into a variety of different color space formats.

4.OSD module, weighted and superimposed computing unit, bypass in non-osd computing mode.

5.tx_ctrl module, the output result buffer unit; at the same time, the calculation result is written back to the AXI bus.

6.draw_border module, the video format currently only supports NV12, NV21, and I420. It does not need to load data through the bus, and directly writes the pixel value of the border to the corresponding position of the image through the axi write port.

### 7.4.4 Function Description

- The osd module supports up to three channels of data overlay, and the overlay order is configurable, and each map supports up to 8 areas.
- CSC conversion coefficient can be configured.
- Supports up to 32 borders, and borders can overlap.
- Internally integrates two-dimensional TX DMA and RX DMA, supports crop operation, supports standard axi-4 protocol, data bus bit width 64bit, address bus bit width 32bit.
- The data bit width of the axi bus is 64 bits, the maximum outstanding is 8, and the maximum burst len is limited to 16.
- The configuration interface supports the apb3.0 protocol, with a data bit width of 32 bits and an address bit width of 32 bits.
- Support nonai2d internal reset.
- Support dynamic CLK Gating.

### 7.4.5 Register Summary

&#8195; &#8195; The following table is the list of nonai2d registers, where 0x3a0-0x3c0 are public registers, 0x000-0x380 are stream registers, this design supports 3 streams, and the base addresses of the three streams are 0x0000_0000, 0x0000_0400, 0x0000_0800 respectively. For the convenience of expression, the register and offset address of stream0 are listed, and the base address can be added to the offset addresses of the other two streams.

| Offset | Name | Description |
| ---- | -------- | ----------- |
| 0x000 | [STREAM0_MAIN_CTRL_CFG0](#STREAM0_MAIN_CTRL_CFG0 )| |
| 0x004 | [STREAM0_MAIN_CTRL_CFG1](#STREAM0_MAIN_CTRL_CFG1 )| |
| 0x008 | [STREAM0_MAIN_CTRL_CFG2](#STREAM0_MAIN_CTRL_CFG2 )| |
| 0x00c | [STREAM0_MAIN_CTRL_CFG3](#STREAM0_MAIN_CTRL_CFG3 )| |
| 0x010 | [STREAM0_MAIN_CTRL_CFG4](#STREAM0_MAIN_CTRL_CFG4 )| |
| 0x014 | [STREAM0_MAIN_CTRL_CFG5](#STREAM0_MAIN_CTRL_CFG5 )| |
| 0x018 | [STREAM0_MAIN_CTRL_CFG6](#STREAM0_MAIN_CTRL_CFG6 )| |
| 0x01c | [STREAM0_MAIN_CTRL_CFG7](#STREAM0_MAIN_CTRL_CFG7 )| |
| 0x03c | [STREAM0_MAIN_CTRL_CFG8](#STREAM0_MAIN_CTRL_CFG8 )| |
| 0x05c | [STREAM0_MAIN_CTRL_CFG9](#STREAM0_MAIN_CTRL_CFG9 )| |
| 0x07c | [STREAM0_MAIN_CTRL_CFG10](#STREAM0_MAIN_CTRL_CFG10)| |
| 0x09c | [STREAM0_MAIN_CTRL_CFG11](#STREAM0_MAIN_CTRL_CFG11)| |
| 0x0bc | [STREAM0_MAIN_CTRL_CFG12](#STREAM0_MAIN_CTRL_CFG12)| |
| 0x0dc | [STREAM0_MAIN_CTRL_CFG13](#STREAM0_MAIN_CTRL_CFG13)| |
| 0x0fc | [STREAM0_MAIN_CTRL_CFG14](#STREAM0_MAIN_CTRL_CFG14)| |
| 0x11c | [STREAM0_MAIN_CTRL_CFG15](#STREAM0_MAIN_CTRL_CFG15)| |
| 0x13c | [STREAM0_MAIN_CTRL_CFG16](#STREAM0_MAIN_CTRL_CFG16)| |
| 0x140 | [STREAM0_MAIN_CTRL_CFG17](#STREAM0_MAIN_CTRL_CFG17)| |
| 0x144 | [STREAM0_MAIN_CTRL_CFG18](#STREAM0_MAIN_CTRL_CFG18)| |
| 0x148 | [STREAM0_MAIN_CTRL_CFG19](#STREAM0_MAIN_CTRL_CFG19)| |
| 0x14c | [STREAM0_MAIN_CTRL_CFG20](#STREAM0_MAIN_CTRL_CFG20)| |
| 0x150 | [STREAM0_MAIN_CTRL_CFG21](#STREAM0_MAIN_CTRL_CFG21)| |
| 0x1d0 | [STREAM0_MAIN_CTRL_CFG22](#STREAM0_MAIN_CTRL_CFG22)| |
| 0x250 | [STREAM0_MAIN_CTRL_CFG23](#STREAM0_MAIN_CTRL_CFG23)| |
| 0x2d0 | [STREAM0_MAIN_CTRL_CFG24](#STREAM0_MAIN_CTRL_CFG24)| |
| 0x350 | [STREAM0_MAIN_CTRL_CFG25](#STREAM0_MAIN_CTRL_CFG25)| |
| 0x354 | [STREAM0_MAIN_CTRL_CFG26](#STREAM0_MAIN_CTRL_CFG26)| |
| 0x358 | [STREAM0_MAIN_CTRL_CFG27](#STREAM0_MAIN_CTRL_CFG27)| |
| 0x35c | [STREAM0_MAIN_CTRL_CFG28](#STREAM0_MAIN_CTRL_CFG28)| |
| 0x360 | [STREAM0_MAIN_CTRL_CFG29](#STREAM0_MAIN_CTRL_CFG29)| |
| 0x364 | [STREAM0_MAIN_CTRL_CFG30](#STREAM0_MAIN_CTRL_CFG30)| |
| 0x368 | [STREAM0_MAIN_CTRL_CFG31](#STREAM0_MAIN_CTRL_CFG31)| |
| 0x36c | [STREAM0_MAIN_CTRL_CFG32](#STREAM0_MAIN_CTRL_CFG32)| |
| 0x370 | [STREAM0_MAIN_CTRL_CFG33](#STREAM0_MAIN_CTRL_CFG33)| |
| 0x374 | [STREAM0_MAIN_CTRL_CFG34](#STREAM0_MAIN_CTRL_CFG34)| |
| 0x378 | [STREAM0_MAIN_CTRL_CFG35](#STREAM0_MAIN_CTRL_CFG35)| |
| 0x37c | [STREAM0_MAIN_CTRL_CFG36](#STREAM0_MAIN_CTRL_CFG36)| |
| 0x380 | [STREAM0_MAIN_CTRL_CFG37](#STREAM0_MAIN_CTRL_CFG37)| |
| 0x3a0 | [MAIN_CTRL_CFG31](#MAIN_CTRL_CFG31        )| |
| 0x3a4 | [MAIN_CTRL_CFG32](#MAIN_CTRL_CFG32        )| |
| 0x3a8 | [MAIN_CTRL_CFG33](#MAIN_CTRL_CFG33        )| |
| 0x3ac | [MAIN_CTRL_CFG34](#MAIN_CTRL_CFG34        )| |
| 0x3b0 | [MAIN_CTRL_CFG35](#MAIN_CTRL_CFG35        )| |
| 0x3b4 | [MAIN_CTRL_CFG36](#MAIN_CTRL_CFG36        )| |
| 0x3b8 | [MAIN_CTRL_CFG37](#MAIN_CTRL_CFG37        )| |
| 0x3bc | [MAIN_CTRL_CFG38](#MAIN_CTRL_CFG38        )| |
| 0x3c0 | [MAIN_CTRL_CFG39](#MAIN_CTRL_CFG39        )| |

### 7.4.6 Register Description

**STREAM0_MAIN_CTRL_CFG0** <a id="STREAM0_MAIN_CTRL_CFG0"></a><br>
**(description)** STREAM0_MAIN_CTRL_CFG0 is a register that configures input image pixels.
Offset Address: 0x000 Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [31:16]   | RW      | stream0_gb_src_height |input image height  | 0x0       |
| [15:0]    | RW      | stream0_gb_src_width  |input image width   | 0x0       |

<br>

**STREAM0_MAIN_CTRL_CFG1** <a id="STREAM0_MAIN_CTRL_CFG1"></a><br>
**(description)** STREAM0_MAIN_CTRL_CFG1 the register to configure the start address of the input image.
Offset Address: 0x004 Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [31:0]   | RW      | stream0_gb_src_ch0_addr | the start address of image channel 0                   | 0x0       |

<br>

**STREAM0_MAIN_CTRL_CFG2** <a id="STREAM0_MAIN_CTRL_CFG2"></a><br>
**(description)** STREAM0_MAIN_CTRL_CFG2 the register to configure the start address of the input image.
Offset Address: 0x008 Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [31:0]   | RW      | stream0_gb_src_ch1_addr | the start address of image channel 1                   | 0x0       |

<br>

**STREAM0_MAIN_CTRL_CFG3** <a id="STREAM0_MAIN_CTRL_CFG3"></a><br>
**(description)** STREAM0_MAIN_CTRL_CFG3 the register to configure the start address of the input image.
Offset Address: 0x00c Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [31:0]   | RW      | stream0_gb_src_ch2_addr | the start address of image channel 2                   | 0x0       |

<br>

**STREAM0_MAIN_CTRL_CFG4** <a id="STREAM0_MAIN_CTRL_CFG4"></a><br>
**(description)** STREAM0_MAIN_CTRL_CFG4 line byte stride register.
Offset Address: 0x010 Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [31:16]   | RW      | stream0_gb_src_ch1_line_byte_stride |Line byte stride of input image channel 1(The size of each row in memory)                     | 0x0       |
| [15:0]    | RW      | stream0_gb_src_ch0_line_byte_stride |Line byte stride of input image channel 0                     | 0x0       |

<br>

**STREAM0_MAIN_CTRL_CFG5** <a id="STREAM0_MAIN_CTRL_CFG5"></a><br>
**(description)** STREAM0_MAIN_CTRL_CFG5 line byte stride register.
Offset Address: 0x014 Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [31:16]  | -       | reserved                | Reserved                     | 0x0       |
| [15:0]   | RW      | stream0_gb_src_ch2_line_byte_stride | Line byte stride of input image channel 2                  | 0x0       |

<br>

**STREAM0_MAIN_CTRL_CFG6** <a id="STREAM0_MAIN_CTRL_CFG6"></a><br>
**(description)** STREAM0_MAIN_CTRL_CFG6 image format register.
Offset Address: 0x018 Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [31:24]  | -       | reserved                | Reserved                     | 0x0       |
| [23:16]   | RW      | stream0_gb_dst_format |the format of the output image,0-yuv420 nv12; 1-yuv420 nv21; 2-yuv420 i420; 3-yuv422p; 4-argb8888; 5-argb4444; 6-argb1555; 7-xrgb8888; 8-xrgb4444; 9-xrgb1555;10-bgra8888; 11-bgra4444; 12-bgra5551; 13-bgrx8888; 14-bgrx4444; 15-bgrx5551 16-rgb888; 17-bgr888 ;18-rgb565; 19-bgr565; 20-separate rgb                     | 0x0       |
| [15:8]  | -       | reserved                | Reserved                     | 0x0       |
| [7:0]    | RW      | stream0_gb_src_format |the format of the input image,0-yuv420 nv12; 1-yuv420 nv21; 2-yuv420 i420; 3-yuv422p; 4-argb8888; 5-argb4444; 6-argb1555; 7-xrgb8888; 8-xrgb4444; 9-xrgb1555;10-bgra8888; 11-bgra4444; 12-bgra5551; 13-bgrx8888; 14-bgrx4444; 15-bgrx5551 16-rgb888; 17-bgr888 ;18-rgb565; 19-bgr565; 20-separate rgb                     | 0x0       |

<br>

**STREAM0_MAIN_CTRL_CFG7** <a id="STREAM0_MAIN_CTRL_CFG7"></a><br>
**(description)** STREAM0_MAIN_CTRL_CFG7 stream0_region0~stream0_region7 osd overlay area size register.
Offset Address: 0x01c~0x038 Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [31:16]  | RW       | gb_height| The height of the osd overlay area                  | 0x0       |
| [15:0]   | RW       | gb_width | The width of the osd overlay                  | 0x0       |

<br>

**STREAM0_MAIN_CTRL_CFG8** <a id="STREAM0_MAIN_CTRL_CFG8"></a><br>
**(description)** STREAM0_MAIN_CTRL_CFG8 stream0_region0~stream0_region7 The location of the osd overlay area.
Offset Address: 0x03c~0x058 Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [31:16]  | RW       | gb_start_addry|  The pixel offset of the upper left point of the osd overlay area in the y direction of the original image                 | 0x0       |
| [15:0]   | RW       | gb_start_addrx| The pixel offset of the upper left point of the osd overlay area in the x direction of the original image                  | 0x0       |

<br>

**STREAM0_MAIN_CTRL_CFG9** <a id="STREAM0_MAIN_CTRL_CFG9"></a><br>
**(description)** STREAM0_MAIN_CTRL_CFG9 stream0_region0~stream0_region7 the starting address of the osd overlay area.
Offset Address: 0x05c~0x078 Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [31:0]  | RW       | gb_osd_ch0_addr|  The starting address of osd channel 0                 | 0x0       |

<br>

**STREAM0_MAIN_CTRL_CFG10** <a id="STREAM0_MAIN_CTRL_CFG10"></a><br>
**(description)** STREAM0_MAIN_CTRL_CFG10 stream0_region0~stream0_region7 the starting address of the osd overlay area.
Offset Address: 0x07c~0x098 Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [31:0]  | RW       | gb_osd_ch1_addr|  The starting address of osd channel 1                 | 0x0       |

<br>

**STREAM0_MAIN_CTRL_CFG11** <a id="STREAM0_MAIN_CTRL_CFG11"></a><br>
**(description)** STREAM0_MAIN_CTRL_CFG11 stream0_region0~stream0_region7 the starting address of the osd overlay area.
Offset Address: 0x09c~0x0b8 Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [31:0]  | RW       | gb_osd_ch2_addr|  The starting address of osd channel 2                 | 0x0       |

<br>

**STREAM0_MAIN_CTRL_CFG12** <a id="STREAM0_MAIN_CTRL_CFG12"></a><br>
**(description)** STREAM0_MAIN_CTRL_CFG12 stream0_region0~stream0_region7 osd line byte stride register.
Offset Address: 0x0bc~0x0d8 Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [31:16]   | RW      | gb_osd_ch1_line_byte_stride |the line byte stride of osd channel 1                     | 0x0       |
| [15:0]    | RW      | gb_osd_ch0_line_byte_stride |the line byte stride of osd channel 0                     | 0x0       |

<br>

**STREAM0_MAIN_CTRL_CFG13** <a id="STREAM0_MAIN_CTRL_CFG13"></a><br>
**(description)** STREAM0_MAIN_CTRL_CFG13 stream0_region0~stream0_region7 osd line byte stride register.
Offset Address: 0x0dc~0x0f8 Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [31:16]  | -       | reserved                | Reserved                     | 0x0       |
| [15:0]   | RW      | gb_osd_ch2_line_byte_stride | the line byte stride of osd channel 2                   | 0x0       |

<br>

**STREAM0_MAIN_CTRL_CFG14** <a id="STREAM0_MAIN_CTRL_CFG14"></a><br>
**(description)** STREAM0_MAIN_CTRL_CFG14 stream0_region0~stream0_region7 osd configuration register.
Offset Address: 0x0fc~0x118 Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [31:24]   | RW      | gb_bg_global_alpha   | The global alpha of the background layer| 0x0       |
| [23:16]    | RW      | gb_osd_global_alpha  | The global alpha of the osd layer| 0x0       |
| [15:8]   | RW| gb_video_global_alpha |The global alpha of the video layer| 0x0       |
| [3:0]   | RW| gb_add_order |osd add order: video at the bottom->OSD                              0000<br>OSD at the bottom->video                              0001<br>video at the bottom->background                             0010<br>background at the bottom->video                             0011<br>video at the bottom->background->OSD                  0100<br>video at the bottom->OSD->background                  0101<br>background at the bottom->video->OSD                  0110<br>background at the bottom->OSD->video                  0111<br>OSD at the bottom->video->background                  1000<br>OSD at the bottom->background->video                  1001| 0x0       |

<br>

**STREAM0_MAIN_CTRL_CFG15** <a id="STREAM0_MAIN_CTRL_CFG15"></a><br>
**(description)** STREAM0_MAIN_CTRL_CFG15 stream0_region0~stream0_region7 background color of osd.
Offset Address: 0x11c~0x138 Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [31:0]  | RW       | gb_bg_color|  background color of osd                 | 0x0       |

<br>

**STREAM0_MAIN_CTRL_CFG16** <a id="STREAM0_MAIN_CTRL_CFG16"></a><br>
**(description)** STREAM0_MAIN_CTRL_CFG16 the starting address of the output image.
Offset Address: 0x13c Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [31:0]  | RW       | stream0_gb_dst_ch0_addr|  The starting address of channel 0 of the output image                 | 0x0       |

<br>

**STREAM0_MAIN_CTRL_CFG17** <a id="STREAM0_MAIN_CTRL_CFG17"></a><br>
**(description)** STREAM0_MAIN_CTRL_CFG17 the starting address of the output image.
Offset Address: 0x140 Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [31:0]  | RW       | stream0_gb_dst_ch1_addr|  The starting address of channel 1 of the output image                 | 0x0       |

<br>

**STREAM0_MAIN_CTRL_CFG18** <a id="STREAM0_MAIN_CTRL_CFG18"></a><br>
**(description)** STREAM0_MAIN_CTRL_CFG18 the starting address of the output image.
Offset Address: 0x144 Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [31:0]  | RW       | stream0_gb_dst_ch2_addr|  The starting address of channel 2 of the output image                 | 0x0       |

<br>

**STREAM0_MAIN_CTRL_CFG19** <a id="STREAM0_MAIN_CTRL_CFG19"></a><br>
**(description)** STREAM0_MAIN_CTRL_CFG19 line byte stride register.
Offset Address: 0x148 Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [31:16]   | RW      | stream0_gb_dst_ch1_line_byte_stride |the line byte stride of output image channel 1                     | 0x0       |
| [15:0]    | RW      | stream0_gb_dst_ch0_line_byte_stride |the line byte stride of output image channel 0                     | 0x0       |

<br>

**STREAM0_MAIN_CTRL_CFG20** <a id="STREAM0_MAIN_CTRL_CFG20"></a><br>
**(description)** STREAM0_MAIN_CTRL_CFG20 line byte stride register.
Offset Address: 0x14c Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [31:16]  | -       | reserved                | Reserved                     | 0x0       |
| [15:0]   | RW      | stream0_gb_dst_ch2_line_byte_stride | the line byte stride of output image channel 2                   | 0x0       |

<br>

**STREAM0_MAIN_CTRL_CFG21** <a id="STREAM0_MAIN_CTRL_CFG21"></a><br>
**(description)** STREAM0_MAIN_CTRL_CFG21 stream0_border0~stream0_border31 draw border size register.
Offset Address: 0x150~0x1cc Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [31:16]   | RW      | gb_height | the hight of the border                    | 0x0       |
| [15:0]    | RW      | gb_width  | the width of the border                   | 0x0       |

<br>

**STREAM0_MAIN_CTRL_CFG22** <a id="STREAM0_MAIN_CTRL_CFG22"></a><br>
**(description)** STREAM0_MAIN_CTRL_CFG22 stream0_border0~stream0_border31 the line wide register.
Offset Address: 0x1d0~0x24c Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [31:16]   | -      | reserved |  Reserved                   | 0x0       |
| [15:0]    | RW      | gb_line_wide  |the line wide of the border                     | 0x0       |

<br>

**STREAM0_MAIN_CTRL_CFG23** <a id="STREAM0_MAIN_CTRL_CFG23"></a><br>
**(description)** STREAM0_MAIN_CTRL_CFG23 stream0_border0~stream0_border31 border color register.
Offset Address: 0x250~0x2cc Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [31:0]    | RW      | gb_color  |the color of the border                     | 0x0       |

<br>

**STREAM0_MAIN_CTRL_CFG24** <a id="STREAM0_MAIN_CTRL_CFG24"></a><br>
**(description)** STREAM0_MAIN_CTRL_CFG24 stream0_border0~stream0_border31 border position register.
Offset Address: 0x2d0~0x34c Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [31:16]   | RW      | gb_start_addry |The pixel offset of the upper left corner of the border in the y direction of the original image                     | 0x0       |
| [15:0]    | RW      | gb_start_addrx  |The pixel offset of the upper left corner of the border in the x direction of the original image                     | 0x0       |

<br>

**STREAM0_MAIN_CTRL_CFG25** <a id="STREAM0_MAIN_CTRL_CFG25"></a><br>
**(description)** STREAM0_MAIN_CTRL_CFG25 the register of image csc conversion coefficients.
Offset Address: 0x350 Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [31:28]  | -       | reserved                | Reserved                     | 0x0       |
| [27:16]   | RW      | stream0_gb_csc_coef1 |csc coefficient 1                     | 0x0       |
| [15:12]  | -       | reserved                | Reserved                     | 0x0       |
| [11:0]    | RW      | stream0_gb_csc_coef0 |csc coefficient 0                     | 0x0       |

<br>

**STREAM0_MAIN_CTRL_CFG26** <a id="STREAM0_MAIN_CTRL_CFG26"></a><br>
**(description)** STREAM0_MAIN_CTRL_CFG26 the register of image csc conversion coefficients.
Offset Address: 0x354 Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [31:28]  | -       | reserved                | Reserved                     | 0x0       |
| [27:16]   | RW      | stream0_gb_csc_coef3 |csc coefficient 3                     | 0x0       |
| [15:12]  | -       | reserved                | Reserved                     | 0x0       |
| [11:0]    | RW      | stream0_gb_csc_coef2 |csc coefficient 2                     | 0x0       |

<br>

**STREAM0_MAIN_CTRL_CFG27** <a id="STREAM0_MAIN_CTRL_CFG27"></a><br>
**(description)** STREAM0_MAIN_CTRL_CFG27 the register of image csc conversion coefficients.
Offset Address: 0x358 Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [31:28]  | -       | reserved                | Reserved                     | 0x0       |
| [27:16]   | RW      | stream0_gb_csc_coef5 |csc coefficient 5                     | 0x0       |
| [15:12]  | -       | reserved                | Reserved                     | 0x0       |
| [11:0]    | RW      | stream0_gb_csc_coef4 |csc coefficient 4                     | 0x0       |

<br>

**STREAM0_MAIN_CTRL_CFG28** <a id="STREAM0_MAIN_CTRL_CFG28"></a><br>
**(description)** STREAM0_MAIN_CTRL_CFG28 the register of image csc conversion coefficients.
Offset Address: 0x35c Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [31:28]  | -       | reserved                | Reserved                     | 0x0       |
| [27:16]   | RW      | stream0_gb_csc_coef7 |csc coefficient 7                     | 0x0       |
| [15:12]  | -       | reserved                | Reserved                     | 0x0       |
| [11:0]    | RW      | stream0_gb_csc_coef6 |csc coefficient 6                     | 0x0       |

<br>

**STREAM0_MAIN_CTRL_CFG29** <a id="STREAM0_MAIN_CTRL_CFG29"></a><br>
**(description)** STREAM0_MAIN_CTRL_CFG29 the register of image csc conversion coefficients.
Offset Address: 0x360 Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [31:28]  | -       | reserved                | Reserved                     | 0x0       |
| [27:16]   | RW      | stream0_gb_csc_coef9 |csc coefficient 9                     | 0x0       |
| [15:12]  | -       | reserved                | Reserved                     | 0x0       |
| [11:0]    | RW      | stream0_gb_csc_coef8 |csc coefficient 8                     | 0x0       |

<br>

**STREAM0_MAIN_CTRL_CFG30** <a id="STREAM0_MAIN_CTRL_CFG30"></a><br>
**(description)** STREAM0_MAIN_CTRL_CFG30 the register of image csc conversion coefficients.
Offset Address: 0x364 Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [31:28]  | -       | reserved                | Reserved                     | 0x0       |
| [27:16]   | RW      | stream0_gb_csc_coef11 |csc coefficient 11                     | 0x0       |
| [15:12]  | -       | reserved                | Reserved                     | 0x0       |
| [11:0]    | RW      | stream0_gb_csc_coef10 |csc coefficient 10                     | 0x0       |

<br>

**STREAM0_MAIN_CTRL_CFG31** <a id="STREAM0_MAIN_CTRL_CFG31"></a><br>
**(description)** STREAM0_MAIN_CTRL_CFG31 the register of image osd conversion coefficients.
Offset Address: 0x368 Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [31:28]  | -       | reserved                | Reserved                     | 0x0       |
| [27:16]   | RW      | stream0_gb_osd_coef1 |osd coefficient 1                     | 0x0       |
| [15:12]  | -       | reserved                | Reserved                     | 0x0       |
| [11:0]    | RW      | stream0_gb_osd_coef0 |osd coefficient 0                     | 0x0       |

<br>

**STREAM0_MAIN_CTRL_CFG32** <a id="STREAM0_MAIN_CTRL_CFG32"></a><br>
**(description)** STREAM0_MAIN_CTRL_CFG32 the register of image osd conversion coefficients.
Offset Address: 0x36c Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [31:28]  | -       | reserved                | Reserved                     | 0x0       |
| [27:16]   | RW      | stream0_gb_osd_coef3 |osd coefficient 3                     | 0x0       |
| [15:12]  | -       | reserved                | Reserved                     | 0x0       |
| [11:0]    | RW      | stream0_gb_osd_coef2 |osd coefficient 2                     | 0x0       |

<br>

**STREAM0_MAIN_CTRL_CFG33** <a id="STREAM0_MAIN_CTRL_CFG33"></a><br>
**(description)** STREAM0_MAIN_CTRL_CFG33 the register of image osd conversion coefficients.
Offset Address: 0x370 Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [31:28]  | -       | reserved                | Reserved                     | 0x0       |
| [27:16]   | RW      | stream0_gb_osd_coef5 |osd coefficient 5                     | 0x0       |
| [15:12]  | -       | reserved                | Reserved                     | 0x0       |
| [11:0]    | RW      | stream0_gb_osd_coef4 |osd coefficient 4                     | 0x0       |

<br>

**STREAM0_MAIN_CTRL_CFG34** <a id="STREAM0_MAIN_CTRL_CFG34"></a><br>
**(description)** STREAM0_MAIN_CTRL_CFG34 the register of image osd conversion coefficients.
Offset Address: 0x374 Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [31:28]  | -       | reserved                | Reserved                     | 0x0       |
| [27:16]   | RW      | stream0_gb_osd_coef7 |osd coefficient 7                     | 0x0       |
| [15:12]  | -       | reserved                | Reserved                     | 0x0       |
| [11:0]    | RW      | stream0_gb_osd_coef6 |osd coefficient 6                     | 0x0       |

<br>

**STREAM0_MAIN_CTRL_CFG35** <a id="STREAM0_MAIN_CTRL_CFG35"></a><br>
**(description)** STREAM0_MAIN_CTRL_CFG35 the register of image osd conversion coefficients.
Offset Address: 0x378 Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [31:28]  | -       | reserved                | Reserved                     | 0x0       |
| [27:16]   | RW      | stream0_gb_osd_coef9 |osd coefficient 9                     | 0x0       |
| [15:12]  | -       | reserved                | Reserved                     | 0x0       |
| [11:0]    | RW      | stream0_gb_osd_coef8 |osd coefficient 8                     | 0x0       |

<br>

**STREAM0_MAIN_CTRL_CFG36** <a id="STREAM0_MAIN_CTRL_CFG36"></a><br>
**(description)** STREAM0_MAIN_CTRL_CFG36 the register of image osd conversion coefficients.
Offset Address: 0x37c Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [31:28]  | -       | reserved                | Reserved                     | 0x0       |
| [27:16]   | RW      | stream0_gb_osd_coef11 |osd coefficient 11                     | 0x0       |
| [15:12]  | -       | reserved                | Reserved                     | 0x0       |
| [11:0]    | RW      | stream0_gb_osd_coef10 |osd coefficient 10                     | 0x0       |

<br>

**STREAM0_MAIN_CTRL_CFG37** <a id="STREAM0_MAIN_CTRL_CFG37"></a><br>
**(description)** STREAM0_MAIN_CTRL_CFG37 The osd layer format of stream0_region0~stream0_region7.
Offset Address: 0x380~0x39c Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [31:0]  | RW       | gb_osd_format|  the format of the osd layer,0-argb8888; 1-argb4444; 2-argb1555; 3-xrgb8888; 4-xrgb4444; 5-xrgb1555; 6-bgra8888; 7-bgra4444; 8-bgra5551; 9-bgrx8888; 10-bgrx4444;11-bgrx5551 12-rgb888; 13-bgr888 ;14-rgb565; 15-bgr565; 16-seperate rgb                 | 0x0       |

<br>

**MAIN_CTRL_CFG31** <a id="MAIN_CTRL_CFG31"></a><br>
**(description)** MAIN_CTRL_CFG31 configuration register.
Offset Address: 0x3a0 Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [31:17]  | -       | reserved                | Reserved                     | 0x0       |
| [16]   | RW      | nonai_2d_intr_mask   |mask the interrupt signal enable| 0x0       |
| [15:10]    | RW      | gb_draw_border_num  | draw border number| 0x0       |
| [9:6]   | RW| gb_osd_region_num |osd region number| 0x0       |
| [5:4]   | RW| gb_nonai_2d_calc_mode |calculation mode 0-csc 1-osd 2-draw border 3-do osd first, then draw border| 0x0       |
| [3:2]   | RW| gb_nonai_2d_calc_stream_id |the currently calculated stream id| 0x0       |
| [1]   | RW      | gb_csc_matrix_en   | the CSC matrix enable| 0x0       |
| [0]   | RWSC    | gb_nonai_2d_calc_en   | nonai 2d computing enable| 0x0       |

<br>

**MAIN_CTRL_CFG32** <a id="MAIN_CTRL_CFG32"></a><br>
**(description)** MAIN_CTRL_CFG32 the number of watchdog timeout detection cycles.
Offset Address: 0x3a4 Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [31:0]  | RW       | nonai_2d_wcd_num|  The number of watchdog timeout detection cycles                | 0x0       |

<br>

**MAIN_CTRL_CFG33** <a id="MAIN_CTRL_CFG33"></a><br>
**(description)** MAIN_CTRL_CFG33 interrupt type.
Offset Address: 0x3a8 Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [31:16]  | RO       | nonai_2d_os_cnt| write bus outstanding counter                | 0x0       |
| [15:0]  | RO       | nonai_2d_intr_type|  interrupt type 0-normal interrupt 1-timeout interrupt 2-bus exception interrupt                | 0x0       |

<br>

**MAIN_CTRL_CFG34** <a id="MAIN_CTRL_CFG34"></a><br>
**(description)** MAIN_CTRL_CFG34 clear interrupt register.
Offset Address: 0x3ac Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [31:1]  | -       | reserved|  Reserved                | 0x0       |
| [0]  | WO       | nonai_2d_intr_clear|  clear interrupt register                | 0x0       |

<br>

**MAIN_CTRL_CFG35** <a id="MAIN_CTRL_CFG35"></a><br>
**(description)** MAIN_CTRL_CFG35 nonai 2d internal self-cleaning busy.
Offset Address: 0x3b0 Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [31:1]  | -       | reserved|  Reserved                | 0x0       |
| [0]  | RO       | nonai_2d_stop_busy|  nonai 2d internal self-cleaning busy |0x0       |

<br>

**MAIN_CTRL_CFG36** <a id="MAIN_CTRL_CFG36"></a><br>
**(description)** MAIN_CTRL_CFG36 debug register.
Offset Address: 0x3b4 Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [31:0]  | RO       | nonai_2d_debug0|  debug register                | 0x0       |

<br>

**MAIN_CTRL_CFG37** <a id="MAIN_CTRL_CFG37"></a><br>
**(description)** MAIN_CTRL_CFG37 debug register.
Offset Address: 0x3b8 Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [31:0]  | RO       | nonai_2d_debug1|  debug register                | 0x0       |

<br>

**MAIN_CTRL_CFG38** <a id="MAIN_CTRL_CFG38"></a><br>
**(description)** MAIN_CTRL_CFG38 debug register.
Offset Address: 0x3bc Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [31:0]  | RO       | nonai_2d_debug2|  debug register                | 0x0       |

<br>

**MAIN_CTRL_CFG39** <a id="MAIN_CTRL_CFG39"></a><br>
**(description)** MAIN_CTRL_CFG39 clock gating register.
Offset Address: 0x3bc Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [31:1]  | -       | reserved|  Reserved                | 0x0       |
| [0]  | RW       | nonai_2d_disable_cg|  disbale the inside clock gating                | 0x0       |

<br>

### 7.4.7 Interface Description

- The data interface is AXI master, which can read and write DDR at the same time
- The configuration interface is APB slave, which can issue configuration commands from the CPU
- The interrupt interface is a single-level signal. After the CPU receives the interrupt, it can query the current interrupt status of nonai2d by accessing the internal status register.
