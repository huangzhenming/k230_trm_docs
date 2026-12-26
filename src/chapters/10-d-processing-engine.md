# 10 3D Processing Engine

## 10.1 dpu

### 10.1.1 Overview

&emsp;&emsp;The DPU is mainly responsible for the depth calculation of 3D structured light, providing depth information for 3D face recognition. It reads the ISP-processed speckle image and infrared image from the DDR, and performs multi-step pipeline calculations under the control of the CPU, and finally outputs the calculated depth image/infrared image result to the DDR.
&emsp;&emsp;Among them, the calculations to be performed by the DPU include image quality detection (Img_check), local contrast normalization (LCN: Local_contrast_normalization), stereo matching (SAD: sum of absolute difference), post-processing (Post_process), three-image alignment (Align), disparity to depth (Disptodepth). Only the Img_check operator performs calculations independently, and the rest of the operators are executed in a pipeline, that is, the output result of the former operator is used as the input data of the latter operator.
&emsp;&emsp;The resolutions supported by the DPU are as follows:
&emsp;&emsp;1. The maximum resolution of the vertical image is 1920\*1080, and the maximum resolution of the horizontal image is 1080\*1440
&emsp;&emsp;2. Typical performance is 1280\*800@30fps, 1280\*1080@15fps, 1920\*1080@9fps

### 10.1.2 Block Diagram

