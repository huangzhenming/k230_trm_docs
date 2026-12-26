# 16 FFT Engine

## 16.1 Overview

&#8195; &#8195;The FFT module is mainly used for hardware-accelerated FFT and IFFT calculations. The external interface is the standard axi4 slave interface and interrupt output. In order to save the number of NOC bus interfaces, FFT and ai_top multiplex the axi slave interface through the 1master to 2slave bridge.<br>
[Figure 16-1-1](#Figure_16-1-1) FFT block diagram
<a id=Figure_16-1-1></a>

![](./pictures/others/FFT.png)

## 16.2 Features

- Support maximum 4096 point fft, ifft calculation.
- ​Support int16 calculation accuracy, the real and imaginary parts of input and output are both in int16 format.
- Support the standard axi4 slave interface, which is used for parameter configuration and data transfer.
- The input supports RIRI...., RRRR.... (singal real part), RRRR...IIII... format arrangement, and the output supports RIRI...., RRRR...IIII... format arrangement.
- It adopts the calculation method of base 2-time decimation, and there is only one butterfly operator inside.
- A single clock domain design is adopted, and the bus clock is also used as the operation clock.
- The calculation time of 4096-point fft/ifft is controlled within 1ms, including the total overhead of data movement, calculation, and interrupt interaction.
- Support interrupt mask, original interrupt query.

## 16.3 Function Description

- 1 AXI4 Slave interface, the interface width is 128bit, and only the lower 64bit is used for register configuration and data transmission in FFT.
- FFT uses in-situ computing features internally, including 16KB storage for storing data input and output and intermediate calculation results.
- FFT内部支持64、128、256、512、1024、2048、4096点fft、ifft计算.
- Taking 500MHz as the internal processing clock to estimate, the 4096-point FFT calculation time is 0.2ms, considering the software configuration and SOC data transfer, the total time is less than 1ms.
- The internal FFT can be self-cleared after a single operation, and supports system soft reset.
- Including abnormal reading and writing, calculation timeout interrupt reporting function.
- Support the Debug function by reading the internal status register.
<br>

   **NOTE**
- Abnormal writing status includes multiple data sending, writing in non-writing data status, computing status update configuration register, etc.
- Abnormal read status includes multi-read data and non-read data status read.
- The timeout interrupt can be configured with a minimum timing value of 2.

## 16.4 Operating Mode
  >
  >**Typical Workflow**

  &emsp;&emsp;The CPU configures the configuration register with offset address 0x0 through the bus, and then configures the enable register with offset address 0x10. At this time, the FFT module is enabled. After the FFT module is enabled, dma starts to move the original calculation to the offset address 0x40. Data, the FFT module receives the original data from the master according to the configuration information, and writes it into the internal storage according to the reverse order rule. After all the data is received, it starts to calculate. The FFT will sequentially take out the corresponding data from the storage and send them to the butterfly algorithm. Sub, and write the calculation result back to the storage, so loop until the calculation is completed, after the calculation is completed, report an interrupt. DMA starts to read the calculation result from the offset address 0x40.

  >**Exception Handling Process**

  &emsp;&emsp;When an abnormal situation (mainly abnormal reading and writing and timeout interrupt) occurs and the fft module needs to be reset, the CPU first configures the 0x10 register and disables the FFT module. At this time, the FFT module stops receiving bus data and will not return data to the bus, and then the CPU soft Reset the DMA to ensure that the residual data is no longer transmitted, and then soft reset the FFT module to complete the entire reset process.
  > **Pattern Configuration Directory**

  &emsp;&emsp;FFT points, FFT mode, FFT input mode, FFT output mode, FFT interrupt mask, FFT offset enable, GATING enable, timeout configuration.
  [Register](#CONFIG_MODE_REG)

## 16.5 Register Summary

CHART 4-3-1 FFT Register List（base address：0x40_0800）

| Offset | Name | Description | Page  |
| ---- | -------- | ----------- | --- |
| 0x00 | CONFIG_MODE_REG                  | Mode Parameter Configuration Register                    | [Detail](#CONFIG_MODE_REG) |
| 0x10 | FFT_ENABLE_REG                   | FFT enable register       | [Detail](#FFT_ENABLE_REG)  |
| 0x20 | FFT_INTR_CLEAR_REG               | FFT Interrupt Clear Register                    | [Detail](#FFT_INTR_CLEAR_REG) |
| 0x30 | FFT_INTR_ORIG_REG                | FFT raw interrupt read register                 |  |
| 0x40 | FFT_INTER_DATA_REG               | FFT data access register                        |  |
| 0x50 | FFT_INTR_NUM_REG                 | FFT internal interrupt number register                   |[Detail](#FFT_INTR_NUM_REG)  |
| 0x60 | FFT_DEBUG_REG0                   | FFT internal DEBUG register 0                   |[Detail](#FFT_DEBUG_REG0)  |
| 0x70 | FFT_DEBUG_REG1                   | FFT internal DEBUG register 1                   |[Detail](#FFT_DEBUG_REG1)  |

## 16.6 Register Description

**CONFIG_MODE_REG** <a id="CONFIG_MODE_REG"></a><br><br>
**Mode Configuration Register** Indicates the relevant parameters of the FFT operation.

Offset Address: 0x400800 Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [2:0]      | RW      | FFT_POINT           | 0:64;&emsp;1:128;&emsp;2:256;&emsp;3:512&emsp;4:1024;&emsp;5:2048;&emsp;6:4096;&emsp;                     | 0x0       |
| [3]        | RW      | FFT_MODE            | 0x0:FFT<br>0x1:IFFT                     | 0x0       |
| [5:4]      | RW      | FFT_IN_MODE         | 0x0:RIRI....<br>0x1:RRRR....(pure real part)<br>0x2:RRRR....IIII....| 0x0       |
| [6]        | RW      | FFT_OUT_MODE        | 0x0:RIRI....<br>0x1:RRRR....IIII....                     | 0x0       |
| [7]        | RW      | FFT_INTR_MASK         | 0x0:no break mask<br>0x1:break mask                   | 0x0       |
| [6]        | RW      | FFT_OUT_MODE        | 0x0:RIRI....<br>0x1:RRRR....IIII....                     | 0x0       |
| [19：8]    | RW      | FFT_SHIFT_EN         | [11]Stage 12 right shift enable...[0]First stage right shift enable<br>In FFT/IFFT mode, FFT_SHIFT_EN is configured as 0x555 by default, which corresponds to binary0101_0101_0101;                   | 0x0       |
| [20]       | RW      | FFT_DISABLE_GATING   | 0x1:Unenable FFT CLOCK GATING                     | 0x0       |
| [31：21]   | -      | Reserved              | Reserved                   | 0x0       |
| [63:32]        | RW      | FFT_TH_TIMEOUT        | Indicates the FFT module calculation timeout threshold after FFT is enabled; writing 0 to this value means that there is no FFT timeout interrupt reporting function<br>The value configured when it is not 0. &emsp; 1/fc indicates the time threshold                    | 0x0       |
| [127：64]        | -      | Reserved        | Reserved                    | 0x0       |

<br>

**FFT_ENABLE_REG** <a id="FFT_ENABLE_REG"></a><br>
**FFT enable register**

Offset Address: 0x400810 Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [0]     | RW      | FFT_ENABLE                | 0x1:ENABLE FFT                     | 0x0       |
| [127：1] | -      | Reserved      | Reserved                     | 0x0       |

<br>

**FFT_INTR_CLEAR_REG**<a id="FFT_INTR_CLEAR_REG"></a>
**FFT Interrupt Clear Register**

Offset Address: 0x400820 Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [0]    | RW      | FFT_INTR_CLEAR     | 0x1:Clear FFT interrupt number     | 0x0       |
| [127:1]| -| Reserved | Reserved| 0x0|

<br>

**FFT_INTR_ORIG_REG**
**Raw interrupt register**

Offset Address: 0x400830 Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [0]    | RO      | FFT_INTR_ORIG           | Read FFT raw interrupt                       | 0x0       |

<br>

**FFT_INTER_DATA_REG**
**FFT data access register**

Offset Address: 0x400840 Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [63:0]    | RW      | FFT_INTER_DATA           | FFT input and output data                       | 0x0       |
| [127:64]| -| Reserved | Reserved| 0x0|

<br>

**FFT_INTR_NUM_REG**<a id="FFT_INTR_NUM_REG"></a>
**FFT internal interrupt number register** Record interrupts for CPU to read

Offset Address: 0x400850 Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [1:0]    | RO      | FFT_INTR_NUM        | Interrupt number register, 0 means normal interrupt, 1 means abnormal writing during calculation, 2 means abnormal reading during calculation, 3 means fft operation timeout  | 0x0       |
| [127:2]| -| Reserved | Reserved| 0x0|

<br>

**FFT_DEBUG_REG0**<a id="FFT_DEBUG_REG0"></a>
**DEBUG registers**

Offset Address: 0x400860 Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [1:0]   | RO   |i_fft_state                | FFT internal state machine state  |   0x0|
| [14:2]   | RO   |rx_wr_cnt                  | FFT internal receive data counter   |   0x0|
| [19:15]   | RO   |rx_data_buffer_size_real   | FFT internally receives the data count in the data buffer  |   0x0|
| [24:20]   | RO   |tx_data_buffer_byte_size_real| Data count in FFT send data buffer |   0x0|
| [27:25]   | RO   |wt_data_buffer_size_real   | FFT writes data buffer data count to storage  |   0x0|
| [30:28]   | RO   |rd_data_buffer_size_real   | FFT reads the data count in the data buffer from the storage  |   0x0|
| [33:31]   | RO   |rd_tf_buffer_size_real     | FFT reads the data count in the twiddle factor buffer  |   0x0|
| [37:34]   | RO   |stage_cnt_tf               | Twiddle factor stage counter  |   0x0|
| [41:38]   | RO   |stage_cnt_wt               | stage flag when writing to storage  |   0x0|
| [45:42]   | RO   |stage_cnt_rd               | stage flag when reading storage  |   0x0|
| [56:46]   | RO   |butter_cnt_tf              | Twiddle Factor Butterfly Counter  |   0x0|
| [63:57]   | RO   |butter_cnt_wt              | Butterfly counter (lower 8 bits) when writing to storage  |   0x0|
| [127:64]| -      | Reserved               | Reserved| 0x0|

<br>

**FFT_DEBUG_REG1**<a id="FFT_DEBUG_REG1"></a>
**DEBUG Registers**

Offset Address: 0x400870 Total Reset Value: 0x0

| Bits | Access | Name | Description | Reset  |
| ---- | ------ | ---- | ----------- | ------ |
| [3:0]   | RO   |butter_cnt_wt              | Butterfly counter when writing storage (high 4bit)     |   0x0|
| [14:4]   | RO   |butter_cnt_rd              | Butterfly counter when reading store |   0x0|
| [26:15]   | RO   |tx_rd_cnt                  | Counter to read data output from storage  |   0x0|
| [38:27]   | RO   |tx_send_cnt                | Send data counter to the bus  |   0x0|
| [47：39]   | RO   |wreq_waddr              | FFT module input write request [0], write address [8:1]    |   0x0|
| [56:48]   | RO   |rreq_raddr              | FFT module input read request [0], read address [8:1]  |   0x0|
| [127:57]| -      | Reserved               | Reserved| 0x0|

<br>