[Figure 10-1-1](#Figure_10-1-1) DPU overall architecture diagram
<center>
<a id=Figure_10-1-1></a>

![](./pictures/others/DPU.PNG) </center>

### 10.1.3 Features

The DPU includes the following features:

- Both read and write AXI bus support crop
- Support standard axi-4 protocol, data bit width 64bit, address bit width 32bit, burst_length up to 16, read and write outstanding up to 8
- Support standard apb3.0 protocol, data bit width 32bit, address bit width 32bit
- Img_check: The precision of the input speckle image is int8, the precision of the output calculation result is int1, and it supports output after downsampling
- LCN: The precision of the input speckle image is int8, and the precision of the output calculation result is int12, which supports normalized calculation of the source image
- SAD: Input the normalized speckle image/reference image, the accuracy is int12, the output row and column parallax accuracy is int16, support Init_SAD single/double layer enable, support SAD double layer enable, and support the first layer input of Init_SAD/SAD is involved in the calculation after 1/2 downsampling
- Post_proc: The precision of the input column parallax is int16, the precision of the output calculation result is int1, supports Post_proc enable, and supports Post_proc inner mask denoising enable
- Align: The precision of input column parallax is int16, the precision of mask is int1, the precision of output depth/disparity map is int16, the precision of input/output infrared map is int8, supports height block processing parallax/infrared alignment, supports parallax/infrared Alignment enable, support Align inner parallax denoising enable, support parallax/infrared up and down sampling enable, support Disp2depth enable
- Support normal calculation end interrupt, timeout interrupt, instruction exception interrupt, configuration instruction overflow interrupt, AXI write response exception interrupt
- Support independent soft reset, interrupt clear operation

## 10.2 GDMA

### 10.2.1 Overview

&#8195; &#8195;GDMA (Graphic Direct Memory Access) controller is used for the transfer of graphic data and the rotation of images，it has the capability of high-speed data transmission without using the CPU, it supports data transfer within DDR or SRAM, or between DDR and SRAM.

### 10.2.2 Features

The GDMA has the following features:

- Provides one physical DMA channel
- The axi data width is 64-bit
- Supports configurable axi transaction outstanding numbers: the max outstanding number is 8
- Supports data transfer with the linked list
- Supports configurable weight-based channel priority arbitration
- Supports lowpower mode：each channel supports auto clock gate
- Supports image 90°, 180°, 270° rotation and 0° copy
- Supports image x-mirror, y-mirror, x-mirror + y-mirror
- Supports configurable image row stride
- The maximum image resolution supports 64Kx64K
- The data width of the image pixel supports 8/16/24/32bits
- Max Burst length can be set to 8 or 4 for non-24bit width pixel, and 12 for 24bit pixel
- Alignments:
  - The base address and stride of 8bit pixel both need 1byte alignment
  - The base address and stride of 16bit pixel both need 2byte alignment
  - The base address and stride of 32bit pixel both need 4byte alignment
  - The base address and stride of the 24bit pixel 0°copy mode both need 8byte alignment
  - The base address and stride of the 24bit pixel non-0° copy mode both need 24byte alignment, and the number of the pixels in a row must be the multiple of 8

### 10.2.3 Block Diagram

[Figure 10-2-1](#Figure_10-2-1) Gsdma Block Diagram
<center>
<a id=Figure_10-2-1></a>

![](./pictures/gdma/gsdma_block.png)</center>
&#8195; &#8195;The sdma and gdma share one dma architecture, names as gsdma.the gsdma has 1 master data transfer interface and 1 slave config interface, the master interface is axi4 and the slave interface is apb2.0. Both the sdma and gdma access to the master interface through the arbiter and they share the base address of the register space.

### 10.2.4 Functional Description

**channel priority arbitration**
&#8195; &#8195;since sdma and gdma are based on the gsdma architecture, they both follow the same arbitration mechanism.A weight-based channel arbitration mechanism is used here. The arbitration for reading/writing the master port are both implemented based on this method. The mechanism is described below
The GSDMA_WEIGTH register can be divided into eight 3-bit fields, and each field corresponds to an arbitration code. These eight arbitration codes are connected in series base on a circular manner, and a shift is performed each time an arbitration action is completed. Every 8 consecutive requests for arbitration actions constitute an arbitration cycle (there may be only one channel in a certain arbitration requesting to use the AXI master port, but this situation is still regarded as a valid arbitration action), and the current status is updated every time an arbitration action is completed.
The arbitration code has 5 values: 0, 1, 2, 3, 4.
When the arbitration code is '0', the channel priority is defined as: ch0 > ch1 > ch2 > ch3>gdma;
When the arbitration code is '1', the channel priority is defined as: ch1 > ch2 > ch3 > gdma>ch0;
When the arbitration code is '2', the channel priority is defined as: ch2 > ch3 >gdma> ch0 > ch1;
When the arbitration code is '3', the channel priority is defined as: ch3 >gdma> ch0 > ch1 > ch2;
When the arbitration code is '4', the channel priority is defined as: gdma > ch0 > ch1 > ch2 > ch3.
Assuming that the value of the GSDMA_WEIGTH register is configured as 0_1_2_4_4_4_3_0, these 8 values correspond to 8 arbitration actions. From this configuration value, it can be seen that channel 4 (gdma) has the largest weight, followed by channel 0, and finally channels 1, 2, and 3.
 **Linked List Transfer**
&#8195; &#8195;The GDMA linked list takes 24bytes as a node. The content of the linked list is placed in the memory space and The register GDMA_LLT_SADDR is used to specify the entry address of the starting linked list. The linked list address needs to be 8bytes aligned. When next_lli_addr is 0, the linked list ends.
The structure of the GDMA linked list is as follows:

<center>Table 10.2.1 gdma Linked List</center>

| Bits | Description | Remarks |
| :--- | -------- | ---- |
|1:0 |rotation mode                             |0: 0°<br>1: 90°<br>2: 180°<br>3: 270°|
|2 |x-mirror                             |1: enable|
|3 |y-mirror                             |1: enable|
|9:8 |data width of the image pixel              | 0：8bit<br>1:  16bit<br>2:  24bit<br>3:  32bit|
|18:16 |the identification of the image channel    | 0：graphic channel 0<br>1：graphic channel 1<br>2：graphic channel 2<br>3：graphic channel 3<br>4：graphic channel 4<br>5：graphic channel 5<br>6：graphic channel 6<br>7：graphic channel 7|
|29 |pause_enable                             |1: dma enters the pause state after the current node is completed|
|30 |Interrupt_enable                           | 1: generate the node interrupt after the current node is completed|
|63:32 |src_addr                             |source address|
|79:64 |width       |the number of pixels per line (row) in the current image|
|95:80 |height       |the number of pixels per column in the current image|
|111:96 |src_stride                             |the number of bytes between two lines of the source image|
|127:112| dst_stride                     |        the number of bytes between two lines of the destination image|
|159:128| dst_addr                     |        destination address|
|191:160| next_lli_addr                     |        0: means the last node|

**Pause and stop**
&#8195; &#8195;When the pause function is set in the linked list, dma enters the pause state after the current dma transfer is completed, and a pause interrupt will be issued. When the register gdma_resume is enabled, obtain the next linked list and continue the dma transmission.
When the stop function is enabled during dma transmission, the current transmission is canceled, but the ongoing bus transaction will be completed.After the stop function is enabled, the software needs to wait at least 1ms before starting a new transmission.

### 10.2.5 Working Mode

linked-list work mode

1. Read the register DMA_CH_EN make sure the gdma channel is available
2. Configure the register DMA_INT_STAT to clear the interrupt status of the gdma channel
3. Configure the linked list and write it into memory
4. Configure the physical address of the first linked list to register GDMA_LLT_SADDR
5. Configuration register DMA_WEIGHT, configure channel arbitration weight, make sure that DMA_CKG.bit0=1 when configuring this register
6. Configure the register GDMA_CTL to start the GDMA
7. Wait for the interrupt, according to the configuration, wait for the pull-up of the linked list node interrupt or DMA completion interrupt
8. After receiving the DMA interrupt, the DMA transfer ends
9. Clear the interrupt status and start the next transfer
10. After all transfers are completed, configure the register DMA_CH_EN to close the channel

### 10.2.6 Register Summary

The base address of the GDMA Register reference chapter 1
Table 10-2-2 GDMA registers

|Offset   |Register         |Description                              |
| ------- | --------------------------------------------- | --------------------------------------  |
|0x0      |[DMA_CH_EN](#click_me_jump_GDMA_CH_EN)         |dma enable register                      |
|0xc      |[DMA_CFG](#click_me_jump_GDMA_CFG)             |dma configure register                   |
|0x4      |[DMA_INT_MASK](#click_me_jump_GDMA_INT_MASK)   |dma interrupt mask register              |
|0x8      |[DMA_INT_STAT](#click_me_jump_GDMA_INT_STAT)   |dma interrupt status register            |
|0x10     |[GDMA_CTRL](#click_me_jump_GDMA_CTRL)          |gdma control register                    |
|0x14     |[GDMA_LLI_BASE](#click_me_jump_GDMA_LLI_BASE)  |gdma linked list base address register   |
|0x18     |[GDMA_CH0_CNT](#click_me_jump_GDMA_CH0_CNT)    |gdma graphic channel0 counter register   |
|0x1c     |[GDMA_CH1_CNT](#click_me_jump_GDMA_CH1_CNT)    |gdma graphic channel1 counter register   |
|0x20     |[GDMA_CH2_CNT](#click_me_jump_GDMA_CH2_CNT)    |gdma graphic channel2 counter register   |
|0x24     |[GDMA_CH3_CNT](#click_me_jump_GDMA_CH3_CNT)    |gdma graphic channel3 counter register   |
|0x28     |[GDMA_CH4_CNT](#click_me_jump_GDMA_CH4_CNT)    |gdma graphic channel4 counter register   |
|0x2c     |[GDMA_CH5_CNT](#click_me_jump_GDMA_CH5_CNT)    |gdma graphic channel5 counter register   |
|0x30     |[GDMA_CH6_CNT](#click_me_jump_GDMA_CH6_CNT)    |gdma graphic channel6 counter register   |
|0x34     |[GDMA_CH7_CNT](#click_me_jump_GDMA_CH7_CNT)    |gdma graphic channel7 counter register   |
|0x38     |[GDMA_CURRENT_LLT](#click_me_jump_GDMA_CURRENT_LLT)              |gdma current linked list address register              |
|0x48     |[DMA_WEIGHT](#click_me_jump_GDMA_WEIGHT)      |dma arbitration weight register           |

### 10.2.7 Register Description

 **DMA_CH_EN**
<a id="click_me_jump_GDMA_CH_EN"></a>
 DMA_CH_EN is a dma enable register
Offset Address:0x0，Total Reset Value:0x0000_0000

| Bits | Access   | Name | Description | Reset |
| :--- | ----- | --- | ------ | --- |
|4 |RW     |gdma_enable               |gdma channel enable<br>0x1: enable channel<br>0x0: close the channel    |0x0            |
|3:0 |RW     |chx_channel_enable        |sdma channel enable<br>bit0: channel 0<br>bit1: channel 1<br>bit2: channel 2<br>bit3: channel 3<br>0x1: enable channel<br>0x0: close the channel    |0x0            |

 **DMA_CFG**
<a id="click_me_jump_GDMA_CFG"></a>
DMA_CFG is a dma configure register
Offset Address:0xc，Total Reset Value:0x0000_07ff

| Bits  | Access    | Name                     | Description | Reset |
| :---  | --------  | ----                     | ----      | ---- |
|12 |RW     |gdma_burst_len4_en        |0b1: gdma burst length is 4<br>0b0: gdma burst length is 8    |0x0            |
|10:8 |RW     |gdma_max_outstanding      |Maximum outstanding transactions<br>0x0: maximum is 1<br>0x1: maximum is 2<br>0x2: maximum is 3<br>...<br>0x7: maximum is 8    |0x7            |
|7:0 |RW     |ckg_bypass                |bit0: 1 indicates gsdma read/write arbitration clock automatic gate bypass<br>bit1: 1 indicates gdma control module clock automatic gate bypass<br>bit2: 1 indicates sdma channel 0 automatic gate bypass<br>bit3: 1 indicates sdma channel 1 automatic gate bypass<br>bit4: 1 indicates sdma channel 2 automatic gate bypass<br>bit5: 1 indicates sdma channel 3 automatic gate bypass<br>bit6: 1 indicates gdma read channel automatic gate bypass<br>bit7: 1 indicates gdma write channel automatic gate bypass    |       0xff    |

 **DMA_INT_MASK**
<a id="click_me_jump_GDMA_INT_MASK"></a>
DMA_INT_MASK is a dma interrupt mask register
Offset Address:0x4，Total Reset Value:0x0000_0000

| Bits | Access   | Name | Description | Reset |
| ---- | -------- | ---- | ----------- | ----- |
|18 |RW     |gdma_tr_done_mask         |1: Mask the gdma transmission complete interrupt    |0x0            |
|17 |RW     |gdma_lli_item_int_mask    |1: Mask the gdma linked list node interrupt    |0x0            |
|16 |RW     |gdma_lli_pause_mask       |1: Mask the gdma pause interrupt    |0x0            |
|11:8 |RW     |chx_llt_pause_mask        |Mask the sdma pause interrupt<br>bit8: channel 0<br>bit9: channel 1<br>bit10: channel 2<br>bit11: channel 3    |0x0            |
|7:4 |RW     |chx_llt_item_int_mask     |Mask the sdma linked list node interrupt<br>bit4: channel 0<br>bit5: channel 1<br>bit6: channel 2<br>bit7: channel 3    |0x0            |
|3:0 |RW     |chx_tr_done_mask          |Mask the sdma transmission complete interrupt<br>bit0: channel 0<br>bit1: channel 1<br>bit2: channel 2<br>bit3: channel 3    |0x0            |

 **DMA_INT_STAT**
<a id="click_me_jump_GDMA_INT_STAT"></a>
DMA_INT_STAT is a dma interrupt status register
Offset Address:0x8，Total Reset Value:0x0000_0000

| Bits | Access   | Name | Description | Reset |
| ---- | -------- | ---- | ----------- | ----- |
|18 |W1C     |gdma_tr_done_int          |gdma transmission completed interrupt flag, write 1 to clear    |0x0            |
|17 |W1C     |gdma_lli_item_int         |gdma linked list node interrupt flag, write 1 to clear    |0x0            |
|16 |W1C     |gdma_lli_pause_int        |gdma pause interrupt flag, write 1 to clear    |0x0            |
|11:8 |W1C     |chx_llt_pause_int         |sdma pause interrupt flag, write 1 to clear<br>bit8: channel 0<br>bit9: channel 1<br>bit10: channel 2<br>bit11: channel 3    |0x0            |
|7:4 |W1C     |chx_llt_item_int          |sdma linked list node interrupt flag, write 1 to clear<br>bit4: channel 0<br>bit5: channel 1<br>bit6: channel 2<br>bit7: channel 3    |0x0            |
|3:0 |W1C     |chx_tr_done_int           |sdma transmission completed interrupt flag, write 1 to clear<br>bit0: channel 0<br>bit1: channel 1<br>bit2: channel 2<br>bit3: channel 3    |0x0            |

 **GDMA_CTRL**
<a id="click_me_jump_GDMA_CTRL"></a>
GDMA_CTRL is a gdma control  register
Offset Address:0x10,Total Reset Value:0x0000_0000

| Bits | Access   | Name | Description | Reset |
| ---- | -------- | ---- | ----------- | ----- |
|2 |WO1     |gdma_resume               |gdma resume after pause    |0x0            |
|1 |WO1     |gdma_stop                 |gdma stop working    |0x0            |
|0 |WO1     |gdma_start                |gdma start            |0x0            |

 **GDMA_LLI_BASE**
<a id="click_me_jump_GDMA_LLI_BASE"></a>
GDMA_LLI_BASE is a gdma linked list base address  register
Offset Address:0x14,Total Reset Value:0x0000_0000

| Bits | Access   | Name | Description | Reset |
| ---- | -------- | ---- | ----------- | ----- |
|31:0 |RW     |gdma_lli_base             |base address of the linked list    |0x0            |

 **GDMA_CH0_CNT**
<a id="click_me_jump_GDMA_CH0_CNT"></a>
GDMA_CH0_CNT is a gdma graphic channel0 counter  register
Offset Address:0x18,Total Reset Value:0x0000_0000

| Bits | Access   | Name | Description | Reset |
| ---- | -------- | ---- | ----------- | ----- |
|31:0 |W0C     |gdma_ch0_cnt              |The number of nodes that have been transferred which been identified as graphic channel 0    |0x0            |

 **GDMA_CH1_CNT**
<a id="click_me_jump_GDMA_CH1_CNT"></a>
GDMA_CH1_CNT is a gdma graphic channel1 counter  register
Offset Address:0x1c,Total Reset Value:0x0000_0000

| Bits | Access   | Name | Description | Reset |
| ---- | -------- | ---- | ----------- | ----- |
|31:0 |W0C     |gdma_ch1_cnt              |The number of nodes that have been transferred which been identified as graphic channel 1    |0x0            |

 **GDMA_CH2_CNT**
<a id="click_me_jump_GDMA_CH2_CNT"></a>
GDMA_CH2_CNT is a gdma graphic channel2 counter  register
Offset Address:0x20,Total Reset Value:0x0000_0000

| Bits | Access   | Name | Description | Reset |
| ---- | -------- | ---- | ----------- | ----- |
|31:0 |W0C     |gdma_ch2_cnt              |The number of nodes that have been transferred which been identified as graphic channel 2    |0x0            |

 **GDMA_CH3_CNT**
<a id="click_me_jump_GDMA_CH3_CNT"></a>
GDMA_CH3_CNT is a gdma graphic channel3 counter  register
Offset Address:0x24,Total Reset Value:0x0000_0000

| Bits | Access   | Name | Description | Reset |
| ---- | -------- | ---- | ----------- | ----- |
|31:0 |W0C     |gdma_ch3_cnt              |The number of nodes that have been transferred which been identified as graphic channel 3    |0x0            |

 **GDMA_CH4_CNT**
<a id="click_me_jump_GDMA_CH4_CNT"></a>
GDMA_CH4_CNT is a gdma graphic channel4 counter  register
Offset Address:0x28,Total Reset Value:0x0000_0000

| Bits | Access   | Name | Description | Reset |
| ---- | -------- | ---- | ----------- | ----- |
|31:0 |W0C     |gdma_ch4_cnt              |The number of nodes that have been transferred which been identified as graphic channel 4   |0x0            |

 **GDMA_CH5_CNT**
<a id="click_me_jump_GDMA_CH5_CNT"></a>
GDMA_CH5_CNT is a gdma graphic channel5 counter  register
Offset Address:0x2c,Total Reset Value:0x0000_0000

| Bits | Access   | Name | Description | Reset |
| ---- | -------- | ---- | ----------- | ----- |
|31:0 |W0C     |gdma_ch5_cnt              |The number of nodes that have been transferred which been identified as graphic channel 5    |0x0            |

 **GDMA_CH6_CNT**
<a id="click_me_jump_GDMA_CH6_CNT"></a>
GDMA_CH6_CNT is a gdma graphic channel6 counter  register
Offset Address:0x30, Total Reset Value:0x0000_0000

| Bits | Access   | Name | Description | Reset |
| ---- | -------- | ---- | ----------- | ----- |
|31:0 |W0C     |gdma_ch6_cnt              |The number of nodes that have been transferred which been identified as graphic channel 6    |0x0            |

 **GDMA_CH7_CNT**
<a id="click_me_jump_GDMA_CH7_CNT"></a>
GDMA_CH7_CNT is a gdma graphic channel7 counter  register
Offset Address:0x34,Total Reset Value:0x0000_0000

| Bits | Access   | Name | Description | Reset |
| ---- | -------- | ---- | ----------- | ----- |
|31:0 |W0C     |gdma_ch7_cnt              |The number of nodes that have been transferred which been identified as graphic channel 7    |0x0            |

 **GDMA_CURRENT_LLT**
<a id="click_me_jump_GDMA_CURRENT_LLT"></a>
GDMA_CURRENT_LLT is a gdma current linked list address  register
Offset Address:0x38, Total Reset Value:0x0000_0000

| Bits | Access   | Name | Description | Reset |
| ---- | -------- | ---- | ----------- | ----- |
|31:0 |RW     |gdma_current_linklist             |The linked list address of the current transaction, used for debug    |0x0            |

 **DMA_WEIGHT**
<a id="click_me_jump_GDMA_WEIGHT"></a>
DMA_WEIGHT is a dma arbitration weight register
Offset Address:0x48,Total Reset Value:0x0000_0000

| Bits | Access   | Name | Description | Reset |
| ---- | -------- | ---- | ----------- | ----- |
|23:0 |RW     |gsdma_weight              |Used to control the access priority weight of the DMA channels.<br>This register is divided into 8 fields, each field is 3-bit, and each 3-bit field can be used to set an arbitration code. This arbitration code is used to determine the priority of the DMA channel when requesting to use the master AXI port.<br>The arbitration code has 5 valid values: 0, 1, 2, 3, 4<br>0: ch0 > ch1 > ch2 > ch3   > gdma ;<br>1: ch1 > ch2 > ch3 > gdma  > ch0;<br>2: ch2 > ch3 > gdma  > ch0 > ch1;<br>3: ch3 > gdma > ch0 > ch1 > ch2;<br>4: gdma > ch0 > ch1 > ch2 > ch3  ;    |0x0            |
