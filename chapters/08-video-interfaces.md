# 8 Video Interfaces

## 8.1 VI

### 8.1.1 Overview

&#8195; &#8195; VI(video input) receives the sensor data over the MIPI interface, and transfers the sensor data to ISP. It also supports the light source control and some data processing.

### 8.1.2 Block diagram

[Figure 8-1-1](#Figure_8-1-1) VI block diagram
<a id=Figure_8-1-1></a>

![](./pictures/picture/isp/20221207-160457.jpeg)

### 8.1.3 Function description

#### 8.1.3.1 Features

- Compatible with Synopsys MIPI RX DPHY and CSI-2 host controller, max up to three 2lane sensors or one 4lane sensor and one 2lane sensor.
- Support sensor slave mode
- Support flash trigger mode which support both follow-strobe mode and pwm mode.
- Support 3D sensor and can separate the IR data and speckle data to different DVP interface.
- Support timestamp.
- Support Sony DOL HDR sensor identification code.
- Support hardware discard frame.
- 8/10/12/16 Bit Bayer RAW.

#### 8.1.3.2 MIPI transmission

&#8195; &#8195; VI supports up to three sensors. It may be three 2lane sensors or one 4lane sensor and one 2lane sensor.
For the three 2lane sensors scenario, the diagram is shown as Figure 8-2.<br>
![](./pictures/picture/isp/2lane.jpeg)

Figure 8-2 three 2lane sensors input

For the one 4lane sensor and one 2lane sensor, the diagram is shown as Figure 8-3.<br>
![](./pictures/picture/isp/4lane.jpg)

Figure 8-3 one 4lane sensor + one 2lane sensor input

If the sensor is 3D sensor, it can only be connected to MIPI Rxdphy1.

#### 8.1.3.3 Slave mode

&#8195; &#8195; VI supports sensor dual-slave mode. Both sensors work in slave mode and VI provide the clock, vsync and hsync signals to sensors to control the synchronization of the two sensors. The diagram is shown as Figure 8-4.
![](./pictures/picture/isp/slave%20mode.jpeg)

Figure 8-4 slave sensor mode

#### 8.1.3.4 Flash trigger mode

&#8195; &#8195; VI supports the illuminant control of the 3D sensor. It supports the follow-strobe mode and strobe-based pwm mode.

- follow strobe mode for 3D sensor
VI detect the strobe signals of 3D sensor and provide the flash_trigger_0 and flash_trigger_1 signals. The delay between the strobe signal and flash_trigger_0/1 signal doesn't exceed 1us. Also, the strobe detection supports deglitch. The timing is shown as Figure 8-5.<br>
![](./pictures/picture/isp/follow_strobe.jpeg)
Figure 8-5 follow strobe mode for 3D sensor

- strobe-based pwm mode for 3D sensor
In order to increase the flexibility of strobe, VI support strobe-based pwm mode. When the strobe signal is detected, VI generate the flash_trigger_0 signal via counter configured by software. And then generate the flash_trigger_1 signal according to the delay counter configured by software. In this mode, there is no need to follow the strobe signal except for the first one. The timing is shown as Figure 8-6.<br>
![](./pictures/picture/isp/follow_pwm.jpeg)
Figure 8-6 strobe-based pwm mode for 3D sensor

VI also support the flash trigger for non 3D sensor. It supports the follow-strobe mode and strobe-based pwm mode and normal pwm mode.

- follow strobe mode for non 3D sensor
It is the same as follow strobe mode for 3D sensor except that only flash_trigger_0 is active.
- strobe-based pwm mode for non 3D sensor
It is the same as strobe-based pwm mode for 3D sensor except that only flash_trigger_0 is active.
- normal pwm mode<br>

![](./pictures/picture/isp/pwm.jpeg)
Figure 8-7 pwm mode

#### 8.1.3.5 IR data and speckle data seperator

VI support to seperate the IR data and speckle data to different dvp interface based on the frame interrupt.<br>
![](./pictures/picture/isp/flash_trig.jpeg)

Figure 8-8 IR and speckle date sperator

#### 8.1.3.6 Timestamp

VI support the hardware timestamp of each frame which can be used to determine and synchronize the image from different cameras, as well as the subsequent video encoding.

When VI receive a frame of the image, the timestamp mechanism is triggered by the frame interrupt, and SYSCTRL capture the current STC value and write it to the captured STC value register. When the VI timestamp function is enabled, it automatically works after each frame of the image without the need for software to participate.

#### 8.1.3.7 Sony HDR process

&#8195; &#8195; Some Sony DOL HDR sensors are different from the normal HDR sensors whose virtual channel for different exposure times are different. Since CSI only supports virtual channel mechanism, frame/line data with different virtual channel can be output through different pixel streams. But the Sony DOL HDR sensor can only be distinguished by the identification code. In order to support these sperial Sony DOL HDR sensors, VI supports to parse the  identification code to distinguish which kind of exposed frame data the current packet is.

#### 8.1.3.8 Hardware discard frame

&#8195; &#8195; VI supports flexible frame extraction schemes. Several frames can be dropped every few frames, so as to achieve the purpose of flexible frame rate conversion. There is no additional bandwidth increase compared to ISP discarding frames or software discarding frames.

### 8.1.4 Interface description

| Pins | I/O | Description |
| -- | --- | --- |
| rext_0 | IO | 200 ohm External termination resistor|
|rext_1 |IO |200 ohm External termination resistor.|
|atb_0 |IO |Analog test bus pin|
|atb_0 |IO |Analog test bus pin|
|Clkn_0 |IO |Negative D-PHY Differential Clock Line for phy0|
|Clkp_0 |IO |Positive D-PHY Differential Clock Line for phy0|
|Datan0_0 |IO |Negative D-PHY Differential Data Line 0 for phy0|
|Datap0_0 |IO |Positive D-PHY Differential Data Line 0 for phy0|
|Datan1_0  |IO | Negative D-PHY Differential Data Line 1 for phy0|
|Datap1_0 |IO |Positive D-PHY Differential Data Line 1 for phy0|
|Clkn_1 |IO |Negative D-PHY Differential Clock Line for phy1|
|Clkp_1 |IO |Positive D-PHY Differential Clock Line for phy1|
|Datan0_1 |IO | Negative D-PHY Differential Data Line 0 for phy1|
|Datap0_1 |IO |Positive D-PHY Differential Data Line 0 for phy1|
|Datan1_1  |IO |Negative D-PHY Differential Data Line 1 for phy1|
|Datap1_1 |IO |Positive D-PHY Differential Data Line 1 for phy2|
|Clkn_2 |IO |Negative D-PHY Differential Clock Line for phy2|
|Clkp_2 |IO |Positive D-PHY Differential Clock Line for phy2|
|Datan0_2 |   IO |Negative D-PHY Differential Data Line 0 for phy2|
|Datap0_2 |IO |Positive D-PHY Differential Data Line 0 for phy2|
|Datan1_2  |  IO |Negative D-PHY Differential Data Line 1 for phy2|
|Datap1_2 |IO |Positive D-PHY Differential Data Line 1 for phy2|
|sensor_strobe | I | sensor strobe signal|
|flash_trigger_0 | O | flash trigger 0 signal|
|flash_trigger_1 | O | flash trigger 1 signal|
|sensor0_vsync | O | vsync for sensor 0|
|sensor0_hsync | O | hsync for sensor 0|
|sensor1_vsync | O | vsync for sensor 1|
|sensor1_hsync | O | hsync for sensor 1|

### 8.1.5 Register summary

| offset address | register | description|
| --- | -- | --|
|0x0000 | [RXDPHY0_CFG0](#jump50_RXDPHY0_CFG0) | configuration register 0 for rxdphy0|
|0x0004 | [RXDPHY0_CFG1](#jump51_RXDPHY0_CFG1) | configuration register 1 for rxdphy0|
|0x0008 | [RXDPHY1_CFG0](#jump52_RXDPHY1_CFG0) | configuration register 0 for rxdphy1|
|0x000c | [RXDPHY1_CFG1](#jump53_RXDPHY1_CFG1) | configuration register 1 for rxdphy1|
|0x0010 | [RXDPHY2_CFG0](#jump54_RXDPHY2_CFG0) | configuration register 0 for rxdphy2|
|0x0014 | [RXDPHY2_CFG1](#jump55_RXDPHY2_CFG1) | configuration register 1 for rxdphy2|
|0x0018 | [CSI_CFG](#jump56_CSI_CFG) | configuration register for csi|
|0x001C | [CSI_STA](#jump57_CSI_STA) | status register for csi|
|0x0020 | [ISP_CFG](#jump58_ISP_CFG) | configuration register for isp|
|0x0024 | [SLA_MODE_CFG](#jump59_SLA_MODE_CFG) | slave mode configuration register|
|0x0028 | [SEN0_VS_CFG](#jump60_SEN0_VS_CFG) | vsync cycles for sensor0|
|0x002C | [SEN0_HS_CFG](#jump61_SEN0_HS_CFG) | hsync cycles for sensor0|
|0x0030 | [SEN1_VS_CFG](#jump62_SEN1_VS_CFG) | vsync cycles for sensor1|
|0x0034 | [SEN1_HS_CFG](#jump63_SEN1_HS_CFG) | hsync cycles for sensor1|
|0x0038 | [SEN0_VS_HIGH](#jump64_SEN0_VS_HIGH) | vsync high cycles for sensor0|
|0x003C | [SEN0_HS_HIGH](#jump65_SEN0_HS_HIGH) | hsync high cycles for sensor0|
|0x0040 | [SEN1_VS_HIGH](#jump66_SEN1_VS_HIGH) | vsync high cycles for sensor1|
|0x0044 | [SEN1_VS_HIGH](#jump67_SEN1_HS_HIGH) | vsync high cycles for sensor1|
|0x0048 | [LIGHT_CTL](#jump68_LIGHT_CTL) | light control register|
|0x004C | [FLASH_TRIGGER_0_CFG_0](#jump69_FLASH_TRIGGER_0_CFG_0) | flash trigger0 inacvite level|
|0x0050 | [FLASH_TRIGGER_0_CFG_1](#jump70_FLASH_TRIGGER_0_CFG_1) | flash trigger0 acvite level|
|0x0054 | [FLASH_TRIGGER_1_CFG_0](#jump71_FLASH_TRIGGER_1_CFG_0) | flash trigger1 inacvite level|
|0x0058 | [FLASH_TRIGGER_1_CFG_1](#jump72_FLASH_TRIGGER_1_CFG_1) | flash trigger1 acvite level|
|0x005C | [FLASH_TRIGGER_CFG](#jump73_FLASH_TRIGGER_CFG) | flash trigger configuration register|
|0x0060 | [IMG_CTL](#jump74_IMG_CTL) | dvp select register|
|0x0064 | [CAP_STC_VI_CFG](#jump75_CAP_STC_VI_CFG) | timestamp register|
|0x0068 | [VI_INTR_SET](#jump76_VI_INTR_SET) | vi interrupt set register|
|0x006C | [VI_INTR_CLR](#jump77_VI_INTR_CLR) | vi interrupt clear register|
|0x0070 | [VI_INTR_MASK](#jump78_VI_INTR_MASK) | vi interrupt mask register|
|0x0074 | [VI_INTR_STATUS](#jump79_VI_INTR_STATUS) | vi interrupt status register|
|0x0078 | [VI_IPI_POL_CFG](#jump80_VI_IPI_POL_CFG) | ipi polority register|
|0x007C | [VI_CSI0_DIS_FRAME_M](#jump81_VI_CSI0_DIS_FRAME_M) | discard frame register 0 for csi0|
|0x0080 | [VI_CSI0_DIS_FRAME_N](#jump82_VI_CSI0_DIS_FRAME_N) | discard frame register 1 for csi0|
|0x0084 | [VI_CSI1_DIS_FRAME_M](#jump83_VI_CSI1_DIS_FRAME_M) | discard frame register 0 for csi1|
|0x0088 | [VI_CSI1_DIS_FRAME_N](#jump84_VI_CSI1_DIS_FRAME_N) | discard frame register 1 for csi1|
|0x008C | [VI_CSI2_DIS_FRAME_M](#jump85_VI_CSI2_DIS_FRAME_M) | discard frame register 0 for csi2|
|0x0090 | [VI_CSI2_DIS_FRAME_N](#jump86_VI_CSI2_DIS_FRAME_N) | discard frame register 1 for csi2|
|0x0094 | [VI_DIS_FRAME_EN](#jump87_VI_DIS_FRAME_EN) | discard frame enable register|
|0x0098 | [VI_SONY_CONFIG](#jump88_VI_SONY_CONFIG) | configuration regitser for sony dol sensor|
|0x009C | [VI_PHY_STA_CLR](#jump89_VI_PHY_STA_CLR) | phy status clear register|
|0x00A0 | [FLASH_TRIGGER_CFG_1](#jump90_FLASH_TRIGGER_CFG_1) | flash trigger configuration register 1|
|0x00A4 | [VI_SONY_CONFIG_1](#jump91_VI_SONY_CONFIG_1) | configuration regitser 1 for sony dol sensor|
|0x00A0 | [VI_SONY_CONFIG_2](#jump92_VI_SONY_CONFIG_2) | configuration regitser 2 for sony dol sensor|
|0x00AC | [VI_HDR](#jump93_VI_HDR) | hdr mode|
|0x00B0 | [VI_PHY_ENABLECLK](#jump94_VI_PHY_ENABLECLK) | enableclk register for phy|

### 8.1.6 Register description

<span id = "jump50_RXDPHY0_CFG0">Name=RXDPHY0_CFG0,offset=0x0 </span>

| bits | Access Mode | Name | Description | Reset Value |
| ---- | ----------- | ---- | ----------- | ----------- |
| 31:25 | RW | hsfreqrange_0 | "High-speed Frequency Range Selection See Operating Frequency Range selection and default values. This signal should be set with the D-PHY in power-down and must not change during operation." | 0x0 |
| 24 | RW | forcetxstopmode_0_0 | "Force Lane Module into Transmit Mode and Generate Stop State. This signal allows the protocol layer to force a bi-directional lane module into transmit mode and Stop state following an error indication (for example, Expired Timeout). When this signal is high and datalane0 direction is low, the lane module immediately transitions into transmit mode and the module state machine is forced into the Stop state." | 0x0 |
| 23 | RW | forcerxmode_1_0 | "Force Lane Module into Receive Mode/Wait for Stop State for lane 1 This signal allows the protocol layer to initialize a lane module or force a bi-directional lane module into receive mode. This signal is used to solve a contention situation. When this signal is high, the lane module immediately transitions into receive control mode and waits for a Stop state to appear on the Lane interconnect" | 0x0 |
| 22 | RW | forcerxmode_0_0 | "Force Lane Module into Receive Mode/Wait for Stop State for lane 0 This signal allows the protocol layer to initialize a lane module or force a bi-directional lane module into receive mode. This signal is used to solve a contention situation. When this signal is high, the lane module immediately transitions into receive control mode and waits for a Stop state to appear on the Lane interconnect" | 0x0 |
| 21 | RO | errsyncesc_1_0 | "Receiver Synchronization Observed for lane 1. This signal indicates that the lane module has seen an appropriate synchronization event. In a typical high-speed transmission rxsynchs_n is high for one cycle of rxbyteclkhs at the beginning of a high-speed transmission when rxactivehs_n is first asserted" | 0x0 |
| 20 | RO | errsyncesc_0_0 | "Receiver Synchronization Observed for lane 0 This signal indicates that the lane module has seen an appropriate synchronization event. In a typical high-speed transmission rxsynchs_n is high for one cycle of rxbyteclkhs at the beginning of a high-speed transmission when rxactivehs_n is first asserted" | 0x0 |
| 19 | RO | errcontrol_1_0 | "Control Error for lane 1 This signal is asserted when an incorrect line state sequence is detected. For example, if a turnaround request or Escape mode request is immediately followed by a Stop state instead of the required Bridge state, this signal is asserted and remains high until the line returns to Stop state" | 0x0 |
| 18 | RO | errcontrol_0_0 | "Control Error for lane 0 This signal is asserted when an incorrect line state sequence is detected. For example, if a turnaround request or Escape mode request is immediately followed by a Stop state instead of the required Bridge state, this signal is asserted and remains high until the line returns to Stop state" | 0x0 |
| 17 | RO | errcontentionlp1_0_0 | "LP1 Contention Error This signal is asserted when a lane module functioning as TX, while its base direction is RX detects a contention situation on a line while trying to drive the line high" | 0x0 |
| 16 | RO | errcontentionlp0_0_0 | "LP0 Contention Error This signal is asserted when a lane module functioning as TX, while its base direction is RX detects a contention situation on a line while trying to drive the line low" | 0x0 |
| 15 | RO | direction_0_0 | "Transmit/Receive Direction This signal is used to indicate the current direction of the lane interconnect. When direction is low, the lane interconnect is in transmit mode. When direction is high, the lane interconnect is in receive mode." | 0x0 |
| 14:8 | RO | cont_data_0 | "Each pin of this output bus is used to verify the continuity from the chips pin all the way to the PHYs analog ports (package, bonding, die, among others). cont_data output signals should be ignored when cont_en is deasserted (PHY not set for IO Continuity Test mode).cont_data[0]: rext cont_data[1]: clkn cont_data[2]: clkp cont_data[3]: datan0 cont_data[4]: datap0 cont_data[5]: datan1 cont_data[6]: datap1 This signal can be overridden through D-PHY test control registers." | 0x0 |
| 7 | RW | cont_en_0 | "This signal places the macro in IO continuity test mode. All other interface signals should be placed in their default values." | 0x0 |
| 6:1 | RW | cfgclkfreqrange_0 | "System clock frequency configuration preset. Should be set according to the following equation: cfgclkfreqrange[5:0] = round[(Fcfg_clk(MHz)-17)*4]" | 0x0 |
| 0 | RW | basedir_0_0 | "Configures the Base Direction for Lane basedir_0 = 1: Configures lane as RX upon startup of the PHY basedir_0 = 0: Configures lane as TX" | 0x1 |

<span id = "jump51_RXDPHY0_CFG1">Name=RXDPHY0_CFG1,offset=0x4 </span>

| bits | Access Mode | Name | Description | Reset Value |
| ---- | ----------- | ---- | ----------- | ----------- |
| 14  | RO | ulpsactivenot_0_0_inv |  | 0x0 |
| 13 | RO | ulpsactivenot_1_0_inv |  | 0x0 |
| 12 | RO | ulpsactivenotclk_0_inv |  | 0x0 |
| 11:8 | RO | rxtriggeresc_1_0 | "Escape Mode Receive Trigger 0-3 This signal indicates that a trigger event has been received in the lane interconnect. The asserted rxtriggeresc_n signal remains active until a Stop state is detected on the lane interconnect. rxtriggeresc_n[0] corresponds to Reset-Trigger. rxtriggeresc_n[1] corresponds to Unknown-3 Trigger. rxtriggeresc_n[2] corresponds to Unknown-4 Trigger. rxtriggeresc_n[3] corresponds to Unknown-5 Trigger." | 0x0 |
| 7:4 | RO | rxtriggeresc_0_0 | "Escape Mode Receive Trigger 0-3 This signal indicates that a trigger event has been received in the lane interconnect. The asserted rxtriggeresc_n signal remains active until a Stop state is detected on the lane interconnect. rxtriggeresc_n[0] corresponds to Reset-Trigger. rxtriggeresc_n[1] corresponds to Unknown-3 Trigger. rxtriggeresc_n[2] corresponds to Unknown-4 Trigger. rxtriggeresc_n[3] corresponds to Unknown-5 Trigger." | 0x0 |
| 3 | RO | rxsynchs_1_0 | "Receiver Synchronization Observed for lane 1 This signal indicates that the lane module has seen an appropriate synchronization event. In a typical high-speed transmission rxsynchs_n is high for one cycle of rxbyteclkhs at the beginning of a high-speed transmission when rxactivehs_n is first asserted" | 0x0 |
| 2 | RO | rxsynchs_0_0 | "Receiver Synchronization Observed for lane 0 This signal indicates that the lane module has seen an appropriate synchronization event. In a typical high-speed transmission rxsynchs_n is high for one cycle of rxbyteclkhs at the beginning of a high-speed transmission when rxactivehs_n is first asserted" | 0x0 |
| 1 | RO | rxactivehs_1_0 | "High-Speed Reception Active for lane 1 This signal indicates that the lane module is actively receiving a high speed data transmission from the lane interconnect." | 0x0 |
| 0 | RO | rxactivehs_0_0 | "High-Speed Reception Active for lane 0 This signal indicates that the lane module is actively receiving a high speed data transmission from the lane interconnect." | 0x0 |

<span id = "jump52_RXDPHY1_CFG0">Name=RXDPHY1_CFG0,offset=0x8 </span>

| bits | Access Mode | Name | Description | Reset Value |
| ---- | ----------- | ---- | ----------- | ----------- |
| 31:25 | RW | hsfreqrange_1 | "High-speed Frequency Range Selection See Operating Frequency Range selection and default values. Thissignal should be set with the D-PHY in power-down and must not change during operation." | 0x0 |
| 24 | RW | forcetxstopmode_0_1 | "Force Lane Module into Transmit Mode and Generate Stop State This signal allows the protocol layer to force a bi-directional lane module into transmit mode and Stop state following an error indication (for example, Expired Timeout). When this signal is high and datalane0 direction is low, the lane module immediately transitions into transmit mode and the module state machine is forced into the Stop state." | 0x0 |
| 23 | RW | forcerxmode_1_1 | "Force Lane Module into Receive Mode/Wait for Stop State for lane 1 This signal allows the protocol layer to initialize a lane module or force a bi-directional lane module into receive mode. This signal is used to solve a contention situation. When this signal is high, the lane module immediately transitions into receive control mode and waits for a Stop state to appear on the Lane interconnect" | 0x0 |
| 22 | RW | forcerxmode_0_1 | "Force Lane Module into Receive Mode/Wait for Stop State for lane 0 This signal allows the protocol layer to initialize a lane module or force a bi-directional lane module into receive mode. This signal is used to solve a contention situation. When this signal is high, the lane module immediately transitions into receive control mode and waits for a Stop state to appear on the Lane interconnect" | 0x0 |
| 21 | RO | errsyncesc_1_1 | "Receiver Synchronization Observed for lane 1 This signal indicates that the lane module has seen an appropriate synchronization event. In a typical high-speed transmission rxsynchs_n is high for one cycle of rxbyteclkhs at the beginning of a high-speed transmission when rxactivehs_n is first asserted" | 0x0 |
| 20 | RO | errsyncesc_0_1 | "Receiver Synchronization Observed for lane 0 This signal indicates that the lane module has seen an appropriate synchronization event. In a typical high-speed transmission rxsynchs_n is high for one cycle of rxbyteclkhs at the beginning of a high-speed transmission when rxactivehs_n is first asserted" | 0x0 |
| 19 | RO | errcontrol_1_1 | "Control Error for lane 1 This signal is asserted when an incorrect line state sequence is detected. For example, if a turnaround request or Escape mode request is immediately followed by a Stop state instead of the required Bridge state, this signal is asserted and remains high until the line returns to Stop state" | 0x0 |
| 18 | RO | errcontrol_0_1 | "Control Error for lane 0 This signal is asserted when an incorrect line state sequence is detected. For example, if a turnaround request or Escape mode request is immediately followed by a Stop state instead of the required Bridge state, this signal is asserted and remains high until the line returns to Stop state" | 0x0 |
| 17 | RO | errcontentionlp1_0_1 | "LP1 Contention Error This signal is asserted when a lane module functioning as TX, while its base direction is RX detects a contention situation on a line while trying to drive the line high" | 0x0 |
| 16 | RO | errcontentionlp0_0_1 | "LP0 Contention Error This signal is asserted when a lane module functioning as TX, while its base direction is RX detects a contention situation on a line while trying to drive the line low" | 0x0 |
| 15 | RO | direction_0_1 | "Transmit/Receive Direction This signal is used to indicate the current direction of the lane interconnect. When direction is low, the lane interconnect is in transmit mode. When direction is high, the lane interconnect is in receive mode." | 0x0 |
| 14:8 | RO | cont_data_1 | "Each pin of this output bus is used to verify the continuity from the chips pin all the way to the PHYs analog ports (package, bonding, die, among others). cont_data output signals should be ignored when cont_en is deasserted (PHY not set for IO Continuity Test mode). cont_data[0]: rext cont_data[1]: clkn cont_data[2]: clkp cont_data[3]: datan0 cont_data[4]: datap0 cont_data[5]: datan1 cont_data[6]: datap1 This signal can be overridden through D-PHY test control registers." | 0x0 |
| 7 | RW | cont_en_1 | "This signal places the macro in IO continuity test mode. All other interface signals should be placed in their default values." | 0x0 |
| 6:1 | RW | cfgclkfreqrange_1 | "System clock frequency configuration preset. Should be set according to the following equation: cfgclkfreqrange[5:0] = round[(Fcfg_clk(MHz)-17)*4]" | 0x0 |
| 0 | RW | basedir_0_1 | "Configures the Base Direction for Lane basedir_0 = 1: Configures lane as RX upon startup of the PHY basedir_0 = 0: Configures lane as TX" | 0x1 |

<span id = "jump53_RXDPHY1_CFG1">Name=RXDPHY1_CFG1,offset=0xc </span>

| bits | Access Mode | Name | Description | Reset Value |
| ---- | ----------- | ---- | ----------- | ----------- |
| 14  | RO | ulpsactivenot_0_1_inv |  | 0x0 |
| 13 | RO | ulpsactivenot_1_1_inv |  | 0x0 |
| 12 | RO | ulpsactivenotclk_1_inv |  | 0x0 |
| 11:8 | RO | rxtriggeresc_1_1 | "Escape Mode Receive Trigger 0-3 This signal indicates that a trigger event has been received in the lane interconnect. The asserted rxtriggeresc_n signal remains active until a Stop state is detected on the lane interconnect. rxtriggeresc_n[0] corresponds to Reset-Trigger. rxtriggeresc_n[1] corresponds to Unknown-3 Trigger. rxtriggeresc_n[2] corresponds to Unknown-4 Trigger. rxtriggeresc_n[3] corresponds to Unknown-5 Trigger." | 0x0 |
| 7:4 | RO | rxtriggeresc_0_1 | "Escape Mode Receive Trigger 0-3 This signal indicates that a trigger event has been received in the lane interconnect. The asserted rxtriggeresc_n signal remains active until a Stop state is detected on the lane interconnect.rxtriggeresc_n[0] corresponds to Reset-Trigger.rxtriggeresc_n[1] corresponds to Unknown-3 Trigger.rxtriggeresc_n[2] corresponds to Unknown-4 Trigger.rxtriggeresc_n[3] corresponds to Unknown-5 Trigger." | 0x0 |
| 3 | RO | rxsynchs_1_1 | "Receiver Synchronization Observed for lane 1 This signal indicates that the lane module has seen an appropriate synchronization event. In a typical high-speed transmission rxsynchs_n is high for one cycle of rxbyteclkhs at the beginning of a high-speed transmission when rxactivehs_n is first asserted" | 0x0 |
| 2 | RO | rxsynchs_0_1 | "Receiver Synchronization Observed for lane 0 This signal indicates that the lane module has seen an appropriate synchronization event. In a typical high-speed transmission rxsynchs_n is high for one cycle of rxbyteclkhs at the beginning of a high-speed transmission when rxactivehs_n is first asserted" | 0x0 |
| 1 | RO | rxactivehs_1_1 | "High-Speed Reception Active for lane 1 This signal indicates that the lane module is actively receiving a high speed data transmission from the lane interconnect." | 0x0 |
| 0 | RO | rxactivehs_0_1 | "High-Speed Reception Active for lane 0 This signal indicates that the lane module is actively receiving a high speed data transmission from the lane interconnect." | 0x0 |

<span id = "jump54_RXDPHY2_CFG0">Name=RXDPHY2_CFG0,offset=0x10 </span>

| bits | Access Mode | Name | Description | Reset Value |
| ---- | ----------- | ---- | ----------- | ----------- |
| 31:25 | RW | hsfreqrange_2 | "High-speed Frequency Range Selection See Operating Frequency Range selection and default values. This signal should be set with the D-PHY in power-down and must not change during operation." | 0x0 |
| 24 | RW | forcetxstopmode_0_2 | "Force Lane Module into Transmit Mode and Generate Stop State This signal allows the protocol layer to force a bi-directional lane module into transmit mode and Stop state following an error indication (for example, Expired Timeout). When this signal is high and datalane0 direction is low, the lane module immediately transitions into transmit mode and the module state machine is forced into the Stop state." | 0x0 |
| 23 | RW | forcerxmode_1_2 | "Force Lane Module into Receive Mode/Wait for Stop State for lane 1 This signal allows the protocol layer to initialize a lane module or force a bi-directional lane module into receive mode. This signal is used to solve a contention situation. When this signal is high, the lane module immediately transitions into receive control mode and waits for a Stop state to appear on the Lane interconnect" | 0x0 |
| 22 | RW | forcerxmode_0_2 | "Force Lane Module into Receive Mode/Wait for Stop State for lane 0 This signal allows the protocol layer to initialize a lane module or force a bi-directional lane module into receive mode. This signal is used to solve a contention situation. When this signal is high, the lane module immediately transitions into receive control mode and waits for a Stop state to appear on the Lane interconnect" | 0x0 |
| 21 | RO | errsyncesc_1_2 | "Receiver Synchronization Observed for lane 1 This signal indicates that the lane module has seen an appropriate synchronization event. In a typical high-speed transmission rxsynchs_n is high for one cycle of rxbyteclkhs at the beginning of a high-speed transmission when rxactivehs_n is first asserted" | 0x0 |
| 20 | RO | errsyncesc_0_2 | "Receiver Synchronization Observed for lane 0 This signal indicates that the lane module has seen an appropriate synchronization event. In a typical high-speed transmission rxsynchs_n is high for one cycle of rxbyteclkhs at the beginning of a high-speed transmission when rxactivehs_n is first asserted" | 0x0 |
| 19 | RO | errcontrol_1_2 | "Control Error for lane 1 This signal is asserted when an incorrect line state sequence is detected. For example, if a turnaround request or Escape mode request is immediately followed by a Stop state instead of the required Bridge state, this signal is asserted and remains high until the line returns to Stop state" | 0x0 |
| 18 | RO | errcontrol_0_2 | "Control Error for lane 0 This signal is asserted when an incorrect line state sequence is detected. For example, if a turnaround request or Escape mode request is immediately followed by a Stop state instead of the required Bridge state, this signal is asserted and remains high until the line returns to Stop state" | 0x0 |
| 17 | RO | errcontentionlp1_0_2 | "LP1 Contention Error This signal is asserted when a lane module functioning as TX, while its base direction is RX detects a contention situation on a line while trying to drive the line high" | 0x0 |
| 16 | RO | errcontentionlp0_0_2 | "LP0 Contention Error This signal is asserted when a lane module functioning as TX, while its base direction is RX detects a contention situation on a line while trying to drive the line low" | 0x0 |
| 15 | RO | direction_0_2 | "Transmit/Receive Direction This signal is used to indicate the current direction of the lane interconnect. When direction is low, the lane interconnect is in transmit mode. When direction is high, the lane interconnect is in receive mode." | 0x0 |
| 14:8 | RO | cont_data_2 | "Each pin of this output bus is used to verify the continuity from the chips pin all the way to the PHYs analog ports (package, bonding, die, among others). cont_data output signals should be ignored when cont_en is deasserted (PHY not set for IO Continuity Test mode). cont_data[0]: rext cont_data[1]: clkn cont_data[2]: clkp cont_data[3]: datan0 cont_data[4]: datap0 cont_data[5]: datan1 cont_data[6]: datap1 This signal can be overridden through D-PHY test control registers." | 0x0 |
| 7 | RW | cont_en_2 | "This signal places the macro in IO continuity test mode. All other interface signals should be placed in their default values." | 0x0 |
| 6:1 | RW | cfgclkfreqrange_2 | "System clock frequency configuration preset. Should be set according to the following equation: cfgclkfreqrange[5:0] = round[(Fcfg_clk(MHz)-17)*4]" | 0x0 |
| 0 | RW | basedir_0_2 | "Configures the Base Direction for Lane basedir_0 = 1: Configures lane as RX upon startup of the PHY basedir_0 = 0: Configures lane as TX" | 0x1 |

<span id = "jump55_RXDPHY2_CFG1">Name=RXDPHY2_CFG1,offset=0x14 </span>

| bits | Access Mode | Name | Description | Reset Value |
| ---- | ----------- | ---- | ----------- | ----------- |
| 14  | RO | ulpsactivenot_0_2_inv |  | 0x0 |
| 13 | RO | ulpsactivenot_1_2_inv |  | 0x0 |
| 12 | RO | ulpsactivenotclk_2_inv |  | 0x0 |
| 11:8 | RO | rxtriggeresc_1_2 | "Escape Mode Receive Trigger 0-3 This signal indicates that a trigger event has been received in the lane interconnect. The asserted rxtriggeresc_n signal remains active until a Stop state is detected on the lane interconnect. rxtriggeresc_n[0] corresponds to Reset-Trigger. rxtriggeresc_n[1] corresponds to Unknown-3 Trigger. rxtriggeresc_n[2] corresponds to Unknown-4 Trigger. rxtriggeresc_n[3] corresponds to Unknown-5 Trigger." | 0x0 |
| 7:4 | RO | rxtriggeresc_0_2 | "Escape Mode Receive Trigger 0-3 This signal indicates that a trigger event has been received in the lane interconnect. The asserted rxtriggeresc_n signal remains active until a Stop state is detected on the lane interconnect. rxtriggeresc_n[0] corresponds to Reset-Trigger. rxtriggeresc_n[1] corresponds to Unknown-3 Trigger. rxtriggeresc_n[2] corresponds to Unknown-4 Trigger. rxtriggeresc_n[3] corresponds to Unknown-5 Trigger." | 0x0 |
| 3 | RO | rxsynchs_1_2 | "Receiver Synchronization Observed for lane 1 This signal indicates that the lane module has seen an appropriate synchronization event. In a typical high-speed transmission rxsynchs_n is high for one cycle of rxbyteclkhs at the beginning of a high-speed transmission when rxactivehs_n is first asserted" | 0x0 |
| 2 | RO | rxsynchs_0_2 | "Receiver Synchronization Observed for lane 0 This signal indicates that the lane module has seen an appropriate synchronization event. In a typical high-speed transmission rxsynchs_n is high for one cycle of rxbyteclkhs at the beginning of a high-speed transmission when rxactivehs_n is first asserted" | 0x0 |
| 1 | RO | rxactivehs_1_2 | "High-Speed Reception Active for lane 1 This signal indicates that the lane module is actively receiving a high speed data transmission from the lane interconnect." | 0x0 |
| 0 | RO | rxactivehs_0_2 | "High-Speed Reception Active for lane 0 This signal indicates that the lane module is actively receiving a high speed data transmission from the lane interconnect." | 0x0 |

<span id = "jump56_CSI_CFG">Name=CSI_CFG,offset=0x18 </span>

| bits | Access Mode | Name | Description | Reset Value |
| ---- | ----------- | ---- | ----------- | ----------- |
| 11 | RW | phy_shutdown_sel | reserved | 0x0 |
| 10 | RW | phy_test_sel | 0: test for phy0    1:test for phy1 | 0x0 |
| 9 | RW | lane_num | 1:2lane 0:4lane | 0x1 |
| 8 | RW | ipi_halt_3if_2 | IPI2 ipi halt for phy2  | 0x0 |
| 7 | RW | ipi_halt_2if_2 | IPI1 ipi halt for phy2  | 0x0 |
| 6 | RW | ipi_halt_2  | IPI0 ipi halt for phy2  | 0x0 |
| 5 | RW | ipi_halt_3if_1 | IPI2 ipi halt for phy1  | 0x0 |
| 4 | RW | ipi_halt_2if_1 | IPI1 ipi halt for phy1  | 0x0 |
| 3 | RW | ipi_halt_1 | IPI0 ipi halt for phy1  | 0x0 |
| 2 | RW | ipi_halt_3if_0 | IPI2 ipi halt for phy0  | 0x0 |
| 1 | RW | ipi_halt_2if_0 | IPI1 ipi halt for phy0  | 0x0 |
| 0 | RW | ipi_halt_0 | IPI0 ipi halt for phy0  | 0x0 |

<span id = "jump57_CSI_STA">Name=CSI_STA,offset=0x1c </span>

| bits | Access Mode | Name | Description | Reset Value |
| ---- | ----------- | ---- | ----------- | ----------- |
| 8 | RO | ipi_embedded_3if_2 | IPI2 is outputting embedded non-image data for phy2  | 0x0 |
| 7 | RO | ipi_embedded_2if_2 | IPI1 is outputting embedded non-image data for phy2  | 0x0 |
| 6 | RO | ipi_embedded_2 | IPI0 is outputting embedded non-image data for phy2  | 0x0 |
| 5 | RO | ipi_embedded_3if_1 | IPI2 is outputting embedded non-image data for phy1  | 0x0 |
| 4 | RO | ipi_embedded_2if_1 | IPI1 is outputting embedded non-image data for phy1  | 0x0 |
| 3 | RO | ipi_embedded_1 | IPI0 is outputting embedded non-image data for phy1  | 0x0 |
| 2 | RO | ipi_embedded_3if_0 | IPI2 is outputting embedded non-image data for phy0  | 0x0 |
| 1 | RO | ipi_embedded_2if_0 | IPI1 is outputting embedded non-image data for phy0  | 0x0 |
| 0 | RO | ipi_embedded_0 | IPI0 is outputting embedded non-image data for phy0  | 0x0 |

<span id = "jump58_ISP_CFG">Name=ISP_CFG,offset=0x20 </span>

| bits | Access Mode | Name | Description | Reset Value |
| ---- | ----------- | ---- | ----------- | ----------- |
| 0 | RW | disable_isp | disable isp output  | 0x0 |

<span id = "jump59_SLA_MODE_CFG">Name=SLA_MODE_CFG,offset=0x24 </span>

| bits | Access Mode | Name | Description | Reset Value |
| ---- | ----------- | ---- | ----------- | ----------- |
| 31:20 | RW | Sensor1_HS_DLY | Sensor 1 HS delay  | 0x0 |
| 19 | RW | Sensor1_HS_INV | "Sensor 1 HS polarity 0:high 1:low" | 0x0 |
| 18 | RW | Sensor1_VS_INV | "Sensor 1 VS polarity 0:high 1:low" | 0x0 |
| 17 | RW | Sensor1_HS_EN | "Sensor 1 HS enable 0:disable  1:enable" | 0x0 |
| 16 | RW | Sensor1_VS_EN | "Sensor 1 VS enable 0:disable 1:enable" | 0x0 |
| 15:4 | RW | Sensor0_HS_DLY | Sensor 0 HS delay | 0x0 |
| 3 | RW | Sensor0_HS_INV | "Sensor 0 HS polarity 0:high 1:low" | 0x0 |
| 2 | RW | Sensor0_VS_INV | "Sensor 0 VS plarity 0:high 1:low" | 0x0 |
| 1 | RW | Sensor0_HS_EN | "Sensor 0 HS enable 0:disable 1:enable" | 0x0 |
| 0 | RW | Sensor0_VS_EN | "Sensor 0 VS enable 0:disable 1:enable" | 0x0 |

<span id = "jump60_SEN0_VS_CFG">Name=SEN0_VS_CFG,offset=0x28 </span>

| bits | Access Mode | Name | Description | Reset Value |
| ---- | ----------- | ---- | ----------- | ----------- |
| 31:0 | RW | sensor_0_vs_cycle | VS cycles | 0x0 |

<span id = "jump61_SEN0_HS_CFG">Name=SEN0_HS_CFG,offset=0x2c </span>

| bits | Access Mode | Name | Description | Reset Value |
| ---- | ----------- | ---- | ----------- | ----------- |
| 31:0 | RW | sensor_0_hs_cycle | HS cycles | 0x0 |

<span id = "jump62_SEN1_VS_CFG">Name=SEN1_VS_CFG,offset=0x30 </span>

| bits | Access Mode | Name | Description | Reset Value |
| ---- | ----------- | ---- | ----------- | ----------- |
| 31:0 | RW | sensor_1_vs_cycle | VS cycles | 0x0 |

<span id = "jump63_SEN1_HS_CFG">Name=SEN1_HS_CFG,offset=0x34 </span>

| bits | Access Mode | Name | Description | Reset Value |
| ---- | ----------- | ---- | ----------- | ----------- |
| 31:0 | RW | sensor_1_hs_cycle | HS cycles | 0x0 |

<span id = "jump64_SEN0_VS_HIGH">Name=SEN0_VS_HIGH,offset=0x38 </span>

| bits | Access Mode | Name | Description | Reset Value |
| ---- | ----------- | ---- | ----------- | ----------- |
| 31:0 | RW | sensor_0_vs_high | VS high | 0x0 |

<span id = "jump65_SEN0_HS_HIGH">Name=SEN0_HS_HIGH,offset=0x3c </span>

| bits | Access Mode | Name | Description | Reset Value |
| ---- | ----------- | ---- | ----------- | ----------- |
| 31:0 | RW | sensor_0_hs_high | HS high | 0x0 |

<span id = "jump66_SEN1_VS_HIGH">Name=SEN1_VS_HIGH,offset=0x40 </span>

| bits | Access Mode | Name | Description | Reset Value |
| ---- | ----------- | ---- | ----------- | ----------- |
| 31:0 | RW | sensor_1_vs_high | VS high | 0x0 |

<span id = "jump67_SEN1_HS_HIGH">Name=SEN1_HS_HIGH,offset=0x44 </span>

| bits | Access Mode | Name | Description | Reset Value |
| ---- | ----------- | ---- | ----------- | ----------- |
| 31:0 | RW | sensor_1_hs_high | HS high | 0x0 |

<span id = "jump68_LIGHT_CTL">Name=LIGHT_CTL,offset=0x48 </span>

| bits | Access Mode | Name | Description | Reset Value |
| ---- | ----------- | ---- | ----------- | ----------- |
| 31 | RW | ctl_en | "0:disable 3D struct 1:enable" | 0x0 |
| 30 | RW | strobe_inv | "0: strobe high active 1: strobe low active" | 0x0 |
| 29 | RW | flash_trigger_0_inv | "0: strobe high active 1:strobe low active" | 0x0 |
| 28 | RW | flash_trigger_1_inv | "0:strobe high active 1:strobe low active" | 0x0 |
| 27:16 | RW | clk_div | clock div | 0x0 |
| 15:0 | RW | glitch_filter | 0  default disable glitch filter | 0x0 |

<span id = "jump69_FLASH_TRIGGER_0_CFG_0">Name=FLASH_TRIGGER_0_CFG_0,offset=0x4C </span>

| bits | Access Mode | Name | Description | Reset Value |
| ---- | ----------- | ---- | ----------- | ----------- |
| 31:0 | RW | flash_trigger_0_cfg_0 | flash trigger 0 active level time default: low level | 0x0 |

<span id = "jump70_FLASH_TRIGGER_0_CFG_1">Name=FLASH_TRIGGER_0_CFG_1,offset=0x50 </span>

| bits | Access Mode | Name | Description | Reset Value |
| ---- | ----------- | ---- | ----------- | ----------- |
| 31:0 | RW | flash_trigger_0_cfg_1 | flash trigger 0 inactive level time default: high level | 0x0 |

<span id = "jump71_FLASH_TRIGGER_1_CFG_0">Name=FLASH_TRIGGER_1_CFG_0,offset=0x54 </span>

| bits | Access Mode | Name | Description | Reset Value |
| ---- | ----------- | ---- | ----------- | ----------- |
| 31:0 | RW | flash_trigger_1_cfg_0 | flash trigger 1 active level time default: low level | 0x0 |

<span id = "jump72_FLASH_TRIGGER_1_CFG_1">Name=FLASH_TRIGGER_1_CFG_1,offset=0x58 </span>

| bits | Access Mode | Name | Description | Reset Value |
| ---- | ----------- | ---- | ----------- | ----------- |
| 31:0 | RW | flash_trigger_1_cfg_1 | flash trigger 1 inactive level time default: high level | 0x0 |

<span id = "jump73_FLASH_TRIGGER_CFG">Name=FLASH_TRIGGER_CFG,offset=0x5c </span>

| bits | Access Mode | Name | Description | Reset Value |
| ---- | ----------- | ---- | ----------- | ----------- |
| 31:4 | RW | flash_trigger1_delay | flash trigger1 delay  | 0x0 |
| 3 | RW | flash_trigger_1_en | Flash trigger_1 enable | 0x0 |
| 2 | RW | flash_trigger_0_en | Flash trigger_0 enable | 0x0 |
| 1:0 | RW | flash_trigger_mode | 00: follow strobe mode;     01: strobe-based pwm mode      10: pwm mode | 0x0 |

<span id = "jump74_IMG_CTL">Name=IMG_CTL,offset=0x60 </span>

| bits | Access Mode | Name | Description | Reset Value |
| ---- | ----------- | ---- | ----------- | ----------- |
| 9 | RW | first_frame | "0: first frame is Flash_Trigger_0 1: first frame is Flash_Trigger_1" | 0x0 |
| 8:6 | RW | dvp3_sel | "000:CS00  001:CSI1 010:CSI1 flash trigger0 011:CSI1 flash trigger1   100: CSI2" | 0x4 |
| 5:3 | RW | dvp2_sel | "000:CS00  001:CSI1 010:CSI1 flash trigger0 011:CSI1 flash trigger1   100: CSI2" | 0x1 |
| 2:0 | RW | dvp1_sel | "000:CS00  001:CSI1 010:CSI1 flash trigger0 011:CSI1 flash trigger1   100: CSI2" | 0x0 |

<span id = "jump75_CAP_STC_VI_CFG">Name=CAP_STC_VI_CFG,offset=0x64 </span>

| bits | Access Mode | Name | Description | Reset Value |
| ---- | ----------- | ---- | ----------- | ----------- |
| 8 | RW | cap_stc_csi2_clr | cap_stc_csi2_clr | 0x0 |
| 7 | RW | cap_stc_csi2_set | cap_stc_csi2_set | 0x0 |
| 6 | RW | cap_stc_csi2_en | cap_stc_csi2_en | 0x0 |
| 5 | RW | cap_stc_csi1_clr | cap_stc_csi1_clr | 0x0 |
| 4 | RW | cap_stc_csi1_set | cap_stc_csi1_set | 0x0 |
| 3 | RW | cap_stc_csi1_en | cap_stc_csi1_en | 0x0 |
| 2 | RW | cap_stc_csi0_clr | cap_stc_csi0_clr | 0x0 |
| 1 | RW | cap_stc_csi0_set | cap_stc_csi0_set | 0x0 |
| 0 | RW | cap_stc_csi0_en | cap_stc_csi0_en | 0x0 |

<span id = "jump76_VI_INTR_SET">Name=VI_INTR_SET,offset=0x68 </span>

| bits | Access Mode | Name | Description | Reset Value |
| ---- | ----------- | ---- | ----------- | ----------- |
| 6 | RW | flash_tri1_strobe_miss_intr_set | flash_tri1_strobe_miss_intr_set | 0x0 |
| 5 | RW | flash_tri0_strobe_miss_intr_set | flash_tri0_strobe_miss_intr_set | 0x0 |
| 4 | RW | flash_tri1_frame_miss_intr_set | flash_tri1_frame_miss_intr_set | 0x0 |
| 3 | RW | flash_tri0_frame_miss_intr_set | flash_tri0_frame_miss_intr_set | 0x0 |
| 2 | RW | flash_trigger1_intr_set  | flash_trigger1_intr_set  | 0x0 |
| 1 | RW | flash_trigger0_intr_set  | flash_trigger0_intr_set  | 0x0 |
| 0 | RW | strobe_intr_set | strobe_intr_set | 0x0 |

<span id = "jump77_VI_INTR_CLR">Name=VI_INTR_CLR,offset=0x6C </span>

| bits | Access Mode | Name | Description | Reset Value |
| ---- | ----------- | ---- | ----------- | ----------- |
| 8 | RW | flash_tri1_vsync_cnt_clr | flash_tri1_vsync_cnt_clr | 0x0 |
| 7 | RW | flash_tri0_vsync_cnt_clr | flash_tri0_vsync_cnt_clr | 0x0 |
| 6 | RW | flash_tri1_strobe_miss_intr_clr | flash_tri1_strobe_miss_intr_clr | 0x0 |
| 5 | RW | flash_tri0_strobe_miss_intr_clr | flash_tri0_strobe_miss_intr_clr | 0x0 |
| 4 | RW | flash_tri1_frame_miss_intr_clr | flash_tri1_frame_miss_intr_clr | 0x0 |
| 3 | RW | flash_tri0_frame_miss_intr_clr | flash_tri0_frame_miss_intr_clr | 0x0 |
| 2 | RW | flash_trigger1_intr_clr | flash_trigger1_intr_clr | 0x0 |
| 1 | RW | flash_trigger0_intr_clr | flash_trigger0_intr_clr | 0x0 |
| 0 | RW | strobe_intr_clr | strobe_intr_clr | 0x0 |

<span id = "jump78_VI_INTR_MASK">Name=VI_INTR_MASK,offset=0x70 </span>

| bits | Access Mode | Name | Description | Reset Value |
| ---- | ----------- | ---- | ----------- | ----------- |
| 6 | RW | flash_tri1_strobe_miss_intr_mask | flash_tri1_strobe_miss_intr_mask | 0x0 |
| 5 | RW | flash_tri0_strobe_miss_intr_mask | flash_tri0_strobe_miss_intr_mask | 0x0 |
| 4 | RW | flash_tri1_frame_miss_intr_mask | flash_tri1_frame_miss_intr_mask | 0x0 |
| 3 | RW | flash_tri0_frame_miss_intr_mask | flash_tri0_frame_miss_intr_mask | 0x0 |
| 2 | RW | flash_trigger1_intr_mask | flash_trigger1_intr_mask | 0x0 |
| 1 | RW | flash_trigger0_intr_mask | flash_trigger0_intr_mask | 0x0 |
| 0 | RW | strobe_intr_mask | strobe_intr_mask | 0x0 |

<span id = "jump79_VI_INTR_STATUS">Name=VI_INTR_STATUS,offset=0x74 </span>

| bits | Access Mode | Name | Description | Reset Value |
| ---- | ----------- | ---- | ----------- | ----------- |
| 6 | RO | flash_tri1_strobe_miss_intr_sta | flash_tri1_strobe_miss_intr_sta | 0x0 |
| 5 | RO | flash_tri0_strobe_miss_intr_sta | flash_tri0_strobe_miss_intr_sta | 0x0 |
| 4 | RO | flash_tri1_frame_miss_intr_sta | flash_tri1_frame_miss_intr_sta | 0x0 |
| 3 | RO | flash_tri0_frame_miss_intr_sta | flash_tri0_frame_miss_intr_sta | 0x0 |
| 2 | RO | flash_trigger1_intr_sta | flash_trigger1_intr_sta | 0x0 |
| 1 | RO | flash_trigger0_intr_sta | flash_trigger0_intr_sta | 0x0 |
| 0 | RO | strobe_intr_sta | strobe_intr_sta | 0x0 |

<span id = "jump80_VI_IPI_POL_CFG">Name=VI_IPI_POL_CFG,offset=0x78 </span>

| bits | Access Mode | Name | Description | Reset Value |
| ---- | ----------- | ---- | ----------- | ----------- |
| 5 | RW | ipi_hsync_csi2_pol | 0: high             1: low  | 0x0 |
| 4 | RW | ipi_vsync_csi2_pol | 0: pos edge      1: neg edge | 0x0 |
| 3 | RW | ipi_hsync_csi1_pol | 0: high             1: low  | 0x0 |
| 2 | RW | ipi_vsync_csi1_pol | 0: pos edge      1: neg edge | 0x0 |
| 1 | RW | ipi_hsync_csi0_pol | 0: high             1: low  | 0x0 |
| 0 | RW | ipi_vsync_csi0_pol | 0: pos edge      1: neg edge | 0x0 |

<span id = "jump81_VI_CSI0_DIS_FRAME_M">Name=VI_CSI0_DIS_FRAME_M,offset=0x7c </span>

| bits | Access Mode | Name | Description | Reset Value |
| ---- | ----------- | ---- | ----------- | ----------- |
| 31：0 | RW | discard_frame_csi0_m |  | 0x0 |

<span id = "jump82_VI_CSI0_DIS_FRAME_N">Name=VI_CSI0_DIS_FRAME_N,offset=0x80 </span>

| bits | Access Mode | Name | Description | Reset Value |
| ---- | ----------- | ---- | ----------- | ----------- |
| 31：0 | RW | discard_frame_csi0_n |  | 0x0 |

<span id = "jump83_VI_CSI1_DIS_FRAME_M">Name=VI_CSI1_DIS_FRAME_M,offset=0x84 </span>

| bits | Access Mode | Name | Description | Reset Value |
| ---- | ----------- | ---- | ----------- | ----------- |
| 31：0 | RW | discard_frame_csi1_m |  | 0x0 |

<span id = "jump84_VI_CSI1_DIS_FRAME_N">Name=VI_CSI1_DIS_FRAME_N,offset=0x88 </span>

| bits | Access Mode | Name | Description | Reset Value |
| ---- | ----------- | ---- | ----------- | ----------- |
| 31：0 | RW | discard_frame_csi1_n |  | 0x0 |

<span id = "jump85_VI_CSI2_DIS_FRAME_M">Name=VI_CSI2_DIS_FRAME_M,offset=0x8c </span>

| bits | Access Mode | Name | Description | Reset Value |
| ---- | ----------- | ---- | ----------- | ----------- |
| 31：0 | RW | discard_frame_csi2_m |  | 0x0 |

<span id = "jump86_VI_CSI2_DIS_FRAME_N">Name=VI_CSI2_DIS_FRAME_N,offset=0x90 </span>

| bits | Access Mode | Name | Description | Reset Value |
| ---- | ----------- | ---- | ----------- | ----------- |
| 31：0 | RW | discard_frame_csi2_n |  | 0x0 |

<span id = "jump87_VI_DIS_FRAME_EN">Name=VI_DIS_FRAME_EN,offset=0x94 </span>

| bits | Access Mode | Name | Description | Reset Value |
| ---- | ----------- | ---- | ----------- | ----------- |
| 2 | RW | discard_frame_csi2_en |  | 0x0 |
| 1 | RW | discard_frame_csi1_en |  | 0x0 |
| 0 | RW | discard_frame_csi0_en |  | 0x0 |

<span id = "jump88_VI_SONY_CONFIG">Name=VI_SONY_CONFIG,offset=0x98 </span>

| bits | Access Mode | Name | Description | Reset Value |
| ---- | ----------- | ---- | ----------- | ----------- |
| 18 | RW | sony_wdr_334_mode_en | Sony 334-series hdr sensor enable | 0x0 |
| 17 | RW | sony_format_2 | reserved | 0x0 |
| 16 | RW | sony_format_1 | reserved | 0x0 |
| 15 | RW | sony_format_0 | 1: RAW10  0:RAW12 | 0x0 |
| 14:11 | RW | sony_wdr_mode_2 |  | 0x0 |
| 10:7 | RW | sony_wdr_mode_1 |  | 0x0 |
| 6:3 | RW | sony_wdr_mode_0 |  | 0x0 |
| 2 | RW | sony_wdr_mode_en_2 |  | 0x0 |
| 1 | RW | sony_wdr_mode_en_1 |  | 0x0 |
| 0 | RW | sony_wdr_mode_en_0 |  | 0x0 |

<span id = "jump89_VI_PHY_STA_CLR">Name=VI_PHY_STA_CLR,offset=0x9C </span>

| bits | Access Mode | Name | Description | Reset Value |
| ---- | ----------- | ---- | ----------- | ----------- |
| 2 | RW | sta_phy2_clr | clr phy2 err sta | 0x0 |
| 1 | RW | sta_phy1_clr | clr phy1 err sta | 0x0 |
| 0 | RW | sta_phy0_clr | clr phy0 err sta | 0x0 |

<span id = "jump90_FLASH_TRIGGER_CFG_1">Name=FLASH_TRIGGER_CFG_1,offset=0xa0 </span>

| bits | Access Mode | Name | Description | Reset Value |
| ---- | ----------- | ---- | ----------- | ----------- |
| 1 | RW | flash_tri_sel | flash trigger sel for non-3D sensor; 0: sensor0  1:sensor1 | 0x0 |
| 0 | RW | normal_stb_en | flash trigger enable for non-3D sensor | 0x0 |

<span id = "jump91_VI_SONY_CONFIG_1">Name=VI_SONY_CONFIG_1,offset=0xa4 </span>

| bits | Access Mode | Name | Description | Reset Value |
| ---- | ----------- | ---- | ----------- | ----------- |
| 31:16 | RW | sony_vsync_last_0 |  | 0x1 |
| 15:0 | RW | sony_hsync_last_0 |  | 0x1 |

<span id = "jump92_VI_SONY_CONFIG_2">Name=VI_SONY_CONFIG_2,offset=0xa8 </span>

| bits | Access Mode | Name | Description | Reset Value |
| ---- | ----------- | ---- | ----------- | ----------- |
| 31:16 | RW | sony_hsync_delay_0 |  | 0x1 |
| 15:0 | RW | sony_valid_delay_0 |  | 0x1 |

<span id = "jump93_VI_HDR">Name=VI_HDR,offset=0xac </span>

| bits | Access Mode | Name | Description | Reset Value |
| ---- | ----------- | ---- | ----------- | ----------- |
| 5:4 | RW | hdr_mode_2 | 00: no hdr   01: dol2    10: dol3 | 0x0 |
| 3:2 | RW | hdr_mode_1 | 00: no hdr   01: dol2    10: dol3 | 0x0 |
| 1:0 | RW | hdr_mode_0 | 00: no hdr   01: dol2    10: dol3 | 0x0 |

<span id = "jump94_VI_PHY_ENABLECLK">Name=VI_PHY_ENABLECLK,offset=0xb0 </span>

| bits | Access Mode | Name | Description | Reset Value |
| ---- | ----------- | ---- | ----------- | ----------- |
| 2 | RW | enableclk_2 | enable clk for phy2 | 0x0 |
| 1 | RW | enableclk_1 | enable clk for phy1 | 0x0 |
| 0 | RW | enableclk_0 | enable clk for phy0 | 0x0 |

## 8.2 VO

### 8.2.1 Overview

&#8195; &#8195; VO (Video Output) generates the picture that will be displayed, which are from the video sources and the OSD sources. The unit supports up to 13 display layers, including one back-ground layer, four video layers, and eight OSD layers. The output size and position of each layer could be configurable. <br>VO reads image data from DDR by AXI interface. After all layers mixed with each other, the final picture is fed out through DPI.
 Key features:

- Support up to 13 layers
- Support all common output picture formats: UXVGA (1600x1200), SXVGA (1280x1024), 1080p, 720p
- Video Layer 0:
  - support scaling up and scaling down function
  - support 2-plane, YUV420 data format input
  - support configurable start pixel & start line input
  - Support 90 °, 180 °, 270 ° rotation
  - Support x-mirror/y-mirror function.
- Video Layer 1:
  - support 2-plane, YUV420 data format input
  - support configurable start pixel & start line input
  - support 90 °, 180 °, 270 ° rotation
  - Support x-mirror/y-mirror function.
- Video Layer 2 & Layer 3:
  - Support 2-plane, YUV420 & YUV422 data format input
  - Support configurable start pixel & start line input
  - Do not support scaling function
- 8 OSD layers support 1 or 2 plane ARGB formats:
  - RGB888 with separate alpha channel
  - RGB565 with separate alpha channel
  - ARGB8888
  - ARGB4444
  - ARGB1555
  - Monochrome(8-bit)
- Display mix:
  - OSD layer support configurable global alpha blending or pixel by pixel alpha mode
  - Video layer only support configurable global alpha
  - Configurable output size and position for each layer
- Support vsync interrupt, DPI interface underrun interrupt and configurable output line number interrupt
- Support configurable color space conversion, yuv2rgb or rgb2yuv
- Support gamma correction on RGB data before output
- Support dither function

### 8.2.2 Block Diagram

[Figure 8-2-1](#Figure_8-2-1) vo block diagram
<a id=Figure_8-2-1></a>

![](./pictures/others/vo.png)
Up to 13 layers are supported. Each layer could be configured with output position and size. And layers should be configured within background layer. Background layer corresponds to display region indicated by “DEN” of DPI interface.
OSD layers support pixel-by-pixel alpha blending and global-alpha-blending, other layers only support global-alpha-blending.

### 8.2.3 Function Block

#### 8.2.3.1 Video Layer 0

- Supports all common picture formats (i.e. 1080p, 1080i, 720p, 576i, 480i)
- Free horizontal and vertical up/down scaling
- Only support progressive mode
- Free horizontal and vertical up/down scaling
- 4 taps in vertical direction, 8 taps in horizontal direction
- 8-bit YUV 4:4:4 output
- Support scale ratio from 1/4 to 64
- Configurable horizontal and vertical scaling coefficients
- Programmable picture display size
- Programmable picture display position within display area
- Global alpha blending
- Support 90 °, 180 °, 270 ° rotation
- Support x-mirror/y-mirror function.

Layer0 load image from DDR through 4-line memory DMA interface, after YUV component up-sampling image is scaled up or down in YUV4:4:4 color space.
Layer0 first do vertical scale, then do horizontal scale. Vertical scaler does poly-phase filtering by 4-tap vertical pixel, and horizontal scaler does poly-phase filtering by 8-tap horizontal pixel. Max down ratio of 1/4 is suggested for both directions.
Coefficients of vertical and horizontal scale are in two programmable SRAMs. According to phase of output pixel, sets of coefficients are indexed and read out for pixel filtering calculation.

Figure 1 vertical scale coefficient table organization
Figure 2 horizontal scale coefficient table organization
Figure 3 vertical scale coefficient table organization

In horizontal direction, poly-phase filter uses 8 pixels (8 tap) to calculate 1 output pixel, 64 steps are used to indicated the position, where output pixel is located between pixel3 and pixel4. Corresponding to these 64 positions, the weight of pixel is variable.
In vertical direction, poly-phase filter is almost same, except that it uses 4 pixels (4 tap) to calculate output pixel.
Scale coefficient tables are programmable. Before enabling of layer 0,coefficient tables of vertical and horizontal scale need to be loaded by external CPU through APB configure interface.
Horizontal coefficient table range : BASE + 8000 ~ BASE+ 87FF
Vertical coefficient table range   : BASE + 8C00 ~ BASE+ 8FFF
Address maps of horizontal and vertical coefficient tables organize as Figure 2 and Figure 3 shown. Each coefficient is 12-bit, and occupies 4-byte space in system address space.

#### 8.2.3.2 Video Layer 1

- Supports all common picture formats (i.e. 1080p, 1080i, 720p, 576i, 480i)
- Only support progressive mode
- 8-bit YUV 4:4:4 output
- Programmable picture display size
- Programmable picture display position within display area
- Global alpha blending
- Support 90 °, 180 °, 270 ° rotation
- Support x-mirror/y-mirror function.

#### 8.2.3.3  Video Layer 2 & 3

- Supports all common picture formats (i.e. 1080p, 1080i, 720p, 576i, 480i)
- Only support progressive mode
- 8-bit YUV 4:4:4 output
- Programmable picture display size
- Programmable picture display position within display area
- Global alpha blending

#### 8.2.3.4  OSD Layer 0&1&2&3&4&5&6&7

&#8195; &#8195; OSD layers will get OSD data from external memory, and send to mix block to merge with other layers. OSD data include the value of alpha channel and RGB channel; you can refer to register description of OSD to know more about OSD data type and configuration.

- Supports all common OSD data formats:
  - RGB888 with separate alpha channel
  - RGB565 with separate alpha channel
  - ARGB8888
  - ARGB4444
  - ARGB1555
  - Monochrome (8 bit)
- Programmable display size
- Programmable display position
- Support OSD frame crop by program OSD start-address (should be 8-byte aligned and must be start address of new pixel), OSD stride (in unit of pixel) and display size (OSD size in unit of pixel).
- 8-bit output for each ARGB to mix with other layer
- Global or pixel-by-pixel alpha blending

#### 8.2.3.5 Display Mixer

&#8195; &#8195; The display mixer mixes all layers to a final picture. It allows also a layer reordering which gives a maximum flexibility to the display generation. Each mixing input has also a programmable alpha blending value.
The display controller is signaling the window of each plane. Once the plane becomes active, the pixel is mixed with the input value of the mixer and the alpha value that’s coming together with the pixel information.
Display mixer has its internal layer, 0~6. Internal layer 0 is the first to do blending, and then internal layer 1, and so on. Each internal mixer layer source could be selected from 7 external layer 0~6, such that blending sequence could be configurable.
Each mixing input has also a programmable alpha blending value.

#### 8.2.3.6  Display Controller

&#8195; &#8195; The display controller is the timing generator for all signals required within the video output unit. It has a programmable horizontal and vertical counter to support all required standards. Its main function generates Hsync, Vsync and DE signals for the DPI interface and also generates horizontal and vertical positions of all layers.
 Feature:

- Timing generator for relevant features of all video output
- Synchronization signal output
- IRQ generation
- Support interlaced output
For interlaced output, the last line length of either field or only the second field could be shortened. This mechanism can be used to adapt the frame rate to the encoder frame rate, when horizontal and vertical size do not match exactly with the input rate. A possible application would be that an LCD panel is connected directly to the chip. It cannot be used for the HDMI IF, because all lines need to have the exact same length, here.

### 8.2.4 register summary

| Offset Adress | Register | Description |
| - | - | - |
|0x0  | [VO_SOFT_RST_CTL](#VO_SOFT_RST_CTL)| Sub-system soft reset|
|0x4  | [VO_REG_LOAD_CTL](#VO_REG_LOAD_CTL)| Register load control|
|0x8  | [VO_DMA_SW_CTL](#VO_DMA_SW_CTL)|AXI reset request|
|0xc  | [VO_DMA_RD_CTL_OUT](#VO_DMA_RD_CTL_OUT)|AXI reset status|
|0x10 | [VO_DMA_ARB_MODE](#VO_DMA_ARB_MODE)|AXI master arbiter mode|
|0x14 | [VO_DMA_WEIGHT_WR0] |Reserved|
|0x18 | [VO_DMA_WEIGHT_WR1] |Reserved|
|0x1c | [VO_DMA_WEIGHT_WR2] |Reserved|
|0x20 | [VO_DMA_WEIGHT_WR3] |Reserved|
|0x24 | [VO_DMA_WEIGHT_RD0](#VO_DMA_WEIGHT_RD0)|0~3 channel read priority weight|
|0x28 | [VO_DMA_WEIGHT_RD1](#VO_DMA_WEIGHT_RD1)|4~7 channel read priority weight|
|0x2c | [VO_DMA_WEIGHT_RD2](#VO_DMA_WEIGHT_RD2)|8~11 channel read priority weight|
|0x30 | [VO_DMA_WEIGHT_RD3](#VO_DMA_WEIGHT_RD3)|12~15 channel read priority weight|
|0x34 | [VO_DMA_PRIORITY_WR_0]  |Reserved|
|0x38 | [VO_DMA_PRIORITY_WR_1]  |Reserved|
|0x3c | [VO_DMA_PRIORITY_RD_0](#VO_DMA_PRIORITY_RD_0)|0~7 channel read priority|
|0x40 | [VO_DMA_PRIORITY_RD_1](#VO_DMA_PRIORITY_RD_1)|8~15 channel read priority|
|0x44 | [VO_DMA_ID_WR_0]  |Reserved|
|0x48 | [VO_DMA_ID_WR_1]  |Reserved|
|0x4c | [VO_DMA_ID_RD_0](#VO_DMA_ID_RD_0)|0~7 channel read ID|
|0x50 | [VO_DMA_ID_RD_1](#VO_DMA_ID_RD_1)|8~15 channel read ID|
|0x94 | [VO_LAYER2_BD_CTL](#VO_LAYER2_BD_CTL)|Layer 2 bandwidth control|
|0x98 | [VO_LAYER3_BD_CTL](#VO_LAYER3_BD_CTL)|Layer 3 bandwidth control|
|0x9c | [VO_OSD0_BD_CTL](#VO_OSD0_BD_CTL)|OSD 0 bandwidth control|
|0xa0 | [VO_OSD1_BD_CTL](#VO_OSD1_BD_CTL)|OSD 1 bandwidth control|
|0xa4 | [VO_OSD2_BD_CTL](#VO_OSD2_BD_CTL)|OSD 2 bandwidth control|
|0x800 | [VO_OSD3_BD_CTL](#VO_OSD3_BD_CTL)|OSD 3 bandwidth control|
|0x804 | [VO_OSD4_BD_CTL](#VO_OSD4_BD_CTL)|OSD 4 bandwidth control|
|0x808 | [VO_OSD5_BD_CTL](#VO_OSD5_BD_CTL)|OSD 5 bandwidth control|
|0x80c | [VO_OSD6_BD_CTL](#VO_OSD6_BD_CTL)|OSD 6 bandwidth control|
|0x810 | [VO_OSD7_BD_CTL](#VO_OSD7_BD_CTL)|OSD 7 bandwidth control|
|0xa00 | [VO_LAYER0_CFG](#VO_LAYER0_CFG)|Video layer0 config|
|0xa04 | [VO_LAYER0_SIZE](#VO_LAYER0_SIZE)|Video layer0 vsize &hsize|
|0xa08 | [VO_LAYER0_STRIDE](#VO_LAYER0_STRIDE)|Video layer0 ystride&uv stride|
|0xa0c | [VO_LAYER0_BADDR_Y0](#VO_LAYER0_BADDR_Y0)|Video layer0 y base address0|
|0xa10 | [VO_LAYER0_BADDR_UV0](#VO_LAYER0_BADDR_UV0)|Video layer0 uv base address0|
|0xa14 | [VO_LAYER0_BADDR_Y1](#VO_LAYER0_BADDR_Y1)|Video layer0 y base address1|
|0xa18 | [VO_LAYER0_BADDR_UV1](#VO_LAYER0_BADDR_UV1)|Video layer0 uv base address1|
|0xa1c | [VO_LAYER0_ADDR_SEL_MODE](#VO_LAYER0_ADDR_SEL_MODE)|Video buffer address select|
|0xa20 | [VO_LAYER1_CFG](#VO_LAYER1_CFG)|Video layer1 config|
|0xa24 | [VO_LAYER1_SIZE](#VO_LAYER1_SIZE)|Video layer1 vsize &hsize|
|0xa28 | [VO_LAYER1_STRIDE](#VO_LAYER1_STRIDE)|Video layer1 ystride&uv stride|
|0xa2c | [VO_LAYER1_BADDR_Y0](#VO_LAYER1_BADDR_Y0)|Video layer1 y base address0|
|0xa30 | [VO_LAYER1_BADDR_UV0](#VO_LAYER1_BADDR_UV0)|Video layer1 uv base address0|
|0xa34 | [VO_LAYER1_BADDR_Y1](#VO_LAYER1_BADDR_Y1)|Video layer1 y base address1|
|0xa38 | [VO_LAYER1_BADDR_UV1](#VO_LAYER1_BADDR_UV1)|Video layer1 uv base address1|
|0xa3c | [VO_LAYER1_ADDR_SEL_MODE](#VO_LAYER1_ADDR_SEL_MODE)|Video buffer address select|
|0xc0 | [VO_DISP_XZONE_CTL](#VO_DISP_XZONE_CTL)|Background layer horizontal start & stop|
|0xc4 | [VO_DISP_YZONE_CTL](#VO_DISP_YZONE_CTL)|Background layer vertical start &stop|
|0xc8 | [VO_DISP_LAYER0_XCTL](#VO_DISP_LAYER0_XCTL)|Layer0 horizontal start & stop|
|0xcc | [VO_DISP_LAYER0_YCTL](#VO_DISP_LAYER0_YCTL)|Layer0 vertical start & stop|
|0xd0 | [VO_DISP_LAYER1_XCTL](#VO_DISP_LAYER1_XCTL)|Layer1 horizontal start & stop|
|0xd4 | [VO_DISP_LAYER1_YCTL](#VO_DISP_LAYER1_YCTL)|Layer1 vertical start & stop|
|0xd8 | [VO_DISP_LAYER2_XCTL](#VO_DISP_LAYER2_XCTL)|Layer2 horizontal start & stop|
|0xdc | [VO_DISP_LAYER2_YCTL](#VO_DISP_LAYER2_YCTL)|Layer2 vertical start & stop|
|0xe0 | [VO_DISP_LAYER3_XCTL](#VO_DISP_LAYER3_XCTL)|Layer3 horizontal start & stop|
|0xe4 | [VO_DISP_LAYER3_YCTL](#VO_DISP_LAYER3_YCTL)|Layer3 vertical start & stop|
|0xe8 | [VO_DISP_OSD0_XCTL](#VO_DISP_OSD0_XCTL)|OSD0 horizontal start & stop|
|0xec | [VO_DISP_OSD0_YCTL](#VO_DISP_OSD0_YCTL)|OSD0 vertical start & stop|
|0xf0 | [VO_DISP_OSD1_XCTL](#VO_DISP_OSD1_XCTL)|OSD1 horizontal start & stop|
|0xf4 | [VO_DISP_OSD1_YCTL](#VO_DISP_OSD1_YCTL)|OSD1 vertical start & stop|
|0xf8 | [VO_DISP_OSD2_XCTL](#VO_DISP_OSD2_XCTL)|OSD2 horizontal start & stop|
|0xfc | [VO_DISP_OSD2_YCTL](#VO_DISP_OSD2_YCTL)|OSD2 vertical start & stop|
|0x820 | [VO_DISP_OSD3_XCTL](#VO_DISP_OSD3_XCTL)|OSD3 horizontal start & stop|
|0x824 | [VO_DISP_OSD3_YCTL](#VO_DISP_OSD3_YCTL)|OSD3 vertical start & stop|
|0x828 | [VO_DISP_OSD4_XCTL](#VO_DISP_OSD4_XCTL)|OSD4 horizontal start & stop|
|0x82c | [VO_DISP_OSD4_YCTL](#VO_DISP_OSD4_YCTL)|OSD4 vertical start & stop|
|0x830 | [VO_DISP_OSD5_XCTL](#VO_DISP_OSD5_XCTL)|OSD5 horizontal start & stop|
|0x834 | [VO_DISP_OSD5_YCTL](#VO_DISP_OSD5_YCTL)|OSD5 vertical start & stop|
|0x838 | [VO_DISP_OSD6_XCTL](#VO_DISP_OSD6_XCTL)|OSD6 horizontal start & stop|
|0x83c | [VO_DISP_OSD6_YCTL](#VO_DISP_OSD6_YCTL)|OSD6 vertical start & stop|
|0x840 | [VO_DISP_OSD7_XCTL](#VO_DISP_OSD7_XCTL)|OSD7 horizontal start & stop|
|0x844 | [VO_DISP_OSD7_YCTL](#VO_DISP_OSD7_YCTL)|OSD7 vertical start & stop|
|0x10c | [VO_DISP_HSYNC2_CTL](#VO_DISP_HSYNC2_CTL)|Display horizontal position of VSYN2|
|0x110 | [VO_DISP_VSYNC2_CTL](#VO_DISP_VSYNC2_CTL)|Display vertical position of VSYNC2|
|0x114 | [VO_DISP_CTL](#VO_DISP_CTL)|Display control|
|0x118 | [VO_DISP_ENABLE](#VO_DISP_ENABLE)|Display output enable|
|0x11c | [VO_DISP_SIZE](#VO_DISP_SIZE)|Display frame horizontal & vertical|
|0x128 | [VO_LCD_CTL] |Reserved|
|0x140 | [VO_LAYER0_CTL](#VO_LAYER0_CTL)|Layer0 enable|
|0x144 | [VO_LAYER0_SCALE_BLENTH](#VO_LAYER0_SCALE_BLENTH)|Layer0 line memory burst length|
|0x148 | [VO_LAYER0_IMG_IN_DAT_MODE]  |Layer0 input image data format: YUV420, YUV422 Only support YUV420|
|0x14c | [VO_LAYER0_BADDR0_Y] |Don’t use|
|0x150 | [VO_LAYER0_BADDR0_UV]  |Don’t use|
|0x154 | [VO_LAYER0_BADDR1_Y] |Don’t use|
|0x158 | [VO_LAYER0_BADDR1_UV]  |Don’t use|
|0x15c | [VO_LAYER0_IMG_IN_PIX_SIZE](#VO_LAYER0_IMG_IN_PIX_SIZE)|Layer0 in image size in pixel|
|0x160 | [VO_LAYER0_IMG_OUT_PIX_SIZE](#VO_LAYER0_IMG_OUT_PIX_SIZE)|Layer0 out image size in pixel|
|0x164 | [VO_LAYER0_IMG_IN_STRIDE](#VO_LAYER0_IMG_IN_STRIDE)|Layer0 in image size in 8 pixel|
|0x168 | [VO_LAYER0_IMG_IN_MEM_HSIZE] |Reserved|
|0x16c | [VO_LAYER0_IMG_IN_OFFSET](#VO_LAYER0_IMG_IN_OFFSET)|Don’t use|
|0x170 | [VO_LAYER0_SCALE_CTL]  |Reserved|
|0x174 | [VO_LAYER0_VSCALE_STEP](#VO_LAYER0_VSCALE_STEP)|Layer0 vscale step|
|0x178 | [VO_LAYER0_VSCALE_ST_PSTEP](#VO_LAYER0_VSCALE_ST_PSTEP)|Layer0 vscale start phase|
|0x17c | [VO_LAYER0_HSCALE_STEP](#VO_LAYER0_HSCALE_STEP)|Layer0 hscale step|
|0x180 | [VO_LAYER0_HSCALE_ST_PSTEP](#VO_LAYER0_HSCALE_ST_PSTEP)|Layer0 hscale start phase|
|0x184 | [VO_LAYER0_ADDR_SEL_MODE](#VO_LAYER0_ADDR_SEL_MODE)|Don’t use|
|0x200 | [VO_LAYER2_CTL](#VO_LAYER2_CTL)|Layer2 enable|
|0x204 | [VO_LAYER2_IMG_IN_BADDR0_Y](#VO_LAYER2_IMG_IN_BADDR0_Y)|Layer 2 in image y base address0|
|0x208 | [VO_LAYER2_IMG_IN_BADDR0_UV](#VO_LAYER2_IMG_IN_BADDR0_UV)|Layer 2 in image uv base address0|
|0x20c | [VO_LAYER2_IMG_IN_BADDR1_Y](#VO_LAYER2_IMG_IN_BADDR1_Y)|Layer 2 in image uv base address1|
|0x210 | [VO_LAYER2_IMG_IN_BADDR0_UV](#VO_LAYER2_IMG_IN_BADDR1_UV)|Layer 2 in image uv base address1|
|0x214 | [VO_LAYER2_IMG_IN_OFFSET](#VO_LAYER2_IMG_IN_OFFSET)|Layer 2 in image horizontal offset(in 8 pixel) & vertical offset(in line)|
|0x218 | [VO_LAYER2_IMG_IN_BLENTH](#VO_LAYER2_IMG_IN_BLENTH)|Layer 2 burst length of DMA access|
|0x21c | [VO_LAYER2_IMG_IN_STRIDE](#VO_LAYER2_IMG_IN_STRIDE)|Layer 2 in image horizontal size(in 8 pixel) & vertical size(in line)|
|0x220 | [VO_LAYER2_IMG_IN_PIX_SIZE](#VO_LAYER2_IMG_IN_PIX_SIZE)|Layer 2 in image horizontal size(in 1 pixel) & vertical size(in line)|
|0x224 | [VO_LAYER2_ADDR_SEL_MODE](#VO_LAYER2_ADDR_SEL_MODE)|Layer 2 base address select mode|
|0x240 | [VO_LAYER3_CTL](#VO_LAYER3_CTL)|Layer3 enable|
|0x244 | [VO_LAYER3_IMG_IN_BADDR0_Y](#VO_LAYER3_IMG_IN_BADDR0_Y)|Layer 3 in image y base address0|
|0x248 | [VO_LAYER3_IMG_IN_BADDR0_UV](#VO_LAYER3_IMG_IN_BADDR0_UV)|Layer 3 in image uv base address0|
|0x24c | [VO_LAYER3_IMG_IN_BADDR1_Y](#VO_LAYER3_IMG_IN_BADDR1_Y)|Layer 3 in image uv base address1|
|0x250 | [VO_LAYER3_IMG_IN_BADDR0_UV](#VO_LAYER3_IMG_IN_BADDR1_UV)|Layer 3 in image uv base address1|
|0x254 | [VO_LAYER3_IMG_IN_OFFSET](#VO_LAYER3_IMG_IN_OFFSET)|Layer 3 in image horizontal offset(in 8 pixel) & vertical offset(in line)|
|0x258 | [VO_LAYER3_IMG_IN_BLENTH](#VO_LAYER3_IMG_IN_BLENTH)|Layer 3 burst length of DMA access|
|0x25c | [VO_LAYER3_IMG_IN_STRIDE](#VO_LAYER3_IMG_IN_STRIDE)|Layer 3 in image horizontal size(in 8 pixel) & vertical size(in line)|
|0x260 | [VO_LAYER3_IMG_IN_PIX_SIZE](#VO_LAYER3_IMG_IN_PIX_SIZE)|Layer 3 in image horizontal size(in 1 pixel) & vertical size(in line)|
|0x264 | [VO_LAYER3_ADDR_SEL_MODE](#VO_LAYER3_ADDR_SEL_MODE)|Layer 3 base address select mode|
|0x0280| [VO_DISP_OSD0_INFO](#VO_DISP_OSD0_INFO)|OSD 0 image data format|
|0x0284| [VO_DISP_OSD0_SIZE](#VO_DISP_OSD0_SIZE)|OSD 0 image size|
|0x0288| [VO_DISP_OSD0_VLU_ADDR0](#VO_DISP_OSD0_VLU_ADDR0)|OSD 0 RGB base address|
|0x028C| [VO_DISP_OSD0_ALP_ADDR0](#VO_DISP_OSD0_ALP_ADDR0)|OSD 0 alpha base address|
|0x0290| [VO_DISP_OSD0_VLU_ADDR1](#VO_DISP_OSD0_VLU_ADDR1)|OSD 0 RGB base address|
|0x0294| [VO_DISP_OSD0_ALP_ADDR1](#VO_DISP_OSD0_ALP_ADDR1)|OSD 0 alpha base address|
|0x0298| [VO_DISP_OSD0_DMA_CTRL](#VO_DISP_OSD0_DMA_CTRL)  |OSD 0 DMA contorl|
|0x029C| [VO_DISP_OSD0_STRIDE](#VO_DISP_OSD0_STRIDE)|OSD 0 frame address space stride|
|0x02A0| [VO_OSD0_ADDR_SEL_MODE](#VO_OSD0_ADDR_SEL_MODE)|OSD 0 base address select mode|
|0x02C0| [VO_DISP_OSD1_INFO](#VO_DISP_OSD1_INFO) |OSD 1 image data format|
|0x02C4| [VO_DISP_OSD1_SIZE](#VO_DISP_OSD1_SIZE) |OSD 1 image size|
|0x02C8| [VO_DISP_OSD1_VLU_ADDR0](#VO_DISP_OSD1_VLU_ADDR0) | OSD 1 RGB base address|
|0x02CC| [VO_DISP_OSD1_ALP_ADDR0](#VO_DISP_OSD1_ALP_ADDR0) | OSD 1 alpha base address|
|0x02D0| [VO_DISP_OSD1_VLU_ADDR1](#VO_DISP_OSD1_VLU_ADDR1) | OSD 1 RGB base address|
|0x02D4| [VO_DISP_OSD1_ALP_ADDR1](#VO_DISP_OSD1_ALP_ADDR1) | OSD 1 alpha base address|
|0x02D8| [VO_DISP_OSD1_DMA_CTRL](#VO_DISP_OSD1_DMA_CTRL) | OSD 1 DMA contorl|
|0x02DC| [VO_DISP_OSD1_STRIDE](#VO_DISP_OSD1_STRIDE) | OSD 1 frame address space stride|
|0x02E0| [VO_OSD1_ADDR_SEL_MODE](#VO_OSD1_ADDR_SEL_MODE) | OSD 1 base address select mode|
|0x0300| [VO_DISP_OSD2_INFO](#VO_DISP_OSD2_INFO) | OSD 2 image data format|
|0x0304| [VO_DISP_OSD2_SIZE](#VO_DISP_OSD2_SIZE) | OSD 2 image size|
|0x0308| [VO_DISP_OSD2_VLU_ADDR0](#VO_DISP_OSD2_VLU_ADDR0) | OSD 2 RGB base address|
|0x030C| [VO_DISP_OSD2_ALP_ADDR0](#VO_DISP_OSD2_ALP_ADDR0) | OSD 2 alpha base address|
|0x0310| [VO_DISP_OSD2_VLU_ADDR1](#VO_DISP_OSD2_VLU_ADDR1) | OSD 2 RGB base address|
|0x0314| [VO_DISP_OSD2_ALP_ADDR1](#VO_DISP_OSD2_ALP_ADDR1) | OSD 2 alpha base address|
|0x0318| [VO_DISP_OSD2_DMA_CTRL](#VO_DISP_OSD2_DMA_CTRL) | OSD 2 DMA contorl|
|0x031C| [VO_DISP_OSD2_STRIDE](#VO_DISP_OSD2_STRIDE) | OSD 2 frame address space stride|
|0x0320| [VO_OSD2_ADDR_SEL_MODE](#VO_OSD2_ADDR_SEL_MODE) | OSD 2 base address select mode|
|0x0850| [VO_DISP_OSD3_INFO](#VO_DISP_OSD3_INFO) | OSD 3 image data format|
|0x0854| [VO_DISP_OSD3_SIZE](#VO_DISP_OSD3_SIZE) | OSD 3 image size|
|0x0858| [VO_DISP_OSD3_VLU_ADDR0](#VO_DISP_OSD3_VLU_ADDR0) | OSD 3 RGB base address|
|0x085C| [VO_DISP_OSD3_ALP_ADDR0](#VO_DISP_OSD3_ALP_ADDR0) | OSD 3 alpha base address|
|0x0860| [VO_DISP_OSD3_VLU_ADDR1](#VO_DISP_OSD3_VLU_ADDR1) | OSD 3 RGB base address|
|0x0864| [VO_DISP_OSD3_ALP_ADDR1](#VO_DISP_OSD3_ALP_ADDR1) | OSD 3 alpha base address|
|0x0868| [VO_DISP_OSD3_DMA_CTRL](#VO_DISP_OSD3_DMA_CTRL) | OSD 3 DMA contorl|
|0x086C| [VO_DISP_OSD3_STRIDE](#VO_DISP_OSD3_STRIDE) | OSD 3 frame address space stride|
|0x0870| [VO_OSD3_ADDR_SEL_MODE](#VO_OSD3_ADDR_SEL_MODE) | OSD 3 base address select mode|
|0x0880| [VO_DISP_OSD4_INFO](#VO_DISP_OSD4_INFO) | OSD 4 image data format|
|0x0884| [VO_DISP_OSD4_SIZE](#VO_DISP_OSD4_SIZE) | OSD 4 image size|
|0x0888| [VO_DISP_OSD4_VLU_ADDR0](#VO_DISP_OSD4_VLU_ADDR0) | OSD 4 RGB base address|
|0x088C| [VO_DISP_OSD4_ALP_ADDR0](#VO_DISP_OSD4_ALP_ADDR0) | OSD 4 alpha base address|
|0x0890| [VO_DISP_OSD4_VLU_ADDR1](#VO_DISP_OSD4_VLU_ADDR1) | OSD 4 RGB base address|
|0x0894| [VO_DISP_OSD4_ALP_ADDR1](#VO_DISP_OSD4_ALP_ADDR1) | OSD 4 alpha base address|
|0x0898| [VO_DISP_OSD4_DMA_CTRL](#VO_DISP_OSD4_DMA_CTRL) | OSD 4 DMA contorl|
|0x089C| [VO_DISP_OSD4_STRIDE](#VO_DISP_OSD4_STRIDE) | OSD 4 frame address space stride|
|0x08A0| [VO_OSD4_ADDR_SEL_MODE](#VO_OSD4_ADDR_SEL_MODE) | OSD 4 base address select mode|
|0x08B0| [VO_DISP_OSD5_INFO](#VO_DISP_OSD5_INFO) | OSD 5 image data format|
|0x08B4| [VO_DISP_OSD5_SIZE](#VO_DISP_OSD5_SIZE) | OSD 5 image size|
|0x08B8| [VO_DISP_OSD5_VLU_ADDR0](#VO_DISP_OSD5_VLU_ADDR0) | OSD 5 RGB base address|
|0x08BC| [VO_DISP_OSD5_ALP_ADDR0](#VO_DISP_OSD5_ALP_ADDR0) | OSD 5 alpha base address|
|0x08C0| [VO_DISP_OSD5_VLU_ADDR1](#VO_DISP_OSD5_VLU_ADDR1) | OSD 5 RGB base address|
|0x08C4| [VO_DISP_OSD5_ALP_ADDR1](#VO_DISP_OSD5_ALP_ADDR1) | OSD 5 alpha base address|
|0x08C8| [VO_DISP_OSD5_DMA_CTRL](#VO_DISP_OSD5_DMA_CTRL) | OSD 5 DMA contorl|
|0x08CC| [VO_DISP_OSD5_STRIDE](#VO_DISP_OSD5_STRIDE) | OSD 5 frame address space stride|
|0x08D0| [VO_OSD5_ADDR_SEL_MODE](#VO_OSD5_ADDR_SEL_MODE) | OSD 5 base address select mode|
|0x08E0| [VO_DISP_OSD6_INFO](#VO_DISP_OSD6_INFO) | OSD 6 image data format|
|0x08E4| [VO_DISP_OSD6_SIZE](#VO_DISP_OSD6_SIZE) | OSD 6 image size|
|0x08E8| [VO_DISP_OSD6_VLU_ADDR0](#VO_DISP_OSD6_VLU_ADDR0) | OSD 6 RGB base address|
|0x08EC| [VO_DISP_OSD6_ALP_ADDR0](#VO_DISP_OSD6_ALP_ADDR0) | OSD 6 alpha base address|
|0x08F0| [VO_DISP_OSD6_VLU_ADDR1](#VO_DISP_OSD6_VLU_ADDR1) | OSD 6 RGB base address|
|0x08F4| [VO_DISP_OSD6_ALP_ADDR1](#VO_DISP_OSD6_ALP_ADDR1) | OSD 6 alpha base address|
|0x08F8| [VO_DISP_OSD6_DMA_CTRL](#VO_DISP_OSD6_DMA_CTRL) | OSD 6 DMA contorl|
|0x08FC| [VO_DISP_OSD6_STRIDE](#VO_DISP_OSD6_STRIDE) | OSD 6 frame address space stride|
|0x0900| [VO_OSD6_ADDR_SEL_MODE](#VO_OSD6_ADDR_SEL_MODE) | OSD 6 base address select mode|
|0x0910| [VO_DISP_OSD7_INFO](#VO_DISP_OSD7_INFO) | OSD 7 image data format|
|0x0914| [VO_DISP_OSD7_SIZE](#VO_DISP_OSD7_SIZE) | OSD 7 image size|
|0x0918| [VO_DISP_OSD7_VLU_ADDR0](#VO_DISP_OSD7_VLU_ADDR0) | OSD 7 RGB base address|
|0x091C| [VO_DISP_OSD7_ALP_ADDR0](#VO_DISP_OSD7_ALP_ADDR0) | OSD 7 alpha base address|
|0x0920| [VO_DISP_OSD7_VLU_ADDR1](#VO_DISP_OSD7_VLU_ADDR1) | OSD 7 RGB base address|
|0x0924| [VO_DISP_OSD7_ALP_ADDR1](#VO_DISP_OSD7_ALP_ADDR1) | OSD 7 alpha base address|
|0x0928| [VO_DISP_OSD7_DMA_CTRL](#VO_DISP_OSD7_DMA_CTRL) | OSD 7 DMA contorl|
|0x092C| [VO_DISP_OSD7_STRIDE](#VO_DISP_OSD7_STRIDE) | OSD 7 frame address space stride|
|0x0930| [VO_OSD7_ADDR_SEL_MODE](#VO_OSD7_ADDR_SEL_MODE) | OSD 7 base address select mode|
|0x0340| [VO_OSD_RGB2YUV_CTL](#VO_OSD_RGB2YUV_CTL) | Osd layer RGB2YUV enable|
|0x0344| [VO_OSD_RGB2YUV_COEFF00](#VO_OSD_RGB2YUV_COEFF00) | RGB2YUV coefficient|
|0x0348| [VO_OSD_RGB2YUV_COEFF01](#VO_OSD_RGB2YUV_COEFF01) | RGB2YUV coefficient|
|0x034C| [VO_OSD_RGB2YUV_COEFF02](#VO_OSD_RGB2YUV_COEFF02) | RGB2YUV coefficient|
|0x0350| [VO_OSD_RGB2YUV_COEFF03](#VO_OSD_RGB2YUV_COEFF03) | RGB2YUV coefficient|
|0x0354| [VO_OSD_RGB2YUV_COEFF10](#VO_OSD_RGB2YUV_COEFF10) | RGB2YUV coefficient|
|0x0358| [VO_OSD_RGB2YUV_COEFF11](#VO_OSD_RGB2YUV_COEFF11) | RGB2YUV coefficient|
|0x035C| [VO_OSD_RGB2YUV_COEFF12](#VO_OSD_RGB2YUV_COEFF12) | RGB2YUV coefficient|
|0x0360| [VO_OSD_RGB2YUV_COEFF13](#VO_OSD_RGB2YUV_COEFF13) | RGB2YUV coefficient|
|0x0364| [VO_OSD_RGB2YUV_COEFF20](#VO_OSD_RGB2YUV_COEFF20) | RGB2YUV coefficient|
|0x0368| [VO_OSD_RGB2YUV_COEFF21](#VO_OSD_RGB2YUV_COEFF21) | RGB2YUV coefficient|
|0x036C| [VO_OSD_RGB2YUV_COEFF22](#VO_OSD_RGB2YUV_COEFF22) | RGB2YUV coefficient|
|0x0370| [VO_OSD_RGB2YUV_COEFF23](#VO_OSD_RGB2YUV_COEFF23) | RGB2YUV coefficient|
|0x0380| [VO_DISP_YUV2RGB_CTL](#VO_DISP_YUV2RGB_CTL) | After alpha blending, YUV2RGB conversion enable|
|0x0384| [VO_OSD_YUV2RGB_COEFF00](#VO_OSD_YUV2RGB_COEFF00) | YUV2RGB coefficient|
|0x0388| [VO_OSD_YUV2RGB_COEFF01](#VO_OSD_YUV2RGB_COEFF01) | YUV2RGB coefficient|
|0x038C| [VO_OSD_YUV2RGB_COEFF02](#VO_OSD_YUV2RGB_COEFF02) | YUV2RGB coefficient|
|0x0390| [VO_OSD_YUV2RGB_COEFF03](#VO_OSD_YUV2RGB_COEFF03) | YUV2RGB coefficient|
|0x0394| [VO_OSD_YUV2RGB_COEFF10](#VO_OSD_YUV2RGB_COEFF10) | YUV2RGB coefficient|
|0x0398| [VO_OSD_YUV2RGB_COEFF11](#VO_OSD_YUV2RGB_COEFF11) | YUV2RGB coefficient|
|0x039C| [VO_OSD_YUV2RGB_COEFF12](#VO_OSD_YUV2RGB_COEFF12) | YUV2RGB coefficient|
|0x03A0| [VO_OSD_YUV2RGB_COEFF13](#VO_OSD_YUV2RGB_COEFF13) | YUV2RGB coefficient|
|0x03A4| [VO_OSD_YUV2RGB_COEFF20](#VO_OSD_YUV2RGB_COEFF20) | YUV2RGB coefficient|
|0x03A8| [VO_OSD_YUV2RGB_COEFF21](#VO_OSD_YUV2RGB_COEFF21) | YUV2RGB coefficient|
|0x03AC| [VO_OSD_YUV2RGB_COEFF22](#VO_OSD_YUV2RGB_COEFF22) | YUV2RGB coefficient|
|0x03B0| [VO_OSD_YUV2RGB_COEFF23](#VO_OSD_YUV2RGB_COEFF23) | YUV2RGB coefficient|
|0x03C4| [VO_DISP_MIX_LAYER_GLB_ALPHA0](#VO_DISP_MIX_LAYER_GLB_ALPHA0) | Layer0~3 layer global alpha|
|0x03C8| [VO_DISP_MIX_LAYER_GLB_ALPHA1](#VO_DISP_MIX_LAYER_GLB_ALPHA1) | Osd0~3 layer global alpha|
|0x0940| [VO_DISP_MIX_LAYER_GLB_ALPHA2](#VO_DISP_MIX_LAYER_GLB_ALPHA2) | Osd4~7 layer global alpha|
|0x03CC| [VO_DISP_MIX_SEL0](#VO_DISP_MIX_SEL0) | Display mixing layer sequence selection|
|0x0950| [VO_DISP_MIX_SEL1](#VO_DISP_MIX_SEL1) | Display mixing layer sequence selection|
|0x03D0| [VO_DISP_BACKGROUND](#VO_DISP_BACKGROUND) | Background RGB color value|
|0x03D4| [VO_DISP_DITH_CTL](#VO_DISP_DITH_CTL) | Display dither enable|
|0x03D8| [VO_DISP_CLUT_CTL](#VO_DISP_CLUT_CTL) | Gamma correction enable|
|0x03E0| [VO_DISP_IRQ0_CTL](#VO_DISP_IRQ0_CTL) | Display irq0 control|
|0x03E4| [VO_DISP_IRQ1_CTL](#VO_DISP_IRQ1_CTL) | Display irq1 control|
|0x03E8| [VO_DISP_IRQ2_CTL](#VO_DISP_IRQ2_CTL) | Display irq2 control|
|0x03EC| [VO_DISP_IRQ](#VO_DISP_IRQ) | Display irq clear & status|
|0x0400| [VO_WB_DMA_CH_WR_EN](#VO_WB_DMA_CH_WR_EN) | Write Back DMA enable|
|0x0404| [VO_WB_MODE](#VO_WB_MODE) | Write Back mode|
|0x0408| [VO_WB_PIXEL_FORMAT_OUT](#VO_WB_PIXEL_FORMAT_OUT) | Write Back Pixel format|
|0x040C| [VO_WB_FRM_BASE_OUT_ADDR0_Y](#VO_WB_FRM_BASE_OUT_ADDR0_Y) | Write Back base address(Y0)|
|0x0410| [VO_WB_FRM_BASE_OUT_ADDR1_Y](#VO_WB_FRM_BASE_OUT_ADDR1_Y) | Write Back base address(Y1)|
|0x0414| [VO_WB_FRM_BASE_OUT_ADDR0_UV](#VO_WB_FRM_BASE_OUT_ADDR0_UV) | Write Back base address(UV0)|
|0x0418| [VO_WB_FRM_BASE_OUT_ADDR1_UV](#VO_WB_FRM_BASE_OUT_ADDR1_UV) | Write Back base address(UV1)|
|0x041C| [VO_WB_HSTRIDE_OUT_Y](#VO_WB_HSTRIDE_OUT_Y) | Write Back line stride（Y）|
|0x0420| [VO_WB_HSTRIDE_OUT_UV](#VO_WB_HSTRIDE_OUT_UV) | Write Back line stride（UV）|
|0x0424| [VO_WB_FRM_BUF_SIZE_OUT](#VO_WB_FRM_BUF_SIZE_OUT)| Write Back frame buffer size, 64KByte unit,64K*N/Stride=Int (N=1,2,4,8 )|
|0x0428| [VO_WB_V_SIZE_ACTIVE_OUT](#VO_WB_V_SIZE_ACTIVE_OUT) | Write Back Active vertical size,(actual -1),|
|0x042C| [VO_WB_H_SIZE_ACTIVE_OUT](#VO_WB_H_SIZE_ACTIVE_OUT) | Write Back Active horizontal size,(actual -1),|
|0x0440| [VO_WB_CH0_DMA_MODE](#VO_WB_CH0_DMA_MODE) | Write Back DMA control mode.|
|0x0444| [VO_WB_CH0_ERROR_UNIT](#VO_WB_CH0_ERROR_UNIT) | Write Back DMA Error check Unit|
|0x0448| [VO_WB_CH0_ERROR_TH](#VO_WB_CH0_ERROR_TH) | Write Back DMA Error check Threshold|
|0x044C| [VO_WB_CH0_INFO_CLR](#VO_WB_CH0_INFO_CLR) | Write Back DMA Info Clear|
|0x0460| [VO_WB_CH0_RST_REQ](#VO_WB_CH0_RST_REQ) | Write Back SW reset request|
|0x0464| [VO_WB_CH1_ERROR_UNIT](#VO_WB_CH1_ERROR_UNIT) | Write Back DMA Error check Unit|
|0x0468| [VO_WB_CH1_ERROR_TH](#VO_WB_CH1_ERROR_TH) | Write Back DMA Error check Threshold|
|0x046C| [VO_WB_CH1_INFO_CLR](#VO_WB_CH1_INFO_CLR) | Write Back DMA Info Clear|
|0x0470| [VO_WB_CH1_RST_YREQ](#VO_WB_CH1_RST_REQ) | Write Back SW reset request|
|0x0480| [VO_WB_Y_WR_OUT_IDLE](#VO_WB_Y_WR_OUT_IDLE) | Write Back DMA Channel Y Idle|
|0x0484| [VO_WB_UV_WR_OUT_IDLE](#VO_WB_UV_WR_OUT_IDLE) | Write Back DMA Channel UV Idle|
|0x0488| [VO_WB_Y_WR_OUT_INT](#VO_WB_Y_WR_OUT_INT) | Write Back DMA Channel Y Int|
|0x048C| [VO_WB_UV_WR_OUT_INT](#VO_WB_UV_WR_OUT_INT) | Write Back DMA Channel UV Int|
|0x0490| [VO_WB_Y_WR_OUT_FUNC_0](#VO_WB_Y_WR_OUT_FUNC_0) | Write Back DMA Channel Y Read Information[31:0]|
|0x0494| [VO_WB_Y_WR_OUT_FUNC_1](#VO_WB_Y_WR_OUT_FUNC_1) | Write Back DMA Channel Y Read Information[63:32]|
|0x0498| [VO_WB_UV_WR_OUT_FUNC_0](#VO_WB_UV_WR_OUT_FUNC_0) | Write Back DMA Channel UV Read Information[31:0]|
|0x049C| [VO_WB_UV_WR_OUT_FUNC_1](#VO_WB_UV_WR_OUT_FUNC_1) | Write Back DMA Channel UV Read Information[63:32]|

### 8.2.5 Register Description

**VO_SOFT_RST_CTL** <a id="VO_SOFT_RST_CTL"></a><br>
Offset Address: 0x0  Total Reset Value: 0x0000_0000<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:4]|- |reserved |reserved | 0x0|
|[3]|RW |VO_SF_RST_CORE | When ‘1’, reset core clock domain logic | 0x0|
|[2]|RW |VO_SF_RST_APB | When ‘1’, reset apb clock domain logic | 0x0|
|[1]|RW |VO_SF_RST_AXI | When ‘1’, reset axi clock domain logic | 0x0|
|[0]|RW |VO_SF_RST_DISP | When ‘1’, reset display clock domain logic | 0x0|

**VO_REG_LOAD_CTL** <a id="VO_REG_LOAD_CTL"></a><br>
Offset Address: 0x4  Total Reset Value: 0x0000_0000<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:5]|- |reserved |reserved | 0x0|
|[4]|RW |VO_REG_FIRST_LOAD | When ‘1’, means VO registers config done | 0x0|
|[3:1]|- |reserved | reserved | 0x0|
|[0]|RW |VO_REG_READY | When ‘1’, means VO registers config done | 0x0|

**VO_DMA_SW_CTL** <a id="VO_DMA_SW_CTL"></a><br>
Offset Address: 0x8  Total Reset Value: 0x0000_0011<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:5]|- |reserved |reserved | 0x0|
|[4]|RW |VO_AXI_RST_REQ_RD | Setting to 0 means request reset for AXI read port. | 0x1|
|[3:1]|- |reserved | reserved | 0x0|
|[0]|RW |VO_AXI_RST_REQ_WR | Setting to 0 means request reset for AXI write port | 0x1|

**VO_DMA_RD_CTL_OUT** <a id="VO_DMA_RD_CTL_OUT"></a><br>
Offset Address: 0xc  Total Reset Value: 0x0000_0000<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:8]|- |reserved |reserved | 0x0|
|[7]|RO |VO_AXI_RD_RST_RDY | AXI read port reset is ready.| 0x0|
|[6:4]|RO |VO_AXI_RD_ST |  | 0x0|
|[3]|RO |VO_AXI_WR_RST_RDY | AXI write port reset is ready.| 0x0|
|[2:0]|RO |VO_AXI_WR_ST |  | 0x0|

**VO_DMA_ARB_MODE** <a id="VO_DMA_ARB_MODE"></a><br>
Offset Address: 0x10  Total Reset Value: 0x0000_0000<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:2]|- |reserved |reserved | 0x0|
|[1:0]|RW |VO_DMA_RAB_MO DE | 0: read channel arbiter mode.<br>When ‘0’, use priority configured by CPU When ‘1’, use weight + round-robin  1 : write channel arbiter mode.<br>When ‘0’, use priority configured by CPU When ‘1’, use weight + round-robin| 0x0|

**VO_DMA_WEIGHT_RD0** <a id="VO_DMA_WEIGHT_RD0"></a><br>
Offset Address: 0x24  Total Reset Value: 0xffff_ffff<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:24]|RW |CH3_READ_WEIGHT | Chanel 3 read weight| 0xff|
|[23:16]|RW |CH2_READ_WEIGHT | Chanel 2 read weight| 0xff|
|[15:8]|RW |CH1_READ_WEIGHT | Chanel 1 read weight| 0xff|
|[7:0]|RW |CH0_READ_WEIGHT | Chanel 0 read weight| 0xff|

**VO_DMA_WEIGHT_RD1** <a id="VO_DMA_WEIGHT_RD1"></a><br>
Offset Address: 0x28  Total Reset Value: 0xffff_ffff<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:24]|RW |CH7_READ_WEIGHT | Chanel 7 read weight| 0xff|
|[23:16]|RW |CH6_READ_WEIGHT | Chanel 6 read weight| 0xff|
|[15:8]|RW |CH5_READ_WEIGHT | Chanel 5 read weight| 0xff|
|[7:0]|RW |CH4_READ_WEIGHT | Chanel 4 read weight| 0xff|

**VO_DMA_WEIGHT_RD2** <a id="VO_DMA_WEIGHT_RD2"></a><br>
Offset Address: 0x2c  Total Reset Value: 0xffff_ffff<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:24]|RW |CH11_READ_WEIGHT | Chanel 11 read weight| 0xff|
|[23:16]|RW |CH10_READ_WEIGHT | Chanel 10 read weight| 0xff|
|[15:8]|RW |CH9_READ_WEIGHT | Chanel 9 read weight| 0xff|
|[7:0]|RW |CH8_READ_WEIGHT | Chanel 8 read weight| 0xff|

**VO_DMA_WEIGHT_RD3** <a id="VO_DMA_WEIGHT_RD3"></a><br>
Offset Address: 0x30  Total Reset Value: 0xffff_ffff<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:24]|RW |CH15_READ_WEIGHT | Chanel 15 read weight| 0xff|
|[23:16]|RW |CH14_READ_WEIGHT | Chanel 14 read weight| 0xff|
|[15:8]|RW |CH13_READ_WEIGHT | Chanel 13 read weight| 0xff|
|[7:0]|RW |CH12_READ_WEIGHT | Chanel 12 read weight| 0xff|

**VO_DMA_PRIORITY_RD_0** <a id="VO_DMA_PRIORITY_RD_0"></a><br>
Offset Address: 0x3c  Total Reset Value: 0x7654_3210<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:28]|RW |CH7_READ_PR | Chanel 7 read priority| 0x7|
|[27:24]|RW |CH6_READ_PR | Chanel 6 read priority| 0x6|
|[23:20]|RW |CH5_READ_PR | Chanel 5 read priority| 0x5|
|[19:16]|RW |CH4_READ_PR | Chanel 4 read priority| 0x4|
|[15:12]|RW |CH3_READ_PR | Chanel 3 read priority| 0x3|
|[11:8]|RW |CH2_READ_PR | Chanel 2 read priority| 0x2|
|[7:4]|RW |CH1_READ_PR | Chanel 1 read priority| 0x1|
|[3:0]|RW |CH0_READ_PR | Chanel 0 read priority| 0x0|

**VO_DMA_PRIORITY_RD_1** <a id="VO_DMA_PRIORITY_RD_1"></a><br>
Offset Address: 0x40  Total Reset Value: 0xfedc_ba98<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:28]|RW |CH15_READ_PR | Chanel 15 read priority| 0xf|
|[27:24]|RW |CH14_READ_PR | Chanel 14 read priority| 0xe|
|[23:20]|RW |CH13_READ_PR | Chanel 13 read priority| 0xd|
|[19:16]|RW |CH12_READ_PR | Chanel 12 read priority| 0xc|
|[15:12]|RW |CH11_READ_PR | Chanel 11 read priority| 0xb|
|[11:8]|RW |CH10_READ_PR | Chanel 10 read priority| 0xa|
|[7:4]|RW |CH9_READ_PR | Chanel 8 read priority| 0x9|
|[3:0]|RW |CH8_READ_PR | Chanel 8 read priority| 0x8|

**VO_DMA_ID_RD_0** <a id="VO_DMA_ID_RD_0"></a><br>
Offset Address: 0x4c  Total Reset Value: 0x7654_3210<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:28]|RW |CH7_READ_ID | Chanel 7 read priority| 0x7|
|[27:24]|RW |CH6_READ_ID | Chanel 6 read priority| 0x6|
|[23:20]|RW |CH5_READ_ID | Chanel 5 read priority| 0x5|
|[19:16]|RW |CH4_READ_ID | Chanel 4 read priority| 0x4|
|[15:12]|RW |CH3_READ_ID | Chanel 3 read priority| 0x3|
|[11:8]|RW |CH2_READ_ID | Chanel 2 read priority| 0x2|
|[7:4]|RW |CH1_READ_ID | Chanel 1 read priority| 0x1|
|[3:0]|RW |CH0_READ_ID | Chanel 0 read priority| 0x0|

**VO_DMA_ID_RD_1** <a id="VO_DMA_ID_RD_1"></a><br>
Offset Address: 0x50  Total Reset Value: 0xfedc_ba98<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:28]|RW |CH15_READ_ID | Chanel 15 read priority| 0xf|
|[27:24]|RW |CH14_READ_ID | Chanel 14 read priority| 0xe|
|[23:20]|RW |CH13_READ_ID | Chanel 13 read priority| 0xd|
|[19:16]|RW |CH12_READ_ID | Chanel 12 read priority| 0xc|
|[15:12]|RW |CH11_READ_ID | Chanel 11 read priority| 0xb|
|[11:8]|RW |CH10_READ_ID | Chanel 10 read priority| 0xa|
|[7:4]|RW |CH9_READ_ID | Chanel 9 read priority| 0x9|
|[3:0]|RW |CH8_READ_ID | Chanel 8 read priority| 0x8|

**VO_LAYER2_BD_CTL** <a id="VO_LAYER2_BD_CTL"></a><br>
Offset Address: 0x94  Total Reset Value: 0x701<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:13]|- |- | -| Reserved|
|[12:8]|RW |VO_LAYER2_OUTSTAND | Layer 2 DMA access outstanding numbe(actual outstanding value– 1)| 0x7|
|[7:1]|- |-|-|Reserved|
|[0]|RW |VO_LAYER2_LIMIT_EN |When ‘1’, layer 2 DMA access outstanding number limit enable| 0x1|

**VO_LAYER3_BD_CTL** <a id="VO_LAYER3_BD_CTL"></a><br>
Offset Address: 0x98  Total Reset Value: 0x701<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:13]|- |- | -| Reserved|
|[12:8]|RW |VO_LAYER3_OUTSTAND | Layer 3 DMA access outstanding numbe(actual outstanding value– 1)| 0x7|
|[7:1]|- |-|-|Reserved|
|[0]|RW |VO_LAYER3_LIMIT_EN |When ‘1’, layer 3 DMA access outstanding number limit enable| 0x1|

**VO_OSD0_BD_CTL** <a id="VO_OSD0_BD_CTL"></a><br>
Offset Address: 0x9c  Total Reset Value: 0x701<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:13]|- |- | -| Reserved|
|[12:8]|RW |VO_OSD0_OUTSTAND | OSD0 DMA access outstanding numbe(actual outstanding value– 1)| 0x7|
|[7:1]|- |-|-|Reserved|
|[0]|RW |VO_OSD0_LIMIT_EN |When ‘1’, OSD0 access outstanding number limit enable| 0x1|

**VO_OSD1_BD_CTL** <a id="VO_OSD1_BD_CTL"></a><br>
Offset Address: 0xa0  Total Reset Value: 0x701<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:13]|- |- | -| Reserved|
|[12:8]|RW |VO_OSD1_OUTSTAND | OSD0 DMA access outstanding numbe(actual outstanding value– 1)| 0x7|
|[7:1]|- |-|-|Reserved|
|[0]|RW |VO_OSD1_LIMIT_EN |When ‘1’, OSD0 access outstanding number limit enable| 0x1|

**VO_OSD2_BD_CTL** <a id="VO_OSD2_BD_CTL"></a><br>
Offset Address: 0xa4  Total Reset Value: 0x701<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:13]|- |- | -| Reserved|
|[12:8]|RW |VO_OSD2_OUTSTAND | OSD0 DMA access outstanding numbe(actual outstanding value– 1)| 0x7|
|[7:1]|- |-|-|Reserved|
|[0]|RW |VO_OSD2_LIMIT_EN |When ‘1’, OSD0 access outstanding number limit enable| 0x1|

**VO_OSD3_BD_CTL** <a id="VO_OSD3_BD_CTL"></a><br>
Offset Address: 0x800  Total Reset Value: 0x701<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:13]|- |- | -| Reserved|
|[12:8]|RW |VO_OSD3_OUTSTAND | OSD0 DMA access outstanding numbe(actual outstanding value– 1)| 0x7|
|[7:1]|- |-|-|Reserved|
|[0]|RW |VO_OSD3_LIMIT_EN |When ‘1’, OSD0 access outstanding number limit enable| 0x1|

**VO_OSD4_BD_CTL** <a id="VO_OSD4_BD_CTL"></a><br>
Offset Address: 0x804  Total Reset Value: 0x701<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:13]|- |- | -| Reserved|
|[12:8]|RW |VO_OSD4_OUTSTAND | OSD0 DMA access outstanding numbe(actual outstanding value– 1)| 0x7|
|[7:1]|- |-|-|Reserved|
|[0]|RW |VO_OSD4_LIMIT_EN |When ‘1’, OSD0 access outstanding number limit enable| 0x1|

**VO_OSD5_BD_CTL** <a id="VO_OSD5_BD_CTL"></a><br>
Offset Address: 0x808  Total Reset Value: 0x701<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:13]|- |- | -| Reserved|
|[12:8]|RW |VO_OSD5_OUTSTAND | OSD0 DMA access outstanding numbe(actual outstanding value– 1)| 0x7|
|[7:1]|- |-|-|Reserved|
|[0]|RW |VO_OSD5_LIMIT_EN |When ‘1’, OSD0 access outstanding number limit enable| 0x1|

**VO_OSD6_BD_CTL** <a id="VO_OSD6_BD_CTL"></a><br>
Offset Address: 0x80c  Total Reset Value: 0x701<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:13]|- |- | -| Reserved|
|[12:8]|RW |VO_OSD6_OUTSTAND | OSD0 DMA access outstanding numbe(actual outstanding value– 1)| 0x7|
|[7:1]|- |-|-|Reserved|
|[0]|RW |VO_OSD6_LIMIT_EN |When ‘1’, OSD0 access outstanding number limit enable| 0x1|

**VO_OSD7_BD_CTL** <a id="VO_OSD7_BD_CTL"></a><br>
Offset Address: 0x810  Total Reset Value: 0x701<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:13]|- |- | -| Reserved|
|[12:8]|RW |VO_OSD7_OUTSTAND | OSD0 DMA access outstanding numbe(actual outstanding value– 1)| 0x7|
|[7:1]|- |-|-|Reserved|
|[0]|RW |VO_OSD7_LIMIT_EN |When ‘1’, OSD0 access outstanding number limit enable| 0x1|

**VO_DISP_XZONE_CTL** <a id="VO_DISP_XZONE_CTL"></a><br>
Offset Address: 0xc0  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[15:13]|- |- | -| Reserved|
|[28:16]|RW |VO_DISP_ZONE_XSTOP |Display active zone horizontal stop pixel address (min pixeladdress is 1)| 0x0|
|[15:13]|- |- | -| Reserved|
|[12:0]|RW |VO_DISP_ZONE_XSTART |Display active zone horizontal start pixel address (min pixel address is 1)| 0x0|

**VO_DISP_YZONE_CTL** <a id="VO_DISP_YZONE_CTL"></a><br>
Offset Address: 0xc4  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[15:13]|- |- | -| Reserved|
|[28:16]|RW |VO_DISP_ZONE_YSTOP |Display active zone vertical  stop pixel address (min pixeladdress is 1)| 0x0|
|[15:13]|- |- | -| Reserved|
|[12:0]|RW |VO_DISP_ZONE_YSTART |Display active zone vertical  start pixel address (min pixel address is 1)| 0x0|

**VO_DISP_LAYER0_XCTL** <a id="VO_DISP_LAYER0_XCTL"></a><br>
Offset Address: 0xc8  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[15:13]|- |- | -| Reserved|
|[28:16]|RW |VO_DISP_LAYER0_XSTOP |Display layer 0 horizontal start pixel address (min pixel address is 1)| 0x0|
|[15:13]|- |- | -| Reserved|
|[12:0]|RW |VO_DISP_LAYER0_XSTART|Display layer 0 horizontal start pixel address (min pixel address is 1)| 0x0|

**VO_DISP_LAYER0_YCTL** <a id="VO_DISP_LAYER0_YCTL"></a><br>
Offset Address: 0xcc  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[15:13]|- |- | -| Reserved|
|[28:16]|RW |VO_DISP_LAYER0_YSTOP |Display layer 0 vertical start pixel address (min pixel address is 1)| 0x0|
|[15:13]|- |- | -| Reserved|
|[12:0]|RW |VO_DISP_LAYER0_YSTART|Display layer 0 vertical start pixel address (min pixel address is 1)| 0x0|

**VO_DISP_LAYER1_XCTL** <a id="VO_DISP_LAYER1_XCTL"></a><br>
Offset Address: 0xd0  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[15:13]|- |- | -| Reserved|
|[28:16]|RW |VO_DISP_LAYER1_XSTOP |Display layer 1 horizontal start pixel address (min pixel address is 1)| 0x0|
|[15:13]|- |- | -| Reserved|
|[12:0]|RW |VO_DISP_LAYER1_XSTART|Display layer 1 horizontal start pixel address (min pixel address is 1)| 0x0|

**VO_DISP_LAYER1_YCTL** <a id="VO_DISP_LAYER1_YCTL"></a><br>
Offset Address: 0xd4  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[15:13]|- |- | -| Reserved|
|[28:16]|RW |VO_DISP_LAYER1_YSTOP |Display layer 1 vertical start pixel address (min pixel address is 1)| 0x0|
|[15:13]|- |- | -| Reserved|
|[12:0]|RW |VO_DISP_LAYER1_YSTART|Display layer 1 vertical start pixel address (min pixel address is 1)| 0x0|

**VO_DISP_LAYER2_XCTL** <a id="VO_DISP_LAYER2_XCTL"></a><br>
Offset Address: 0xd8  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[15:13]|- |- | -| Reserved|
|[28:16]|RW |VO_DISP_LAYER2_XSTOP |Display layer 2 horizontal start pixel address (min pixel address is 1)| 0x0|
|[15:13]|- |- | -| Reserved|
|[12:0]|RW |VO_DISP_LAYER2_XSTART|Display layer 2 horizontal start pixel address (min pixel address is 1)| 0x0|

**VO_DISP_LAYER2_YCTL** <a id="VO_DISP_LAYER2_YCTL"></a><br>
Offset Address: 0xdc  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[15:13]|- |- | -| Reserved|
|[28:16]|RW |VO_DISP_LAYER2_YSTOP |Display layer 2 vertical start pixel address (min pixel address is 1)| 0x0|
|[15:13]|- |- | -| Reserved|
|[12:0]|RW |VO_DISP_LAYER2_YSTART|Display layer 2 vertical start pixel address (min pixel address is 1)| 0x0|

**VO_DISP_LAYER3_XCTL** <a id="VO_DISP_LAYER3_XCTL"></a><br>
Offset Address: 0xe0  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[15:13]|- |- | -| Reserved|
|[28:16]|RW |VO_DISP_LAYER3_XSTOP |Display layer 3 horizontal start pixel address (min pixel address is 1)| 0x0|
|[15:13]|- |- | -| Reserved|
|[12:0]|RW |VO_DISP_LAYER3_XSTART|Display layer 3 horizontal start pixel address (min pixel address is 1)| 0x0|

**VO_DISP_LAYER3_YCTL** <a id="VO_DISP_LAYER3_YCTL"></a><br>
Offset Address: 0xe4  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[15:13]|- |- | -| Reserved|
|[28:16]|RW |VO_DISP_LAYER3_YSTOP |Display layer 3 vertical start pixel address (min pixel address is 1)| 0x0|
|[15:13]|- |- | -| Reserved|
|[12:0]|RW |VO_DISP_LAYER3_YSTART|Display layer 3 vertical start pixel address (min pixel address is 1)| 0x0|

**VO_DISP_OSD0_XCTL** <a id="VO_DISP_OSD0_XCTL"></a><br>
Offset Address: 0xe8  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[15:13]|- |- | -| Reserved|
|[28:16]|RW |VO_DISP_OSD0_XSTOP |OSD0 (OSD layer) horizontal start pixel address (min pixel address is 1) | 0x0|
|[15:13]|- |- | -| Reserved|
|[12:0]|RW |VO_DISP_OSD0_XSTOP|OSD0 (OSD layer) horizontal stop pixel address (min pixel address is 1)| 0x0|

**VO_DISP_OSD0_YCTL** <a id="VO_DISP_OSD0_YCTL"></a><br>
Offset Address: 0xec  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[15:13]|- |- | -| Reserved|
|[28:16]|RW |VO_DISP_OSD0_YSTOP |OSD0 (OSD layer) vertical start pixel address (min pixel address is 1) | 0x0|
|[15:13]|- |- | -| Reserved|
|[12:0]|RW |VO_DISP_OSD0_YSTOP|OSD0 (OSD layer) vertical stop pixel address (min pixel address is 1)| 0x0|

**VO_DISP_OSD1_XCTL** <a id="VO_DISP_OSD1_XCTL"></a><br>
Offset Address: 0xf0  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[15:13]|- |- | -| Reserved|
|[28:16]|RW |VO_DISP_OSD1_XSTOP |OSD1 (OSD layer) horizontal start pixel address (min pixel address is 1) | 0x0|
|[15:13]|- |- | -| Reserved|
|[12:0]|RW |VO_DISP_OSD1_XSTOP|OSD1 (OSD layer) horizontal stop pixel address (min pixel address is 1)| 0x0|

**VO_DISP_OSD1_YCTL** <a id="VO_DISP_OSD1_YCTL"></a><br>
Offset Address: 0xf4  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[15:13]|- |- | -| Reserved|
|[28:16]|RW |VO_DISP_OSD1_YSTOP |OSD1 (OSD layer) vertical start pixel address (min pixel address is 1) | 0x0|
|[15:13]|- |- | -| Reserved|
|[12:0]|RW |VO_DISP_OSD1_YSTOP|OSD1 (OSD layer) vertical stop pixel address (min pixel address is 1)| 0x0|

**VO_DISP_OSD2_XCTL** <a id="VO_DISP_OSD2_XCTL"></a><br>
Offset Address: 0xf8  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[15:13]|- |- | -| Reserved|
|[28:16]|RW |VO_DISP_OSD2_XSTOP |OSD2 (OSD layer) horizontal start pixel address (min pixel address is 1) | 0x0|
|[15:13]|- |- | -| Reserved|
|[12:0]|RW |VO_DISP_OSD2_XSTOP|OSD2 (OSD layer) horizontal stop pixel address (min pixel address is 1)| 0x0|

**VO_DISP_OSD2_YCTL** <a id="VO_DISP_OSD2_YCTL"></a><br>
Offset Address: 0xfc  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[15:13]|- |- | -| Reserved|
|[28:16]|RW |VO_DISP_OSD2_YSTOP |OSD2 (OSD layer) vertical start pixel address (min pixel address is 1) | 0x0|
|[15:13]|- |- | -| Reserved|
|[12:0]|RW |VO_DISP_OSD2_YSTOP|OSD2 (OSD layer) vertical stop pixel address (min pixel address is 1)| 0x0|

**VO_DISP_OSD3_XCTL** <a id="VO_DISP_OSD3_XCTL"></a><br>
Offset Address: 0x820  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[15:13]|- |- | -| Reserved|
|[28:16]|RW |VO_DISP_OSD3_XSTOP |OSD3 (OSD layer) horizontal start pixel address (min pixel address is 1) | 0x0|
|[15:13]|- |- | -| Reserved|
|[12:0]|RW |VO_DISP_OSD3_XSTOP|OSD3 (OSD layer) horizontal stop pixel address (min pixel address is 1)| 0x0|

**VO_DISP_OSD3_YCTL** <a id="VO_DISP_OSD3_YCTL"></a><br>
Offset Address: 0x824  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[15:13]|- |- | -| Reserved|
|[28:16]|RW |VO_DISP_OSD3_YSTOP |OSD3 (OSD layer) vertical start pixel address (min pixel address is 1) | 0x0|
|[15:13]|- |- | -| Reserved|
|[12:0]|RW |VO_DISP_OSD3_YSTOP|OSD3 (OSD layer) vertical stop pixel address (min pixel address is 1)| 0x0|

**VO_DISP_OSD4_XCTL** <a id="VO_DISP_OSD4_XCTL"></a><br>
Offset Address: 0x828  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[15:13]|- |- | -| Reserved|
|[28:16]|RW |VO_DISP_OSD4_XSTOP |OSD4 (OSD layer) horizontal start pixel address (min pixel address is 1) | 0x0|
|[15:13]|- |- | -| Reserved|
|[12:0]|RW |VO_DISP_OSD4_XSTOP|OSD4 (OSD layer) horizontal stop pixel address (min pixel address is 1)| 0x0|

**VO_DISP_OSD4_YCTL** <a id="VO_DISP_OSD4_YCTL"></a><br>
Offset Address: 0x82c  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[15:13]|- |- | -| Reserved|
|[28:16]|RW |VO_DISP_OSD4_YSTOP |OSD4 (OSD layer) vertical start pixel address (min pixel address is 1) | 0x0|
|[15:13]|- |- | -| Reserved|
|[12:0]|RW |VO_DISP_OSD4_YSTOP|OSD4 (OSD layer) vertical stop pixel address (min pixel address is 1)| 0x0|

**VO_DISP_OSD5_XCTL** <a id="VO_DISP_OSD5_XCTL"></a><br>
Offset Address: 0x830  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[15:13]|- |- | -| Reserved|
|[28:16]|RW |VO_DISP_OSD5_XSTOP |OSD5 (OSD layer) horizontal start pixel address (min pixel address is 1) | 0x0|
|[15:13]|- |- | -| Reserved|
|[12:0]|RW |VO_DISP_OSD5_XSTOP|OSD5 (OSD layer) horizontal stop pixel address (min pixel address is 1)| 0x0|

**VO_DISP_OSD5_YCTL** <a id="VO_DISP_OSD5_YCTL"></a><br>
Offset Address: 0x834  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[15:13]|- |- | -| Reserved|
|[28:16]|RW |VO_DISP_OSD5_YSTOP |OSD5 (OSD layer) vertical start pixel address (min pixel address is 1) | 0x0|
|[15:13]|- |- | -| Reserved|
|[12:0]|RW |VO_DISP_OSD5_YSTOP|OSD5 (OSD layer) vertical stop pixel address (min pixel address is 1)| 0x0|

**VO_DISP_OSD6_XCTL** <a id="VO_DISP_OSD6_XCTL"></a><br>
Offset Address: 0x838  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[15:13]|- |- | -| Reserved|
|[28:16]|RW |VO_DISP_OSD6_XSTOP |OSD6 (OSD layer) horizontal start pixel address (min pixel address is 1) | 0x0|
|[15:13]|- |- | -| Reserved|
|[12:0]|RW |VO_DISP_OSD6_XSTOP|OSD6 (OSD layer) horizontal stop pixel address (min pixel address is 1)| 0x0|

**VO_DISP_OSD6_YCTL** <a id="VO_DISP_OSD6_YCTL"></a><br>
Offset Address: 0x83c  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[15:13]|- |- | -| Reserved|
|[28:16]|RW |VO_DISP_OSD6_YSTOP |OSD6 (OSD layer) vertical start pixel address (min pixel address is 1) | 0x0|
|[15:13]|- |- | -| Reserved|
|[12:0]|RW |VO_DISP_OSD6_YSTOP|OSD6 (OSD layer) vertical stop pixel address (min pixel address is 1)| 0x0|

**VO_DISP_OSD7_XCTL** <a id="VO_DISP_OSD7_XCTL"></a><br>
Offset Address: 0x840  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[15:13]|- |- | -| Reserved|
|[28:16]|RW |VO_DISP_OSD7_XSTOP |OSD7 (OSD layer) horizontal start pixel address (min pixel address is 1) | 0x0|
|[15:13]|- |- | -| Reserved|
|[12:0]|RW |VO_DISP_OSD7_XSTOP|OSD7 (OSD layer) horizontal stop pixel address (min pixel address is 1)| 0x0|

**VO_DISP_OSD7_YCTL** <a id="VO_DISP_OSD7_YCTL"></a><br>
Offset Address: 0x844  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[15:13]|- |- | -| Reserved|
|[28:16]|RW |VO_DISP_OSD7_YSTOP |OSD7 (OSD layer) vertical start pixel address (min pixel address is 1) | 0x0|
|[15:13]|- |- | -| Reserved|
|[12:0]|RW |VO_DISP_OSD7_YSTOP|OSD7 (OSD layer) vertical stop pixel address (min pixel address is 1)| 0x0|

**VO_DISP_HSYNC_CTL** <a id="VO_DISP_HSYNC_CTL"></a><br>
Offset Address: 0x100  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[15:13]|- |- | -| Reserved|
|[28:16]|RW |VO_DISP_HSYNC_STOP |Horizontal stop pixel position of Hsync (min pixel address is 1) | 0x0|
|[15:13]|- |- | -| Reserved|
|[12:0]|RW |VO_DISP_HSYNC_START|Horizontal start pixel position of Hsync (min pixel address is 1)| 0x0|

**VO_DISP_HSYNC1_CTL** <a id="VO_DISP_HSYNC1_CTL"></a><br>
Offset Address: 0x104  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[15:13]|- |- | -| Reserved|
|[28:16]|RW |VO_DISP_HSYNC1_STOP |Horizontal stop pixel position of Hsync1 (min pixel address is 1) | 0x0|
|[15:13]|- |- | -| Reserved|
|[12:0]|RW |VO_DISP_HSYNC1_START|Horizontal start pixel position of Hsync1 (min pixel address is 1)| 0x0|

**VO_DISP_VSYNC1_CTL** <a id="VO_DISP_VSYNC1_CTL"></a><br>
Offset Address: 0x108  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[15:13]|- |- | -| Reserved|
|[28:16]|RW |VO_DISP_VSYNC1_STOP |Vertical  stop pixel position of Vsync1 (min line address is VO_DISP_VCNT_BIT0) | 0x0|
|[15:13]|- |- | -| Reserved|
|[12:0]|RW |VO_DISP_VSYNC1_START|Vertical  start pixel position of Vsync1 (min line address is VO_DISP_VCNT_BIT0)| 0x0|

**VO_DISP_HSYNC2_CTL** <a id="VO_DISP_HSYNC2_CTL"></a><br>
Offset Address: 0x10c  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[15:13]|- |- | -| Reserved|
|[28:16]|RW |VO_DISP_HSYNC2_STOP |Horizontal stop pixel position of Hsync2 (min pixel address is 1) | 0x0|
|[15:13]|- |- | -| Reserved|
|[12:0]|RW |VO_DISP_HSYNC2_START|Horizontal start pixel position of Hsync2 (min pixel address is 1)| 0x0|

**VO_DISP_VSYNC2_CTL** <a id="VO_DISP_VSYNC2_CTL"></a><br>
Offset Address: 0x110  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[15:13]|- |- | -| Reserved|
|[28:16]|RW |VO_DISP_VSYNC2_STOP |Vertical start line position of Vsync2(min line address is VO_DISP_VCNT_BIT0)| 0x0|
|[15:13]|- |- | -| Reserved|
|[12:0]|RW |VO_DISP_VSYNC2_START|Vertical start line position of Vsync2(min line address is VO_DISP_VCNT_BIT0)| 0x0|

**VO_DISP_CTL** <a id="VO_DISP_CTL"></a><br>
Offset Address: 0x114  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:24]|- |- | -| Reserved|
|[23:16]|RW |VO_FRAME_SYNC_DLY |Offset line number of frame reset for sync between two display control, when two display output are supported.| 0x2|
|[15:10]|- |- | -| Reserved|
|[9:8]|RW |VO_DISP_2NDF_OFFSET |Offset line number of second field, when display in interlaced output mode.| 0x2|
|[7:1]|- |- | -| Reserved|
|[0]|RW |VO_DISP_VCNT_BIT0|When ‘1’, Display line cnt start line number is 1.When ‘0’, Display line cnt start line number is 0.| 0x0|

**VO_DISP_ENABLE** <a id="VO_DISP_ENABLE"></a><br>
Offset Address: 0x118  Total Reset Value: 0x10001<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:17]|- |- | -| Reserved|
|[16]|RW |VO_DISP_DISABLE|When ‘1’, display output is disable.| 0x0|
|[15:12]|- |- | -| Reserved|
|[11]|RW |VO_DISP_OSD7_EN|When ‘1’, osd7  display enable.| 0x0|
|[10]|RW |VO_DISP_OSD6_EN|When ‘1’, osd6  display enable.| 0x0|
|[9]|RW |VO_DISP_OSD5_EN|When ‘1’, osd5  display enable.| 0x0|
|[8]|RW |VO_DISP_OSD4_EN|When ‘1’, osd4  display enable.| 0x0|
|[7]|RW |VO_DISP_OSD3_EN|When ‘1’, osd3  display enable.| 0x0|
|[6]|RW |VO_DISP_OSD2_EN|When ‘1’, osd2  display enable.| 0x0|
|[5]|RW |VO_DISP_OSD1_EN|When ‘1’, osd1  display enable.| 0x0|
|[4]|RW |VO_DISP_OSD0_EN|When ‘1’, osd0  display enable.| 0x0|
|[3]|RW |VO_DISP_LAYER3_EN|When ‘1’, layer 3 display enable.| 0x0|
|[2]|RW |VO_DISP_LAYER2_EN|When ‘1’, layer 2 display enable.| 0x0|
|[1]|RW |VO_DISP_LAYER1_EN|When ‘1’, layer 1 display enable.| 0x0|
|[0]|RW |VO_DISP_LAYER0_EN|When ‘1’, layer 0 display enable.| 0x1|

**VO_DISP_SIZE** <a id="VO_DISP_SIZE"></a><br>
Offset Address: 0x11c Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:29]|- |- | -| Reserved|
|[28:16]|RW |VO_DISP_VSIZE |Horizontal size of display frame, total horizontal count.| 0x0|
|[15:13]|- |- | -| Reserved|
|[12:0]|RW |VO_DISP_HSIZE|Vertical size of display frame, total vertical count.| 0x0|

**VO_LAYER0_CTL** <a id="VO_LAYER0_CTL"></a><br>
Offset Address: 0x140  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:1]|- |- | -| Reserved|
|[0]|RW |VO_LAYER0_ENABLE|When ‘1’, layer 0 is enable When ‘0’, layer 0 is disable| 0x0|

**VO_LAYER0_SCALE_BLENTH** <a id="VO_LAYER0_SCALE_BLENTH"></a><br>
Offset Address: 0x144  Total Reset Value: 0xf<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:4]|- |- | -| Reserved|
|[3:0]|RW |VO_LAYER0_SCALE_BLENTH|DMA burst length of layer 0 scale line memory 0~4(min length is 0)| 0xf|

**VO_LAYER0_IMG_IN_PIX_SIZE** <a id="VO_LAYER0_IMG_IN_PIX_SIZE"></a><br>
Offset Address: 0x15c  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:29]|- |- | -| Reserved|
|[28:16]|RW |VO_LAYER0_IMG_IN_PIX_VSIZE |Actual reading Vertical line size of layer 0 source, in line unit. For example, reading image of 800x600, this field is 599. | 0x0|
|[15:13]|- |- | -| Reserved|
|[12:0]|RW |VO_LAYER0_IMG_IN_PIX_HSIZE|Actual reading horizontal size of layer 0 source, in pixel unit. For example, reading image size of 800x600, this field is 799.| 0x0|

**VO_LAYER0_IMG_OUT_PIX_SIZE** <a id="VO_LAYER0_IMG_OUT_PIX_SIZE"></a><br>
Offset Address: 0x160  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:29]|- |- | -| Reserved|
|[28:16]|RW |- |Vertical line size of layer 0 scaler output. As example, for image of 800x600, is 599. | 0x0|
|[15:13]|- |- | -| Reserved|
|[12:0]|RW |VO_LAYER0_IMG_OUT_PIX_HSIZE |Horizontal size in pixel of layer 0 scaler output. As example, for image of 800x600, is 799.| 0x0|

**VO_LAYER0_IMG_IN_STRIDE** <a id="VO_LAYER0_IMG_IN_STRIDE"></a><br>
Offset Address: 0x164  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:29]|- |- | -| Reserved|
|[28:16]|RW |VO_LAYER0_IMG_IN_VSIZE |Vertical line size of layer 0 image in DDR.| 0x0|
|[15:13]|- |- | -| Reserved|
|[12:0]|RW |VO_LAYER0_IMG_IN_HSTRIDE|Horizontal stride of layer 0 image in DDR, in double word(8-pixel).As example, for image of 800x600, this field is 99. (800/8 – 1)| 0x0|

**VO_LAYER0_IMG_IN_OFFSET** <a id="VO_LAYER0_IMG_IN_OFFSET"></a><br>
Offset Address: 0x16c  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:29]|- |- | -| Reserved|
|[28:16]|RW |VO_LAYER0_IMG_IN_VSIZE |Vertical offset line number relative to start line (0) of layer 0 input image.| 0x0|
|[15:13]|- |- | -| Reserved|
|[12:0]|RW |VO_LAYER0_IMG_IN_HOFFSET|Horizontal offset in double word(8-pixel) relative to start address(0) of layer 0 input image.| 0x0|

**VO_LAYER0_VSCALE_STEP** <a id="VO_LAYER0_VSCALE_STEP"></a><br>
Offset Address: 0x174  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:29]|- |- | -| Reserved|
|[28:16]|RW |VO_LAYER0_VSCALE_DSTEP |Decimal part of vertical scale ratio.As example, for scale ratio of 2.25, it is 0.25 * 2^16. And, scale ratio = in size /out size.| 0x0|
|[15:13]|- |- | -| Reserved|
|[12:0]|RW |VO_LAYER0_VSCALE_PSTEP|Integer part of vertical scale ratio. As example, for scale ratio of 2.25, it is 2. And, scale ratio = in size /out size.| 0x0|

**VO_LAYER0_VSCALE_ST_PSTEP** <a id="VO_LAYER0_VSCALE_ST_PSTEP"></a><br>
Offset Address: 0x178  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:16]|- |- | -| Reserved|
|[15:0]|RW |VO_LAYER0_VSCALE_ST_PSTEP|Start phase of first line position of vertical scale output. It is used to indicate relative position between line1 and line2(4 taps) in input image, when scaler calculates first output line. Min value is ‘0’, Max value is 2^16 -1.| 0x0|

**VO_LAYER0_HSCALE_STEP** <a id="VO_LAYER0_HSCALE_STEP"></a><br>
Offset Address: 0x17c  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:16]|RW |VO_LAYER0_HSCALE_DSTEP |Decimal part of horizontal scale ratio.As example, for scale ratio of 2.25, it is 0.25 * 2^16. And, scale ratio= in size /out size.| 0x0|
|[15:8]|- |- | -| Reserved|
|[7:0]|RW |VO_LAYER0_HSCALE_PSTEP|Integer part of horizontal scale ratio. As example, for scale ratio of 2.25, it is 2. And, scale ratio = in size /out size.| 0x0|

**VO_LAYER0_HSCALE_ST_PSTEP** <a id="VO_LAYER0_HSCALE_ST_PSTEP"></a><br>
Offset Address: 0x180  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:16]|- |- | -| Reserved|
|[15:0]|RW |VO_LAYER0_HSCALE_ST_PSTEP|Start phase of first pixel position of horizontal scale output. It is used to indicate relative position between pixel3 and pixel4(8 taps) in input image, when scaler calculates first output pixel.Min value is ‘0’, Max value is 2^16 -1.| 0x0|

**VO_LAYER0_ADDR_SEL_MODE** <a id="VO_LAYER0_ADDR_SEL_MODE"></a><br>
Offset Address: 0x184  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:13]|- |- | -| Reserved|
|[12]|RW |VO_LAYER0_ADDR_FLAG |Indicate which address set is current frame used | 0x0|
|[11:9]|- |- | -| Reserved|
|[8]|RW |VO_LAYER0_ADDR_BASE1_MASK |0 : hw is NOT allowed to read base1,not start or repeat base0<br>1 :hw is allowed to read base1| 0x0|
|[7:5]|- |- | -| Reserved|
|[4]|RW |VO_LAYER0_ADDR_BASE0_MASK |0 : hw is NOT allowed to read base0,not start or repeat base1<br>1 :hw is allowed to read base0| 0x0|
|[3:1]|- |- | -| Reserved|
|[0]|RW |VO_LAYER0_ADDR_SEL_MODE|0: video layer 0 read buffer base0 and base1, Hw switch the pingpang address automatically.<br>1: video layer 0 read buffer base0 and base1, Hw switch the pingpang address according to register VO_LAYER0_ADDR_BASE0_MASK and VO_LAYER0_ADDR_BASE1_MASK| 0x0|

**VO_LAYER2_CTL** <a id="VO_LAYER2_CTL"></a><br>
Offset Address: 0x200  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:29]|- |- | -| Reserved|
|[28]|RW |VO_LAYER2_UV_SWAP|Toggle this flag to swap cb cr output channel| 0x0|
|[27:19]|- |- | -| Reserved|
|[18:16]|RW |VO_LAYER2_ENDIAN_MODE_UV|UV data input endian (64-bit input for example) 0: U2 V2 U3 V3 U0 V0 U1 V1<br>1: V2 U2 V3 U3 V0 U0 V1 U1<br>2: U3 V3 U2 V2 U1 V1 U0 V0<br>3: V3 U3 V2 U2 V1 U1 V0 U0<br>4: U0 V0 U1 V1 U2 V2 U3 V3<br>5: V0 U0 V1 U1 V2 U2 V3 U3<br>6: U1 V1 U0 V0 U3 V3 U2 V2<br>7: V1 U1 V0 U0 V3 U3 V2 U2| 0x3|
|[15:14]|- |- | -| Reserved|
|[13:12]|RW |VO_LAYER2_ENDI AN_MODE_Y|Y data input endian (64-bit input for example) <br> 0: Y4 Y5 Y6 Y7 Y0 Y1 Y2 Y3 <br>1: Y7 Y6 Y5 Y4 Y3 Y2 Y1 Y0 <br>2: Y0 Y1 Y2 Y3 Y4 Y5 Y6 Y7 <br>3: Y3 Y2 Y1 Y0 Y7 Y6 Y5 Y4| 0x1|
|[11:9]|- |- | -| Reserved|
|[8]|RW |VO_LAYER2_YUV420_EN|Set to ‘1’, when layer 2 image is YUV4:2:0 format.| 0x0|
|[7:5]|- |- | -| Reserved|
|[4]|RW |VO_LAYER2_YUV422_EN|Set to ‘1’, when layer 2 image is YUV4:2:2 format.| 0x0|
|[3:1]|- |- | -| Reserved|
|[0]|RW |VO_LAYER2_EN|When ‘1’, layer 2 is enabled.When ‘0’, layer 2 is disabled.| 0x0|

**VO_LAYER2_IMG_IN_BADDR0_Y** <a id="VO_LAYER2_IMG_IN_BADDR0_Y"></a><br>
Offset Address: 0x204  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |VO_LAER2_IMG_IN_BADDR_Y |Layer 2 Y frame base address of input image| 0x0|

**VO_LAYER2_IMG_IN_BADDR0_UV** <a id="VO_LAYER2_IMG_IN_BADDR0_UV"></a><br>
Offset Address: 0x208  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |VO_LAER2_IMG_IN_BADDR_UV |Layer 2 UV frame base address of input image| 0x0|

**VO_LAYER2_IMG_IN_BADDR1_Y** <a id="VO_LAYER2_IMG_IN_BADDR1_Y"></a><br>
Offset Address: 0x20c  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |VO_LAER2_IMG_IN_BADDR_Y |Layer 2 Y frame base address of input image| 0x0|

**VO_LAYER2_IMG_IN_BADDR1_UV** <a id="VO_LAYER2_IMG_IN_BADDR1_UV"></a><br>
Offset Address: 0x210  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |VO_LAER2_IMG_IN_BADDR_UV |Layer 2 UV frame base address of input image| 0x0|

**VO_LAYER2_IMG_IN_OFFSET** <a id="VO_LAYER2_IMG_IN_OFFSET"></a><br>
Offset Address: 0x214  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:29]|- |- | -| Reserved|
|[28:16]|RW |VO_LAYER2_IMG_IN_VSIZE |Vertical offset line number relative to start line (0) of layer 2 input image.| 0x0|
|[15:13]|- |- | -| Reserved|
|[12:0]|RW |VO_LAYER2_IMG_IN_HOFFSET|Horizontal offset in double word(8-pixel) relative to start address(0) of layer 2 input image.| 0x0|

**VO_LAYER2_IMG_IN_BLENTH** <a id="VO_LAYER2_IMG_IN_BLENTH"></a><br>
Offset Address: 0x218  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:4]|- |- | -| Reserved|
|[3:0]|RW |VO_LAYER2_IMG_IN_BLENTH|Layer 2 DMA burst length| 0x0|

**VO_LAYER2_IMG_IN_STRIDE** <a id="VO_LAYER2_IMG_IN_STRIDE"></a><br>
Offset Address: 0x21c  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:29]|- |- | -| Reserved|
|[28:16]|RW |VO_LAYER2_IMG_IN_VSIZE |Vertical line size of layer 2 image in DDR.| 0x0|
|[15:13]|- |- | -| Reserved|
|[12:0]|RW |VO_LAYER2_IMG_IN_HSTRIDE|Horizontal stride of layer 2 image in DDR, in double word(8-pixel).As example, for image of 800x600, this field is 99. (800/8 – 1)| 0x0|

**VO_LAYER2_IMG_IN_PIX_SIZE** <a id="VO_LAYER2_IMG_IN_PIX_SIZE"></a><br>
Offset Address: 0x220  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:29]|- |- | -| Reserved|
|[28:16]|RW |VO_LAYER2_IMG_IN_VSIZE |Actually reading vertical size of layer 2 image, in line unit. As example, for image of 800x600, is 599. | 0x0|
|[15:13]|- |- | -| Reserved|
|[12:0]|RW |VO_LAYER2_IMG_IN_PIX_HSIZE|Actually reading horizontal size of layer 2 image, in pixel unit. As example, for image of 800x600, is 799.| 0x0|

**VO_LAYER2_ADDR_SEL_MODE** <a id="VO_LAYER2_ADDR_SEL_MODE"></a><br>
Offset Address: 0x224  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:13]|- |- | -| Reserved|
|[12]|RW |VO_LAYER2_ADDR_FLAG |Indicate which address set is current frame used | 0x0|
|[11:9]|- |- | -| Reserved|
|[8]|RW |VO_LAYER2_ADDR_BASE1_MASK |0 : hw is NOT allowed to read base1,not start or repeat base0<br>1 :hw is allowed to read base1| 0x0|
|[7:5]|- |- | -| Reserved|
|[4]|RW |VO_LAYER2_ADDR_BASE0_MASK |0 : hw is NOT allowed to read base0,not start or repeat base1<br>1 :hw is allowed to read base0| 0x0|
|[3:1]|- |- | -| Reserved|
|[0]|RW |VO_LAYER2_ADDR_SEL_MODE|0: video layer 2 read buffer base0 and base1, Hw switch the pingpang address automatically.<br>1: video layer 2 read buffer base0 and base1, Hw switch the pingpang address according to register VO_LAYER2_ADDR_BASE0_MASK and VO_LAYER2_ADDR_BASE1_MASK| 0x0|

**VO_LAYER3_CTL** <a id="VO_LAYER3_CTL"></a><br>
Offset Address: 0x240  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:29]|- |- | -| Reserved|
|[28]|RW |VO_LAYER3_UV_SWAP|Toggle this flag to swap cb cr output channel| 0x0|
|[27:19]|- |- | -| Reserved|
|[18:16]|RW |VO_LAYER3_ENDIAN_MODE_UV|UV data input endian (64-bit input for example) 0: U2 V2 U3 V3 U0 V0 U1 V1<br>1: V2 U2 V3 U3 V0 U0 V1 U1<br>2: U3 V3 U2 V2 U1 V1 U0 V0<br>3: V3 U3 V2 U2 V1 U1 V0 U0<br>4: U0 V0 U1 V1 U2 V2 U3 V3<br>5: V0 U0 V1 U1 V2 U2 V3 U3<br>6: U1 V1 U0 V0 U3 V3 U2 V2<br>7: V1 U1 V0 U0 V3 U3 V2 U2| 0x3|
|[15:14]|- |- | -| Reserved|
|[13:12]|RW |VO_LAYER3_ENDI AN_MODE_Y|Y data input endian (64-bit input for example) <br> 0: Y4 Y5 Y6 Y7 Y0 Y1 Y2 Y3 <br>1: Y7 Y6 Y5 Y4 Y3 Y2 Y1 Y0 <br>2: Y0 Y1 Y2 Y3 Y4 Y5 Y6 Y7 <br>3: Y3 Y2 Y1 Y0 Y7 Y6 Y5 Y4| 0x1|
|[11:9]|- |- | -| Reserved|
|[8]|RW |VO_LAYER3_YUV420_EN|Set to ‘1’, when layer 3 image is YUV4:2:0 format.| 0x0|
|[7:5]|- |- | -| Reserved|
|[4]|RW |VO_LAYER3_YUV422_EN|Set to ‘1’, when layer 3 image is YUV4:2:2 format.| 0x0|
|[3:1]|- |- | -| Reserved|
|[0]|RW |VO_LAYER3_EN|When ‘1’, layer 3 is enabled.When ‘0’, layer 2 is disabled.| 0x0|

**VO_LAYER3_IMG_IN_BADDR0_Y** <a id="VO_LAYER3_IMG_IN_BADDR0_Y"></a><br>
Offset Address: 0x244  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |VO_LAER3_IMG_IN_BADDR_Y |Layer 3 Y frame base address of input image| 0x0|

**VO_LAYER3_IMG_IN_BADDR0_UV** <a id="VO_LAYER3_IMG_IN_BADDR0_UV"></a><br>
Offset Address: 0x248  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |VO_LAER3_IMG_IN_BADDR_UV |Layer 3 UV frame base address of input image| 0x0|

**VO_LAYER3_IMG_IN_BADDR1_Y** <a id="VO_LAYER3_IMG_IN_BADDR1_Y"></a><br>
Offset Address: 0x24c  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |VO_LAER3_IMG_IN_BADDR_Y |Layer 3 Y frame base address of input image| 0x0|

**VO_LAYER3_IMG_IN_BADDR1_UV** <a id="VO_LAYER3_IMG_IN_BADDR1_UV"></a><br>
Offset Address: 0x250  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |VO_LAER3_IMG_IN_BADDR_UV |Layer 3 UV frame base address of input image| 0x0|

**VO_LAYER3_IMG_IN_OFFSET** <a id="VO_LAYER3_IMG_IN_OFFSET"></a><br>
Offset Address: 0x254  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:29]|- |- | -| Reserved|
|[28:16]|RW |VO_LAYER3_IMG_IN_VSIZE |Vertical offset line number relative to start line (0) of layer 3 input image.| 0x0|
|[15:13]|- |- | -| Reserved|
|[12:0]|RW |VO_LAYER3_IMG_IN_HOFFSET|Horizontal offset in double word(8-pixel) relative to start address(0) of layer 3 input image.| 0x0|

**VO_LAYER3_IMG_IN_BLENTH** <a id="VO_LAYER3_IMG_IN_BLENTH"></a><br>
Offset Address: 0x258  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:4]|- |- | -| Reserved|
|[3:0]|RW |VO_LAYER3_IMG_IN_BLENTH|Layer 3 DMA burst length| 0x0|

**VO_LAYER3_IMG_IN_STRIDE** <a id="VO_LAYER3_IMG_IN_STRIDE"></a><br>
Offset Address: 0x25c  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:29]|- |- | -| Reserved|
|[28:16]|RW |VO_LAYER3_IMG_IN_VSIZE |Vertical line size of layer 3 image in DDR.| 0x0|
|[15:13]|- |- | -| Reserved|
|[12:0]|RW |VO_LAYER3_IMG_IN_HSTRIDE|Horizontal stride of layer 3 image in DDR, in double word(8-pixel).As example, for image of 800x600, this field is 99. (800/8 – 1)| 0x0|

**VO_LAYER3_IMG_IN_PIX_SIZE** <a id="VO_LAYER3_IMG_IN_PIX_SIZE"></a><br>
Offset Address: 0x260  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:29]|- |- | -| Reserved|
|[28:16]|RW |VO_LAYER3_IMG_IN_VSIZE |Actually reading vertical size of layer 3 image, in line unit. As example, for image of 800x600, is 599. | 0x0|
|[15:13]|- |- | -| Reserved|
|[12:0]|RW |VO_LAYER3_IMG_IN_PIX_HSIZE|Actually reading horizontal size of layer 3 image, in pixel unit. As example, for image of 800x600, is 799.| 0x0|

**VO_LAYER3_ADDR_SEL_MODE** <a id="VO_LAYER3_ADDR_SEL_MODE"></a><br>
Offset Address: 0x264  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:13]|- |- | -| Reserved|
|[12]|RW |VO_LAYER3_ADDR_FLAG |Indicate which address set is current frame used | 0x0|
|[11:9]|- |- | -| Reserved|
|[8]|RW |VO_LAYER3_ADDR_BASE1_MASK |0 : hw is NOT allowed to read base1,not start or repeat base0<br>1 :hw is allowed to read base1| 0x0|
|[7:5]|- |- | -| Reserved|
|[4]|RW |VO_LAYER3_ADDR_BASE0_MASK |0 : hw is NOT allowed to read base0,not start or repeat base1<br>1 :hw is allowed to read base0| 0x0|
|[3:1]|- |- | -| Reserved|
|[0]|RW |VO_LAYER3_ADDR_SEL_MODE|0: video layer 3 read buffer base0 and base1, Hw switch the pingpang address automatically.<br>1: video layer 2 read buffer base0 and base1, Hw switch the pingpang address according to register VO_LAYER3_ADDR_BASE0_MASK and VO_LAYER3_ADDR_BASE1_MASK| 0x0|

**VO_DISP_OSD0_INFO** <a id="VO_DISP_OSD0_INFO"></a><br>
Offset Address: 0x280  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:7]|- |- | -| Reserved|
|[6:4]|RW |ALPHA_TPYE|when 0: Alpha data is a fixed value. when 1: Alpha data is at alpha data block in L2_ALPHA_ADDR. when 2: Alpha data interval is aligned with R channel of OSD when 3: Alpha data interval is aligned with G channel of OSD when 4: Alpha data interval is aligned with B channel of OSD when 5: Alpha data interval is aligned with Alpha Channel of OSD for OSD type is 3, 4, and 5.|0x0|
|[3:0]|RW |OSD_TYPE|when 0: RGB-24bit<br>when 1: Monochrome-8-bit<br>when 2: RGB-16-bit (565)<br>when 3: RGB-32-bit<br>when 4: RGB4444<br>when 5: RGB1555<br>In mode 2, {R, G, B} value is { RGB-16-bit [15:11],3'b100, RGB-16-bit [10:5],2'b10, RGB-16-bit [4:0],3'b100}<br>In mode of 3, 4, 5, the alpha value is at the highest bits of one pixel. <br>In mode 4, A,R,G,B value is { RGB4444[15:12], 4’b1000},{ RGB4444[11:8], 4’b1000}, { RGB4444[7:4], 4’b1000}, { RGB4444[3:0], 4’b1000}.<br>In mode 5, alpha value is 8’hFF if MSB of RGB1555 is 1 or it is 8’h00.| 0x0|

**VO_DISP_OSD0_SIZE** <a id="VO_DISP_OSD0_SIZE"></a><br>
Offset Address: 0x284  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:16]|RW |OSD_HEIGHT|OSD image height (in unit of pixel)|0x0|
|[15:0]|RW |OSD_WIDTH|OSD image width (in unit of pixel)| 0x0|

**VO_DISP_OSD0_VLU_ADDR0** <a id="VO_DISP_OSD0_VLU_ADDR0"></a><br>
Offset Address: 0x288  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |VO_DISP_OSD_VLU_ADDR|OSD RGB image base address in DDR (should be 8-byte aligned and must be start address of new pixel). | 0x0|

**VO_DISP_OSD0_ALP_ADDR0** <a id="VO_DISP_OSD0_ALP_ADDR0"></a><br>
Offset Address: 0x28c  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |VO_DISP_OSD_ALP_ADDR|OSD ALPHA image base address in DDR (should be 8-byte aligned and must be start address of new pixel). | 0x0|

**VO_DISP_OSD0_VLU_ADDR1** <a id="VO_DISP_OSD0_VLU_ADDR1"></a><br>
Offset Address: 0x290  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |VO_DISP_OSD_VLU_ADDR|OSD RGB image base address in DDR (should be 8-byte aligned and must be start address of new pixel). | 0x0|

**VO_DISP_OSD0_ALP_ADDR1** <a id="VO_DISP_OSD0_ALP_ADDR1"></a><br>
Offset Address: 0x294  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |VO_DISP_OSD_ALP_ADDR|OSD ALPHA image base address in DDR (should be 8-byte aligned and must be start address of new pixel). | 0x0|

**VO_DISP_OSD0_DMA_CTRL** <a id="VO_DISP_OSD0_DMA_CTRL"></a><br>
Offset Address: 0x298  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:7]|- |- | -| Reserved|
|[6]|RW |RGB_REV|0: mem[OSD_ADDR] is R<br>1: mem[OSD_ADDR] is B| 0x7|
|[5:4]|RW |DMA_MAP|DMA data map manually in a d-word (32-bit) by byte (8-bit). 00: original order<br>10: 1-2-3-4 to 2-1-4-3<br> 11: 1-2-3-4 to 4-3-2-1| 0x0|
|[3:0]|RW |DMA_REQUEST_LENGHT|Beat number for DMA read request is [DMA request length] + 1.| 0x7|

**VO_DISP_OSD0_STRIDE** <a id="VO_DISP_OSD0_STRIDE"></a><br>
Offset Address: 0x29c  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:16]|RW |VO_DISP_ALP_STRIDE|ALPHA stride in unit of 8-byte for each pixel line| 0x0|
|[15:0]|RW |VO_DISP_OSD_STRIDE|OSD stride in 8-byte unit for each pixel line| 0x0|

**VO_OSD0_ADDR_SEL_MODE** <a id="VO_OSD0_ADDR_SEL_MODE"></a><br>
Offset Address: 0x2a0  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:13]|- |- | -| Reserved|
|[12]|RW |VO_OSD0_ADDR_FLAG |Indicate which address set is current frame used | 0x0|
|[11:9]|- |- | -| Reserved|
|[8]|RW |VO_OSD0_ADDR_BASE1_MASK |0 : hw is NOT allowed to read base1,not start or repeat base0<br>1 :hw is allowed to read base1| 0x0|
|[7:5]|- |- | -| Reserved|
|[4]|RW |VO_OSD0_ADDR_BASE0_MASK |0 : hw is NOT allowed to read base0,not start or repeat base1<br>1 :hw is allowed to read base0| 0x0|
|[3:1]|- |- | -| Reserved|
|[0]|RW |VO_OSD0_ADDR_SEL_MODE|0: video OSD0 read buffer base0 and base1, Hw switch the pingpang address automatically.<br>1: video OSD0 read buffer base0 and base1, Hw switch the pingpang address according to register VO_OSD0_ADDR_BASE0_MASK and VO_OSD0_ADDR_BASE1_MASK| 0x0|

**VO_DISP_OSD0_INFO** <a id="VO_DISP_OSD0_INFO"></a><br>
Offset Address: 0x280  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:7]|- |- | -| Reserved|
|[6:4]|RW |ALPHA_TPYE|when 0: Alpha data is a fixed value. when 1: Alpha data is at alpha data block in L2_ALPHA_ADDR. when 2: Alpha data interval is aligned with R channel of OSD when 3: Alpha data interval is aligned with G channel of OSD when 4: Alpha data interval is aligned with B channel of OSD when 5: Alpha data interval is aligned with Alpha Channel of OSD for OSD type is 3, 4, and 5.|0x0|
|[3:0]|RW |OSD_TYPE|when 0: RGB-24bit<br>when 1: Monochrome-8-bit<br>when 2: RGB-16-bit (565)<br>when 3: RGB-32-bit<br>when 4: RGB4444<br>when 5: RGB1555<br>In mode 2, {R, G, B} value is { RGB-16-bit [15:11],3'b100, RGB-16-bit [10:5],2'b10, RGB-16-bit [4:0],3'b100}<br>In mode of 3, 4, 5, the alpha value is at the highest bits of one pixel. <br>In mode 4, A,R,G,B value is { RGB4444[15:12], 4’b1000},{ RGB4444[11:8], 4’b1000}, { RGB4444[7:4], 4’b1000}, { RGB4444[3:0], 4’b1000}.<br>In mode 5, alpha value is 8’hFF if MSB of RGB1555 is 1 or it is 8’h00.| 0x0|

**VO_DISP_OSD0_SIZE** <a id="VO_DISP_OSD0_SIZE"></a><br>
Offset Address: 0x284  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:16]|RW |OSD_HEIGHT|OSD image height (in unit of pixel)|0x0|
|[15:0]|RW |OSD_WIDTH|OSD image width (in unit of pixel)| 0x0|

**VO_DISP_OSD0_VLU_ADDR0** <a id="VO_DISP_OSD0_VLU_ADDR0"></a><br>
Offset Address: 0x288  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |VO_DISP_OSD_VLU_ADDR|OSD RGB image base address in DDR (should be 8-byte aligned and must be start address of new pixel). | 0x0|

**VO_DISP_OSD0_ALP_ADDR0** <a id="VO_DISP_OSD0_ALP_ADDR0"></a><br>
Offset Address: 0x28c  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |VO_DISP_OSD_ALP_ADDR|OSD ALPHA image base address in DDR (should be 8-byte aligned and must be start address of new pixel). | 0x0|

**VO_DISP_OSD0_VLU_ADDR1** <a id="VO_DISP_OSD0_VLU_ADDR1"></a><br>
Offset Address: 0x290  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |VO_DISP_OSD_VLU_ADDR|OSD RGB image base address in DDR (should be 8-byte aligned and must be start address of new pixel). | 0x0|

**VO_DISP_OSD0_ALP_ADDR1** <a id="VO_DISP_OSD0_ALP_ADDR1"></a><br>
Offset Address: 0x294  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |VO_DISP_OSD_ALP_ADDR|OSD ALPHA image base address in DDR (should be 8-byte aligned and must be start address of new pixel). | 0x0|

**VO_DISP_OSD0_DMA_CTRL** <a id="VO_DISP_OSD0_DMA_CTRL"></a><br>
Offset Address: 0x298  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:7]|- |- | -| Reserved|
|[6]|RW |RGB_REV|0: mem[OSD_ADDR] is R<br>1: mem[OSD_ADDR] is B| 0x7|
|[5:4]|RW |DMA_MAP|DMA data map manually in a d-word (32-bit) by byte (8-bit). 00: original order<br>10: 1-2-3-4 to 2-1-4-3<br> 11: 1-2-3-4 to 4-3-2-1| 0x0|
|[3:0]|RW |DMA_REQUEST_LENGHT|Beat number for DMA read request is [DMA request length] + 1.| 0x7|

**VO_DISP_OSD0_STRIDE** <a id="VO_DISP_OSD0_STRIDE"></a><br>
Offset Address: 0x29c  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:16]|RW |VO_DISP_ALP_STRIDE|ALPHA stride in unit of 8-byte for each pixel line| 0x0|
|[15:0]|RW |VO_DISP_OSD_STRIDE|OSD stride in 8-byte unit for each pixel line| 0x0|

**VO_OSD0_ADDR_SEL_MODE** <a id="VO_OSD0_ADDR_SEL_MODE"></a><br>
Offset Address: 0x2a0  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:13]|- |- | -| Reserved|
|[12]|RW |VO_OSD0_ADDR_FLAG |Indicate which address set is current frame used | 0x0|
|[11:9]|- |- | -| Reserved|
|[8]|RW |VO_OSD0_ADDR_BASE1_MASK |0 : hw is NOT allowed to read base1,not start or repeat base0<br>1 :hw is allowed to read base1| 0x0|
|[7:5]|- |- | -| Reserved|
|[4]|RW |VO_OSD0_ADDR_BASE0_MASK |0 : hw is NOT allowed to read base0,not start or repeat base1<br>1 :hw is allowed to read base0| 0x0|
|[3:1]|- |- | -| Reserved|
|[0]|RW |VO_OSD0_ADDR_SEL_MODE|0: video OSD0 read buffer base0 and base1, Hw switch the pingpang address automatically.<br>1: video OSD0 read buffer base0 and base1, Hw switch the pingpang address according to register VO_OSD0_ADDR_BASE0_MASK and VO_OSD0_ADDR_BASE1_MASK| 0x0|

**VO_DISP_OSD1_INFO** <a id="VO_DISP_OSD1_INFO"></a><br>
Offset Address: 0x2c0  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:7]|- |- | -| Reserved|
|[6:4]|RW |ALPHA_TPYE|when 0: Alpha data is a fixed value. when 1: Alpha data is at alpha data block in L2_ALPHA_ADDR. when 2: Alpha data interval is aligned with R channel of OSD when 3: Alpha data interval is aligned with G channel of OSD when 4: Alpha data interval is aligned with B channel of OSD when 5: Alpha data interval is aligned with Alpha Channel of OSD for OSD type is 3, 4, and 5.|0x0|
|[3:0]|RW |OSD_TYPE|when 0: RGB-24bit<br>when 1: Monochrome-8-bit<br>when 2: RGB-16-bit (565)<br>when 3: RGB-32-bit<br>when 4: RGB4444<br>when 5: RGB1555<br>In mode 2, {R, G, B} value is { RGB-16-bit [15:11],3'b100, RGB-16-bit [10:5],2'b10, RGB-16-bit [4:0],3'b100}<br>In mode of 3, 4, 5, the alpha value is at the highest bits of one pixel. <br>In mode 4, A,R,G,B value is { RGB4444[15:12], 4’b1000},{ RGB4444[11:8], 4’b1000}, { RGB4444[7:4], 4’b1000}, { RGB4444[3:0], 4’b1000}.<br>In mode 5, alpha value is 8’hFF if MSB of RGB1555 is 1 or it is 8’h00.| 0x0|

**VO_DISP_OSD1_SIZE** <a id="VO_DISP_OSD1_SIZE"></a><br>
Offset Address: 0x2c4  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:16]|RW |OSD_HEIGHT|OSD image height (in unit of pixel)|0x0|
|[15:0]|RW |OSD_WIDTH|OSD image width (in unit of pixel)| 0x0|

**VO_DISP_OSD1_VLU_ADDR0** <a id="VO_DISP_OSD1_VLU_ADDR0"></a><br>
Offset Address: 0x2c8  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |VO_DISP_OSD_VLU_ADDR|OSD RGB image base address in DDR (should be 8-byte aligned and must be start address of new pixel). | 0x0|

**VO_DISP_OSD1_ALP_ADDR0** <a id="VO_DISP_OSD1_ALP_ADDR0"></a><br>
Offset Address: 0x2cc  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |VO_DISP_OSD_ALP_ADDR|OSD ALPHA image base address in DDR (should be 8-byte aligned and must be start address of new pixel). | 0x0|

**VO_DISP_OSD1_VLU_ADDR1** <a id="VO_DISP_OSD1_VLU_ADDR1"></a><br>
Offset Address: 0x2d0  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |VO_DISP_OSD_VLU_ADDR|OSD RGB image base address in DDR (should be 8-byte aligned and must be start address of new pixel). | 0x0|

**VO_DISP_OSD1_ALP_ADDR1** <a id="VO_DISP_OSD1_ALP_ADDR1"></a><br>
Offset Address: 0x2d4  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |VO_DISP_OSD_ALP_ADDR|OSD ALPHA image base address in DDR (should be 8-byte aligned and must be start address of new pixel). | 0x0|

**VO_DISP_OSD1_DMA_CTRL** <a id="VO_DISP_OSD1_DMA_CTRL"></a><br>
Offset Address: 0x2d8  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:7]|- |- | -| Reserved|
|[6]|RW |RGB_REV|0: mem[OSD_ADDR] is R<br>1: mem[OSD_ADDR] is B| 0x7|
|[5:4]|RW |DMA_MAP|DMA data map manually in a d-word (32-bit) by byte (8-bit). 00: original order<br>10: 1-2-3-4 to 2-1-4-3<br> 11: 1-2-3-4 to 4-3-2-1| 0x0|
|[3:0]|RW |DMA_REQUEST_LENGHT|Beat number for DMA read request is [DMA request length] + 1.| 0x7|

**VO_DISP_OSD1_STRIDE** <a id="VO_DISP_OSD1_STRIDE"></a><br>
Offset Address: 0x2dc  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:16]|RW |VO_DISP_ALP_STRIDE|ALPHA stride in unit of 8-byte for each pixel line| 0x0|
|[15:0]|RW |VO_DISP_OSD_STRIDE|OSD stride in 8-byte unit for each pixel line| 0x0|

**VO_OSD1_ADDR_SEL_MODE** <a id="VO_OSD1_ADDR_SEL_MODE"></a><br>
Offset Address: 0x2e0  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:13]|- |- | -| Reserved|
|[12]|RW |VO_OSD1_ADDR_FLAG |Indicate which address set is current frame used | 0x0|
|[11:9]|- |- | -| Reserved|
|[8]|RW |VO_OSD1_ADDR_BASE1_MASK |0 : hw is NOT allowed to read base1,not start or repeat base0<br>1 :hw is allowed to read base1| 0x0|
|[7:5]|- |- | -| Reserved|
|[4]|RW |VO_OSD1_ADDR_BASE0_MASK |0 : hw is NOT allowed to read base0,not start or repeat base1<br>1 :hw is allowed to read base0| 0x0|
|[3:1]|- |- | -| Reserved|
|[0]|RW |VO_OSD1_ADDR_SEL_MODE|0: video OSD0 read buffer base0 and base1, Hw switch the pingpang address automatically.<br>1: video OSD0 read buffer base0 and base1, Hw switch the pingpang address according to register VO_OSD0_ADDR_BASE0_MASK and VO_OSD0_ADDR_BASE1_MASK| 0x0|

**VO_DISP_OSD2_INFO** <a id="VO_DISP_OSD2_INFO"></a><br>
Offset Address: 0x300  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:7]|- |- | -| Reserved|
|[6:4]|RW |ALPHA_TPYE|when 0: Alpha data is a fixed value. when 1: Alpha data is at alpha data block in L2_ALPHA_ADDR. when 2: Alpha data interval is aligned with R channel of OSD when 3: Alpha data interval is aligned with G channel of OSD when 4: Alpha data interval is aligned with B channel of OSD when 5: Alpha data interval is aligned with Alpha Channel of OSD for OSD type is 3, 4, and 5.|0x0|
|[3:0]|RW |OSD_TYPE|when 0: RGB-24bit<br>when 1: Monochrome-8-bit<br>when 2: RGB-16-bit (565)<br>when 3: RGB-32-bit<br>when 4: RGB4444<br>when 5: RGB1555<br>In mode 2, {R, G, B} value is { RGB-16-bit [15:11],3'b100, RGB-16-bit [10:5],2'b10, RGB-16-bit [4:0],3'b100}<br>In mode of 3, 4, 5, the alpha value is at the highest bits of one pixel. <br>In mode 4, A,R,G,B value is { RGB4444[15:12], 4’b1000},{ RGB4444[11:8], 4’b1000}, { RGB4444[7:4], 4’b1000}, { RGB4444[3:0], 4’b1000}.<br>In mode 5, alpha value is 8’hFF if MSB of RGB1555 is 1 or it is 8’h00.| 0x0|

**VO_DISP_OSD2_SIZE** <a id="VO_DISP_OSD2_SIZE"></a><br>
Offset Address: 0x304  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:16]|RW |OSD_HEIGHT|OSD image height (in unit of pixel)|0x0|
|[15:0]|RW |OSD_WIDTH|OSD image width (in unit of pixel)| 0x0|

**VO_DISP_OSD2_VLU_ADDR0** <a id="VO_DISP_OSD2_VLU_ADDR0"></a><br>
Offset Address: 0x308  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |VO_DISP_OSD_VLU_ADDR|OSD RGB image base address in DDR (should be 8-byte aligned and must be start address of new pixel). | 0x0|

**VO_DISP_OSD2_ALP_ADDR0** <a id="VO_DISP_OSD2_ALP_ADDR0"></a><br>
Offset Address: 0x30c  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |VO_DISP_OSD_ALP_ADDR|OSD ALPHA image base address in DDR (should be 8-byte aligned and must be start address of new pixel). | 0x0|

**VO_DISP_OSD2_VLU_ADDR1** <a id="VO_DISP_OSD2_VLU_ADDR1"></a><br>
Offset Address: 0x310  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |VO_DISP_OSD_VLU_ADDR|OSD RGB image base address in DDR (should be 8-byte aligned and must be start address of new pixel). | 0x0|

**VO_DISP_OSD2_ALP_ADDR1** <a id="VO_DISP_OSD2_ALP_ADDR1"></a><br>
Offset Address: 0x314  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |VO_DISP_OSD_ALP_ADDR|OSD ALPHA image base address in DDR (should be 8-byte aligned and must be start address of new pixel). | 0x0|

**VO_DISP_OSD2_DMA_CTRL** <a id="VO_DISP_OSD2_DMA_CTRL"></a><br>
Offset Address: 0x318  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:7]|- |- | -| Reserved|
|[6]|RW |RGB_REV|0: mem[OSD_ADDR] is R<br>1: mem[OSD_ADDR] is B| 0x7|
|[5:4]|RW |DMA_MAP|DMA data map manually in a d-word (32-bit) by byte (8-bit). 00: original order<br>10: 1-2-3-4 to 2-1-4-3<br> 11: 1-2-3-4 to 4-3-2-1| 0x0|
|[3:0]|RW |DMA_REQUEST_LENGHT|Beat number for DMA read request is [DMA request length] + 1.| 0x7|

**VO_DISP_OSD2_STRIDE** <a id="VO_DISP_OSD2_STRIDE"></a><br>
Offset Address: 0x31c  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:16]|RW |VO_DISP_ALP_STRIDE|ALPHA stride in unit of 8-byte for each pixel line| 0x0|
|[15:0]|RW |VO_DISP_OSD_STRIDE|OSD stride in 8-byte unit for each pixel line| 0x0|

**VO_OSD2_ADDR_SEL_MODE** <a id="VO_OSD2_ADDR_SEL_MODE"></a><br>
Offset Address: 0x320  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:13]|- |- | -| Reserved|
|[12]|RW |VO_OSD2_ADDR_FLAG |Indicate which address set is current frame used | 0x0|
|[11:9]|- |- | -| Reserved|
|[8]|RW |VO_OSD2_ADDR_BASE1_MASK |0 : hw is NOT allowed to read base1,not start or repeat base0<br>1 :hw is allowed to read base1| 0x0|
|[7:5]|- |- | -| Reserved|
|[4]|RW |VO_OSD2_ADDR_BASE0_MASK |0 : hw is NOT allowed to read base0,not start or repeat base1<br>1 :hw is allowed to read base0| 0x0|
|[3:1]|- |- | -| Reserved|
|[0]|RW |VO_OSD2_ADDR_SEL_MODE|0: video OSD0 read buffer base0 and base1, Hw switch the pingpang address automatically.<br>1: video OSD0 read buffer base0 and base1, Hw switch the pingpang address according to register VO_OSD0_ADDR_BASE0_MASK and VO_OSD0_ADDR_BASE1_MASK| 0x0|

**VO_DISP_OSD3_INFO** <a id="VO_DISP_OSD3_INFO"></a><br>
Offset Address: 0x850  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:7]|- |- | -| Reserved|
|[6:4]|RW |ALPHA_TPYE|when 0: Alpha data is a fixed value. when 1: Alpha data is at alpha data block in L2_ALPHA_ADDR. when 2: Alpha data interval is aligned with R channel of OSD when 3: Alpha data interval is aligned with G channel of OSD when 4: Alpha data interval is aligned with B channel of OSD when 5: Alpha data interval is aligned with Alpha Channel of OSD for OSD type is 3, 4, and 5.|0x0|
|[3:0]|RW |OSD_TYPE|when 0: RGB-24bit<br>when 1: Monochrome-8-bit<br>when 2: RGB-16-bit (565)<br>when 3: RGB-32-bit<br>when 4: RGB4444<br>when 5: RGB1555<br>In mode 2, {R, G, B} value is { RGB-16-bit [15:11],3'b100, RGB-16-bit [10:5],2'b10, RGB-16-bit [4:0],3'b100}<br>In mode of 3, 4, 5, the alpha value is at the highest bits of one pixel. <br>In mode 4, A,R,G,B value is { RGB4444[15:12], 4’b1000},{ RGB4444[11:8], 4’b1000}, { RGB4444[7:4], 4’b1000}, { RGB4444[3:0], 4’b1000}.<br>In mode 5, alpha value is 8’hFF if MSB of RGB1555 is 1 or it is 8’h00.| 0x0|

**VO_DISP_OSD3_SIZE** <a id="VO_DISP_OSD3_SIZE"></a><br>
Offset Address: 0x854  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:16]|RW |OSD_HEIGHT|OSD image height (in unit of pixel)|0x0|
|[15:0]|RW |OSD_WIDTH|OSD image width (in unit of pixel)| 0x0|

**VO_DISP_OSD3_VLU_ADDR0** <a id="VO_DISP_OSD3_VLU_ADDR0"></a><br>
Offset Address: 0x858  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |VO_DISP_OSD_VLU_ADDR|OSD RGB image base address in DDR (should be 8-byte aligned and must be start address of new pixel). | 0x0|

**VO_DISP_OSD3_ALP_ADDR0** <a id="VO_DISP_OSD3_ALP_ADDR0"></a><br>
Offset Address: 0x85c  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |VO_DISP_OSD_ALP_ADDR|OSD ALPHA image base address in DDR (should be 8-byte aligned and must be start address of new pixel). | 0x0|

**VO_DISP_OSD3_VLU_ADDR1** <a id="VO_DISP_OSD3_VLU_ADDR1"></a><br>
Offset Address: 0x860  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |VO_DISP_OSD_VLU_ADDR|OSD RGB image base address in DDR (should be 8-byte aligned and must be start address of new pixel). | 0x0|

**VO_DISP_OSD3_ALP_ADDR1** <a id="VO_DISP_OSD3_ALP_ADDR1"></a><br>
Offset Address: 0x864  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |VO_DISP_OSD_ALP_ADDR|OSD ALPHA image base address in DDR (should be 8-byte aligned and must be start address of new pixel). | 0x0|

**VO_DISP_OSD3_DMA_CTRL** <a id="VO_DISP_OSD3_DMA_CTRL"></a><br>
Offset Address: 0x868  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:7]|- |- | -| Reserved|
|[6]|RW |RGB_REV|0: mem[OSD_ADDR] is R<br>1: mem[OSD_ADDR] is B| 0x7|
|[5:4]|RW |DMA_MAP|DMA data map manually in a d-word (32-bit) by byte (8-bit). 00: original order<br>10: 1-2-3-4 to 2-1-4-3<br> 11: 1-2-3-4 to 4-3-2-1| 0x0|
|[3:0]|RW |DMA_REQUEST_LENGHT|Beat number for DMA read request is [DMA request length] + 1.| 0x7|

**VO_DISP_OSD3_STRIDE** <a id="VO_DISP_OSD3_STRIDE"></a><br>
Offset Address: 0x86c  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:16]|RW |VO_DISP_ALP_STRIDE|ALPHA stride in unit of 8-byte for each pixel line| 0x0|
|[15:0]|RW |VO_DISP_OSD_STRIDE|OSD stride in 8-byte unit for each pixel line| 0x0|

**VO_OSD3_ADDR_SEL_MODE** <a id="VO_OSD3_ADDR_SEL_MODE"></a><br>
Offset Address: 0x870  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:13]|- |- | -| Reserved|
|[12]|RW |VO_OSD0_ADDR_FLAG |Indicate which address set is current frame used | 0x0|
|[11:9]|- |- | -| Reserved|
|[8]|RW |VO_OSD0_ADDR_BASE1_MASK |0 : hw is NOT allowed to read base1,not start or repeat base0<br>1 :hw is allowed to read base1| 0x0|
|[7:5]|- |- | -| Reserved|
|[4]|RW |VO_OSD0_ADDR_BASE0_MASK |0 : hw is NOT allowed to read base0,not start or repeat base1<br>1 :hw is allowed to read base0| 0x0|
|[3:1]|- |- | -| Reserved|
|[0]|RW |VO_OSD0_ADDR_SEL_MODE|0: video OSD0 read buffer base0 and base1, Hw switch the pingpang address automatically.<br>1: video OSD0 read buffer base0 and base1, Hw switch the pingpang address according to register VO_OSD0_ADDR_BASE0_MASK and VO_OSD0_ADDR_BASE1_MASK| 0x0|

**VO_DISP_OSD4_INFO** <a id="VO_DISP_OSD4_INFO"></a><br>
Offset Address: 0x880  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:7]|- |- | -| Reserved|
|[6:4]|RW |ALPHA_TPYE|when 0: Alpha data is a fixed value. when 1: Alpha data is at alpha data block in L2_ALPHA_ADDR. when 2: Alpha data interval is aligned with R channel of OSD when 3: Alpha data interval is aligned with G channel of OSD when 4: Alpha data interval is aligned with B channel of OSD when 5: Alpha data interval is aligned with Alpha Channel of OSD for OSD type is 3, 4, and 5.|0x0|
|[3:0]|RW |OSD_TYPE|when 0: RGB-24bit<br>when 1: Monochrome-8-bit<br>when 2: RGB-16-bit (565)<br>when 3: RGB-32-bit<br>when 4: RGB4444<br>when 5: RGB1555<br>In mode 2, {R, G, B} value is { RGB-16-bit [15:11],3'b100, RGB-16-bit [10:5],2'b10, RGB-16-bit [4:0],3'b100}<br>In mode of 3, 4, 5, the alpha value is at the highest bits of one pixel. <br>In mode 4, A,R,G,B value is { RGB4444[15:12], 4’b1000},{ RGB4444[11:8], 4’b1000}, { RGB4444[7:4], 4’b1000}, { RGB4444[3:0], 4’b1000}.<br>In mode 5, alpha value is 8’hFF if MSB of RGB1555 is 1 or it is 8’h00.| 0x0|

**VO_DISP_OSD4_SIZE** <a id="VO_DISP_OSD4_SIZE"></a><br>
Offset Address: 0x884  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:16]|RW |OSD_HEIGHT|OSD image height (in unit of pixel)|0x0|
|[15:0]|RW |OSD_WIDTH|OSD image width (in unit of pixel)| 0x0|

**VO_DISP_OSD4_VLU_ADDR0** <a id="VO_DISP_OSD4_VLU_ADDR0"></a><br>
Offset Address: 0x888  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |VO_DISP_OSD_VLU_ADDR|OSD RGB image base address in DDR (should be 8-byte aligned and must be start address of new pixel). | 0x0|

**VO_DISP_OSD4_ALP_ADDR0** <a id="VO_DISP_OSD4_ALP_ADDR0"></a><br>
Offset Address: 0x88c  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |VO_DISP_OSD_ALP_ADDR|OSD ALPHA image base address in DDR (should be 8-byte aligned and must be start address of new pixel). | 0x0|

**VO_DISP_OSD4_VLU_ADDR1** <a id="VO_DISP_OSD4_VLU_ADDR1"></a><br>
Offset Address: 0x890  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |VO_DISP_OSD_VLU_ADDR|OSD RGB image base address in DDR (should be 8-byte aligned and must be start address of new pixel). | 0x0|

**VO_DISP_OSD4_ALP_ADDR1** <a id="VO_DISP_OSD4_ALP_ADDR1"></a><br>
Offset Address: 0x894  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |VO_DISP_OSD_ALP_ADDR|OSD ALPHA image base address in DDR (should be 8-byte aligned and must be start address of new pixel). | 0x0|

**VO_DISP_OSD4_DMA_CTRL** <a id="VO_DISP_OSD4_DMA_CTRL"></a><br>
Offset Address: 0x898  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:7]|- |- | -| Reserved|
|[6]|RW |RGB_REV|0: mem[OSD_ADDR] is R<br>1: mem[OSD_ADDR] is B| 0x7|
|[5:4]|RW |DMA_MAP|DMA data map manually in a d-word (32-bit) by byte (8-bit). 00: original order<br>10: 1-2-3-4 to 2-1-4-3<br> 11: 1-2-3-4 to 4-3-2-1| 0x0|
|[3:0]|RW |DMA_REQUEST_LENGHT|Beat number for DMA read request is [DMA request length] + 1.| 0x7|

**VO_DISP_OSD4_STRIDE** <a id="VO_DISP_OSD4_STRIDE"></a><br>
Offset Address: 0x89c  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:16]|RW |VO_DISP_ALP_STRIDE|ALPHA stride in unit of 8-byte for each pixel line| 0x0|
|[15:0]|RW |VO_DISP_OSD_STRIDE|OSD stride in 8-byte unit for each pixel line| 0x0|

**VO_OSD4_ADDR_SEL_MODE** <a id="VO_OSD4_ADDR_SEL_MODE"></a><br>
Offset Address: 0x8a0  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:13]|- |- | -| Reserved|
|[12]|RW |VO_OSD4_ADDR_FLAG |Indicate which address set is current frame used | 0x0|
|[11:9]|- |- | -| Reserved|
|[8]|RW |VO_OSD4_ADDR_BASE1_MASK |0 : hw is NOT allowed to read base1,not start or repeat base0<br>1 :hw is allowed to read base1| 0x0|
|[7:5]|- |- | -| Reserved|
|[4]|RW |VO_OSD4_ADDR_BASE0_MASK |0 : hw is NOT allowed to read base0,not start or repeat base1<br>1 :hw is allowed to read base0| 0x0|
|[3:1]|- |- | -| Reserved|
|[0]|RW |VO_OSD4_ADDR_SEL_MODE|0: video OSD0 read buffer base0 and base1, Hw switch the pingpang address automatically.<br>1: video OSD0 read buffer base0 and base1, Hw switch the pingpang address according to register VO_OSD0_ADDR_BASE0_MASK and VO_OSD0_ADDR_BASE1_MASK| 0x0|

**VO_DISP_OSD5_INFO** <a id="VO_DISP_OSD5_INFO"></a><br>
Offset Address: 0x8b0  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:7]|- |- | -| Reserved|
|[6:4]|RW |ALPHA_TPYE|when 0: Alpha data is a fixed value. when 1: Alpha data is at alpha data block in L2_ALPHA_ADDR. when 2: Alpha data interval is aligned with R channel of OSD when 3: Alpha data interval is aligned with G channel of OSD when 4: Alpha data interval is aligned with B channel of OSD when 5: Alpha data interval is aligned with Alpha Channel of OSD for OSD type is 3, 4, and 5.|0x0|
|[3:0]|RW |OSD_TYPE|when 0: RGB-24bit<br>when 1: Monochrome-8-bit<br>when 2: RGB-16-bit (565)<br>when 3: RGB-32-bit<br>when 4: RGB4444<br>when 5: RGB1555<br>In mode 2, {R, G, B} value is { RGB-16-bit [15:11],3'b100, RGB-16-bit [10:5],2'b10, RGB-16-bit [4:0],3'b100}<br>In mode of 3, 4, 5, the alpha value is at the highest bits of one pixel. <br>In mode 4, A,R,G,B value is { RGB4444[15:12], 4’b1000},{ RGB4444[11:8], 4’b1000}, { RGB4444[7:4], 4’b1000}, { RGB4444[3:0], 4’b1000}.<br>In mode 5, alpha value is 8’hFF if MSB of RGB1555 is 1 or it is 8’h00.| 0x0|

**VO_DISP_OSD5_SIZE** <a id="VO_DISP_OSD5_SIZE"></a><br>
Offset Address: 0x8b4  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:16]|RW |OSD_HEIGHT|OSD image height (in unit of pixel)|0x0|
|[15:0]|RW |OSD_WIDTH|OSD image width (in unit of pixel)| 0x0|

**VO_DISP_OSD5_VLU_ADDR0** <a id="VO_DISP_OSD5_VLU_ADDR0"></a><br>
Offset Address: 0x8b8  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |VO_DISP_OSD_VLU_ADDR|OSD RGB image base address in DDR (should be 8-byte aligned and must be start address of new pixel). | 0x0|

**VO_DISP_OSD5_ALP_ADDR0** <a id="VO_DISP_OSD5_ALP_ADDR0"></a><br>
Offset Address: 0x8bc  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |VO_DISP_OSD_ALP_ADDR|OSD ALPHA image base address in DDR (should be 8-byte aligned and must be start address of new pixel). | 0x0|

**VO_DISP_OSD5_VLU_ADDR1** <a id="VO_DISP_OSD5_VLU_ADDR1"></a><br>
Offset Address: 0x8c0  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |VO_DISP_OSD_VLU_ADDR|OSD RGB image base address in DDR (should be 8-byte aligned and must be start address of new pixel). | 0x0|

**VO_DISP_OSD5_ALP_ADDR1** <a id="VO_DISP_OSD5_ALP_ADDR1"></a><br>
Offset Address: 0x8c4  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |VO_DISP_OSD_ALP_ADDR|OSD ALPHA image base address in DDR (should be 8-byte aligned and must be start address of new pixel). | 0x0|

**VO_DISP_OSD5_DMA_CTRL** <a id="VO_DISP_OSD5_DMA_CTRL"></a><br>
Offset Address: 0x8c8  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:7]|- |- | -| Reserved|
|[6]|RW |RGB_REV|0: mem[OSD_ADDR] is R<br>1: mem[OSD_ADDR] is B| 0x7|
|[5:4]|RW |DMA_MAP|DMA data map manually in a d-word (32-bit) by byte (8-bit). 00: original order<br>10: 1-2-3-4 to 2-1-4-3<br> 11: 1-2-3-4 to 4-3-2-1| 0x0|
|[3:0]|RW |DMA_REQUEST_LENGHT|Beat number for DMA read request is [DMA request length] + 1.| 0x7|

**VO_DISP_OSD5_STRIDE** <a id="VO_DISP_OSD5_STRIDE"></a><br>
Offset Address: 0x8cc  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:16]|RW |VO_DISP_ALP_STRIDE|ALPHA stride in unit of 8-byte for each pixel line| 0x0|
|[15:0]|RW |VO_DISP_OSD_STRIDE|OSD stride in 8-byte unit for each pixel line| 0x0|

**VO_OSD5_ADDR_SEL_MODE** <a id="VO_OSD5_ADDR_SEL_MODE"></a><br>
Offset Address: 0x8d0  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:13]|- |- | -| Reserved|
|[12]|RW |VO_OSD5_ADDR_FLAG |Indicate which address set is current frame used | 0x0|
|[11:9]|- |- | -| Reserved|
|[8]|RW |VO_OSD5_ADDR_BASE1_MASK |0 : hw is NOT allowed to read base1,not start or repeat base0<br>1 :hw is allowed to read base1| 0x0|
|[7:5]|- |- | -| Reserved|
|[4]|RW |VO_OSD5_ADDR_BASE0_MASK |0 : hw is NOT allowed to read base0,not start or repeat base1<br>1 :hw is allowed to read base0| 0x0|
|[3:1]|- |- | -| Reserved|
|[0]|RW |VO_OSD5_ADDR_SEL_MODE|0: video OSD0 read buffer base0 and base1, Hw switch the pingpang address automatically.<br>1: video OSD0 read buffer base0 and base1, Hw switch the pingpang address according to register VO_OSD0_ADDR_BASE0_MASK and VO_OSD0_ADDR_BASE1_MASK| 0x0|

**VO_DISP_OSD6_INFO** <a id="VO_DISP_OSD6_INFO"></a><br>
Offset Address: 0x8e0  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:7]|- |- | -| Reserved|
|[6:4]|RW |ALPHA_TPYE|when 0: Alpha data is a fixed value. when 1: Alpha data is at alpha data block in L2_ALPHA_ADDR. when 2: Alpha data interval is aligned with R channel of OSD when 3: Alpha data interval is aligned with G channel of OSD when 4: Alpha data interval is aligned with B channel of OSD when 5: Alpha data interval is aligned with Alpha Channel of OSD for OSD type is 3, 4, and 5.|0x0|
|[3:0]|RW |OSD_TYPE|when 0: RGB-24bit<br>when 1: Monochrome-8-bit<br>when 2: RGB-16-bit (565)<br>when 3: RGB-32-bit<br>when 4: RGB4444<br>when 5: RGB1555<br>In mode 2, {R, G, B} value is { RGB-16-bit [15:11],3'b100, RGB-16-bit [10:5],2'b10, RGB-16-bit [4:0],3'b100}<br>In mode of 3, 4, 5, the alpha value is at the highest bits of one pixel. <br>In mode 4, A,R,G,B value is { RGB4444[15:12], 4’b1000},{ RGB4444[11:8], 4’b1000}, { RGB4444[7:4], 4’b1000}, { RGB4444[3:0], 4’b1000}.<br>In mode 5, alpha value is 8’hFF if MSB of RGB1555 is 1 or it is 8’h00.| 0x0|

**VO_DISP_OSD6_SIZE** <a id="VO_DISP_OSD6_SIZE"></a><br>
Offset Address: 0x8e4  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:16]|RW |OSD_HEIGHT|OSD image height (in unit of pixel)|0x0|
|[15:0]|RW |OSD_WIDTH|OSD image width (in unit of pixel)| 0x0|

**VO_DISP_OSD6_VLU_ADDR0** <a id="VO_DISP_OSD6_VLU_ADDR0"></a><br>
Offset Address: 0x8e8  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |VO_DISP_OSD_VLU_ADDR|OSD RGB image base address in DDR (should be 8-byte aligned and must be start address of new pixel). | 0x0|

**VO_DISP_OSD6_ALP_ADDR0** <a id="VO_DISP_OSD6_ALP_ADDR0"></a><br>
Offset Address: 0x8ec  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |VO_DISP_OSD_ALP_ADDR|OSD ALPHA image base address in DDR (should be 8-byte aligned and must be start address of new pixel). | 0x0|

**VO_DISP_OSD6_VLU_ADDR1** <a id="VO_DISP_OSD6_VLU_ADDR1"></a><br>
Offset Address: 0x8f0  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |VO_DISP_OSD_VLU_ADDR|OSD RGB image base address in DDR (should be 8-byte aligned and must be start address of new pixel). | 0x0|

**VO_DISP_OSD6_ALP_ADDR1** <a id="VO_DISP_OSD6_ALP_ADDR1"></a><br>
Offset Address: 0x8f4  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |VO_DISP_OSD_ALP_ADDR|OSD ALPHA image base address in DDR (should be 8-byte aligned and must be start address of new pixel). | 0x0|

**VO_DISP_OSD6_DMA_CTRL** <a id="VO_DISP_OSD6_DMA_CTRL"></a><br>
Offset Address: 0x8f8  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:7]|- |- | -| Reserved|
|[6]|RW |RGB_REV|0: mem[OSD_ADDR] is R<br>1: mem[OSD_ADDR] is B| 0x7|
|[5:4]|RW |DMA_MAP|DMA data map manually in a d-word (32-bit) by byte (8-bit). 00: original order<br>10: 1-2-3-4 to 2-1-4-3<br> 11: 1-2-3-4 to 4-3-2-1| 0x0|
|[3:0]|RW |DMA_REQUEST_LENGHT|Beat number for DMA read request is [DMA request length] + 1.| 0x7|

**VO_DISP_OSD6_STRIDE** <a id="VO_DISP_OSD6_STRIDE"></a><br>
Offset Address: 0x8fc  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:16]|RW |VO_DISP_ALP_STRIDE|ALPHA stride in unit of 8-byte for each pixel line| 0x0|
|[15:0]|RW |VO_DISP_OSD_STRIDE|OSD stride in 8-byte unit for each pixel line| 0x0|

**VO_OSD6_ADDR_SEL_MODE** <a id="VO_OSD6_ADDR_SEL_MODE"></a><br>
Offset Address: 0x900  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:13]|- |- | -| Reserved|
|[12]|RW |VO_OSD6_ADDR_FLAG |Indicate which address set is current frame used | 0x0|
|[11:9]|- |- | -| Reserved|
|[8]|RW |VO_OSD6_ADDR_BASE1_MASK |0 : hw is NOT allowed to read base1,not start or repeat base0<br>1 :hw is allowed to read base1| 0x0|
|[7:5]|- |- | -| Reserved|
|[4]|RW |VO_OSD6_ADDR_BASE0_MASK |0 : hw is NOT allowed to read base0,not start or repeat base1<br>1 :hw is allowed to read base0| 0x0|
|[3:1]|- |- | -| Reserved|
|[0]|RW |VO_OSD6_ADDR_SEL_MODE|0: video OSD0 read buffer base0 and base1, Hw switch the pingpang address automatically.<br>1: video OSD0 read buffer base0 and base1, Hw switch the pingpang address according to register VO_OSD6_ADDR_BASE0_MASK and VO_OSD6_ADDR_BASE1_MASK| 0x0|

**VO_DISP_OSD7_INFO** <a id="VO_DISP_OSD7_INFO"></a><br>
Offset Address: 0x910  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:7]|- |- | -| Reserved|
|[6:4]|RW |ALPHA_TPYE|when 0: Alpha data is a fixed value. when 1: Alpha data is at alpha data block in L2_ALPHA_ADDR. when 2: Alpha data interval is aligned with R channel of OSD when 3: Alpha data interval is aligned with G channel of OSD when 4: Alpha data interval is aligned with B channel of OSD when 5: Alpha data interval is aligned with Alpha Channel of OSD for OSD type is 3, 4, and 5.|0x0|
|[3:0]|RW |OSD_TYPE|when 0: RGB-24bit<br>when 1: Monochrome-8-bit<br>when 2: RGB-16-bit (565)<br>when 3: RGB-32-bit<br>when 4: RGB4444<br>when 5: RGB1555<br>In mode 2, {R, G, B} value is { RGB-16-bit [15:11],3'b100, RGB-16-bit [10:5],2'b10, RGB-16-bit [4:0],3'b100}<br>In mode of 3, 4, 5, the alpha value is at the highest bits of one pixel. <br>In mode 4, A,R,G,B value is { RGB4444[15:12], 4’b1000},{ RGB4444[11:8], 4’b1000}, { RGB4444[7:4], 4’b1000}, { RGB4444[3:0], 4’b1000}.<br>In mode 5, alpha value is 8’hFF if MSB of RGB1555 is 1 or it is 8’h00.| 0x0|

**VO_DISP_OSD7_SIZE** <a id="VO_DISP_OSD7_SIZE"></a><br>
Offset Address: 0x914  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:16]|RW |OSD_HEIGHT|OSD image height (in unit of pixel)|0x0|
|[15:0]|RW |OSD_WIDTH|OSD image width (in unit of pixel)| 0x0|

**VO_DISP_OSD7_VLU_ADDR0** <a id="VO_DISP_OSD7_VLU_ADDR0"></a><br>
Offset Address: 0x918  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |VO_DISP_OSD_VLU_ADDR|OSD RGB image base address in DDR (should be 8-byte aligned and must be start address of new pixel). | 0x0|

**VO_DISP_OSD7_ALP_ADDR0** <a id="VO_DISP_OSD7_ALP_ADDR0"></a><br>
Offset Address: 0x91c  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |VO_DISP_OSD_ALP_ADDR|OSD ALPHA image base address in DDR (should be 8-byte aligned and must be start address of new pixel). | 0x0|

**VO_DISP_OSD7_VLU_ADDR1** <a id="VO_DISP_OSD7_VLU_ADDR1"></a><br>
Offset Address: 0x920  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |VO_DISP_OSD_VLU_ADDR|OSD RGB image base address in DDR (should be 8-byte aligned and must be start address of new pixel). | 0x0|

**VO_DISP_OSD7_ALP_ADDR1** <a id="VO_DISP_OSD7_ALP_ADDR1"></a><br>
Offset Address: 0x924  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |VO_DISP_OSD_ALP_ADDR|OSD ALPHA image base address in DDR (should be 8-byte aligned and must be start address of new pixel). | 0x0|

**VO_DISP_OSD7_DMA_CTRL** <a id="VO_DISP_OSD7_DMA_CTRL"></a><br>
Offset Address: 0x928  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:7]|- |- | -| Reserved|
|[6]|RW |RGB_REV|0: mem[OSD_ADDR] is R<br>1: mem[OSD_ADDR] is B| 0x7|
|[5:4]|RW |DMA_MAP|DMA data map manually in a d-word (32-bit) by byte (8-bit). 00: original order<br>10: 1-2-3-4 to 2-1-4-3<br> 11: 1-2-3-4 to 4-3-2-1| 0x0|
|[3:0]|RW |DMA_REQUEST_LENGHT|Beat number for DMA read request is [DMA request length] + 1.| 0x7|

**VO_DISP_OSD7_STRIDE** <a id="VO_DISP_OSD7_STRIDE"></a><br>
Offset Address: 0x92c  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:16]|RW |VO_DISP_ALP_STRIDE|ALPHA stride in unit of 8-byte for each pixel line| 0x0|
|[15:0]|RW |VO_DISP_OSD_STRIDE|OSD stride in 8-byte unit for each pixel line| 0x0|

**VO_OSD7_ADDR_SEL_MODE** <a id="VO_OSD7_ADDR_SEL_MODE"></a><br>
Offset Address: 0x930  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:13]|- |- | -| Reserved|
|[12]|RW |VO_OSD7_ADDR_FLAG |Indicate which address set is current frame used | 0x0|
|[11:9]|- |- | -| Reserved|
|[8]|RW |VO_OSD7_ADDR_BASE1_MASK |0 : hw is NOT allowed to read base1,not start or repeat base0<br>1 :hw is allowed to read base1| 0x0|
|[7:5]|- |- | -| Reserved|
|[4]|RW |VO_OSD7_ADDR_BASE0_MASK |0 : hw is NOT allowed to read base0,not start or repeat base1<br>1 :hw is allowed to read base0| 0x0|
|[3:1]|- |- | -| Reserved|
|[0]|RW |VO_OSD7_ADDR_SEL_MODE|0: video OSD0 read buffer base0 and base1, Hw switch the pingpang address automatically.<br>1: video OSD0 read buffer base0 and base1, Hw switch the pingpang address according to register VO_OSD7_ADDR_BASE0_MASK and VO_OSD7_ADDR_BASE1_MASK| 0x0|

**VO_LAYER0_CFG** <a id="VO_LAYER0_CFG"></a><br>
Offset Address: 0xa00  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:11]|- |- | -| Reserved|
|[10]|RW |layer0_gray_en |1: enable gray mode| 0x0|
|[9]|RW |layer0_uv_swap |0: UV  1: VU| 0x0|
|[8]|RW |layer0_yuv422_en|1: yuv 422 0： yuv420| 0x0|
|[7:6]|RW |layer0_mirror_mode|bit 6  x mirror<br> bit 7  y mirror| 0x0|
|[5:4]|RW |layer0_rotate_mode|0： 0  1： 90 2 180 3：270| 0x0|
|[3]|RW |layer0_blenth_4or8 |0: burst length 8  1: burst length 4| 0x0|
|[2:0]|RW |layer0_max_outstanding|0: outstanding 1<br>1: outstanding 2<br>7: outstanding 8| 0x0|

**VO_LAYER0_SIZE** <a id="VO_LAYER0_SIZE"></a><br>
Offset Address: 0xa04  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:28]|- |- | -| Reserved|
|[27:16]|RW |layer0_vsize |graphic height| 0x0|
|[15:12]|- |- | -| Reserved|
|[11:0]|RW |layer0_hsize |graphic width| 0x0|

**VO_LAYER0_STRIDE** <a id="VO_LAYER0_STRIDE"></a><br>
Offset Address: 0xa08  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:16]|RW |layer0_uv_stride |layer0 uv channel stride| 0x0|
|[15:0]|RW |layer0_y_stride |layer0 y channel stride| 0x0|

**VO_LAYER0_BADDR_Y0** <a id="VO_LAYER0_BADDR_Y0"></a><br>
Offset Address: 0xa0c  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |layer0_baddr_y0 |layer0 y channel base address| 0x0|

**VO_LAYER0_BADDR_UV0** <a id="VO_LAYER0_BADDR_UV0"></a><br>
Offset Address: 0xa10  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |layer0_baddr_uv0 |layer0 uv channel base address| 0x0|

**VO_LAYER0_BADDR_Y1** <a id="VO_LAYER0_BADDR_Y1"></a><br>
Offset Address: 0xa14  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |layer0_baddr_y1 |layer0 y channel base address| 0x0|

**VO_LAYER0_BADDR_UV1** <a id="VO_LAYER0_BADDR_UV1"></a><br>
Offset Address: 0xa18  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |layer0_baddr_uv1 |layer0 uv channel base address| 0x0|

**VO_LAYER0_ADDR_SEL_MODE** <a id="VO_LAYER0_ADDR_SEL_MODE"></a><br>
Offset Address: 0xa1c  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:13]|- |- | -| Reserved|
|[12]|RW |VO_LAYER0_ADDR_FLAG |Indicate which address set is current frame used | 0x0|
|[11:9]|- |- | -| Reserved|
|[8]|RW |VO_LAYER0_ADDR_BASE1_MASK |0 : hw is NOT allowed to read base1,not start or repeat base0<br>1 :hw is allowed to read base1| 0x0|
|[7:5]|- |- | -| Reserved|
|[4]|RW |VO_LAYER0_ADDR_BASE0_MASK |0 : hw is NOT allowed to read base0,not start or repeat base1<br>1 :hw is allowed to read base0| 0x0|
|[3:1]|- |- | -| Reserved|
|[0]|RW |VO_LAYER0_ADDR_SEL_MODE|0: video OSD0 read buffer base0 and base1, Hw switch the pingpang address automatically.<br>1: video OSD0 read buffer base0 and base1, Hw switch the pingpang address according to register VO_LAYER0_ADDR_BASE0_MASK and VO_LAYER0_ADDR_BASE1_MASK| 0x0|

**VO_LAYER1_CFG** <a id="VO_LAYER1_CFG"></a><br>
Offset Address: 0xa20  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:11]|- |- | -| Reserved|
|[10]|RW |layer0_gray_en |1: enable gray mode| 0x0|
|[9]|RW |layer0_uv_swap |0: UV  1: VU| 0x0|
|[8]|RW |layer0_yuv422_en|1: yuv 422 0： yuv420| 0x0|
|[7:6]|RW |layer0_mirror_mode|bit 6  x mirror<br> bit 7  y mirror| 0x0|
|[5:4]|RW |layer0_rotate_mode|0： 0  1： 90 2 180 3：270| 0x0|
|[3]|RW |layer0_blenth_4or8 |0: burst length 8  1: burst length 4| 0x0|
|[2:0]|RW |layer0_max_outstanding|0: outstanding 1<br>1: outstanding 2<br>7: outstanding 8| 0x0|

**VO_LAYER1_SIZE** <a id="VO_LAYER1_SIZE"></a><br>
Offset Address: 0xa24  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:28]|- |- | -| Reserved|
|[27:16]|RW |layer0_vsize |graphic height| 0x0|
|[15:12]|- |- | -| Reserved|
|[11:0]|RW |layer0_hsize |graphic width| 0x0|

**VO_LAYER1_STRIDE** <a id="VO_LAYER1_STRIDE"></a><br>
Offset Address: 0xa28  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:16]|RW |layer0_uv_stride |layer0 uv channel stride| 0x0|
|[15:0]|RW |layer0_y_stride |layer0 y channel stride| 0x0|

**VO_LAYER1_BADDR_Y0** <a id="VO_LAYER1_BADDR_Y0"></a><br>
Offset Address: 0xa2c  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |layer0_baddr_y0 |layer0 y channel base address| 0x0|

**VO_LAYER1_BADDR_UV0** <a id="VO_LAYER1_BADDR_UV0"></a><br>
Offset Address: 0xa30  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |layer0_baddr_uv0 |layer0 uv channel base address| 0x0|

**VO_LAYER1_BADDR_Y1** <a id="VO_LAYER1_BADDR_Y1"></a><br>
Offset Address: 0xa34  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |layer0_baddr_y1 |layer0 y channel base address| 0x0|

**VO_LAYER1_BADDR_UV1** <a id="VO_LAYER1_BADDR_UV1"></a><br>
Offset Address: 0xa38  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |layer0_baddr_uv1 |layer0 uv channel base address| 0x0|

**VO_LAYER1_ADDR_SEL_MODE** <a id="VO_LAYER1_ADDR_SEL_MODE"></a><br>
Offset Address: 0xa3c  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:13]|- |- | -| Reserved|
|[12]|RW |VO_LAYER0_ADDR_FLAG |Indicate which address set is current frame used | 0x0|
|[11:9]|- |- | -| Reserved|
|[8]|RW |VO_LAYER0_ADDR_BASE1_MASK |0 : hw is NOT allowed to read base1,not start or repeat base0<br>1 :hw is allowed to read base1| 0x0|
|[7:5]|- |- | -| Reserved|
|[4]|RW |VO_LAYER0_ADDR_BASE0_MASK |0 : hw is NOT allowed to read base0,not start or repeat base1<br>1 :hw is allowed to read base0| 0x0|
|[3:1]|- |- | -| Reserved|
|[0]|RW |VO_LAYER0_ADDR_SEL_MODE|0: video OSD0 read buffer base0 and base1, Hw switch the pingpang address automatically.<br>1: video OSD0 read buffer base0 and base1, Hw switch the pingpang address according to register VO_LAYER0_ADDR_BASE0_MASK and VO_LAYER0_ADDR_BASE1_MASK| 0x0|

**VO_OSD_RGB2YUV_CTL** <a id="VO_OSD_RGB2YUV_CTL"></a><br>
Offset Address: 0x340  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:29]|- |- | -| Reserved|
|[28]|RW |VO_OSD7_RGB2YUV_EN|Set to ‘1’, RGB -> YUV444 in OSD 0 layer is enabled.<br>Set to ‘0’, RGB -> YUV444 in OSD 0 layer is disabled.| 0x1|
|[27:25]|- |- | -| Reserved|
|[24]|RW |VO_OSD6_RGB2YUV_EN|Set to ‘1’, RGB -> YUV444 in OSD 0 layer is enabled.<br>Set to ‘0’, RGB -> YUV444 in OSD 0 layer is disabled.| 0x1|
|[23:21]|- |- | -| Reserved|
|[20]|RW |VO_OSD5_RGB2YUV_EN|Set to ‘1’, RGB -> YUV444 in OSD 0 layer is enabled.<br>Set to ‘0’, RGB -> YUV444 in OSD 0 layer is disabled.| 0x1|
|[19:17]|- |- | -| Reserved|
|[16]|RW |VO_OSD4_RGB2YUV_EN|Set to ‘1’, RGB -> YUV444 in OSD 0 layer is enabled.<br>Set to ‘0’, RGB -> YUV444 in OSD 0 layer is disabled.| 0x1|
|[15:13]|- |- | -| Reserved|
|[12]|RW |VO_OSD3_RGB2YUV_EN|Set to ‘1’, RGB -> YUV444 in OSD 0 layer is enabled.<br>Set to ‘0’, RGB -> YUV444 in OSD 0 layer is disabled.| 0x1|
|[11:9]|- |- | -| Reserved|
|[8]|RW |VO_OSD2_RGB2YUV_EN|Set to ‘1’, RGB -> YUV444 in OSD 0 layer is enabled.<br>Set to ‘0’, RGB -> YUV444 in OSD 0 layer is disabled.| 0x1|
|[7:5]|- |- | -| Reserved|
|[4]|RW |VO_OSD1_RGB2YUV_EN |Set to ‘1’, RGB -> YUV444 in OSD 1 layer is enabled.<br>Set to ‘0’, RGB -> YUV444 in OSD 1 layer is disabled.| 0x1|
|[3:1]|- |- | -| Reserved|
|[0]|RW |VO_OSD0_RGB2YUV_EN|Set to ‘1’, RGB -> YUV444 in OSD 0 layer is enabled.<br>Set to ‘0’, RGB -> YUV444 in OSD 0 layer is disabled.| 0x1|

**VO_OSD_RGB2YUV_COEFF00** <a id="VO_OSD_RGB2YUV_COEFF00"></a><br>
Offset Address: 0x344  Total Reset Value: 0x132<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:12]|- |- | -| Reserved|
|[11:0]|RW |VO_OSD_RGB2YUV_COEFF00|RGB -> YUV444 coefficient.| 0x132|

**VO_OSD_RGB2YUV_COEFF01** <a id="VO_OSD_RGB2YUV_COEFF01"></a><br>
Offset Address: 0x348  Total Reset Value: 0x132<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:12]|- |- | -| Reserved|
|[11:0]|RW |VO_OSD_RGB2YUV_COEFF01|RGB -> YUV444 coefficient.| 0x259|

**VO_OSD_RGB2YUV_COEFF02** <a id="VO_OSD_RGB2YUV_COEFF02"></a><br>
Offset Address: 0x34c  Total Reset Value: 0x132<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:12]|- |- | -| Reserved|
|[11:0]|RW |VO_OSD_RGB2YUV_COEFF02|RGB -> YUV444 coefficient.| 0x75|

**VO_OSD_RGB2YUV_COEFF03** <a id="VO_OSD_RGB2YUV_COEFF03"></a><br>
Offset Address: 0x350  Total Reset Value: 0x132<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:12]|- |- | -| Reserved|
|[11:0]|RW |VO_OSD_RGB2YUV_COEFF03|RGB -> YUV444 coefficient.| 0x0|

**VO_OSD_RGB2YUV_COEFF10** <a id="VO_OSD_RGB2YUV_COEFF10"></a><br>
Offset Address: 0x354  Total Reset Value: 0x132<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:12]|- |- | -| Reserved|
|[11:0]|RW |VO_OSD_RGB2YUV_COEFF10|RGB -> YUV444 coefficient.| 0xf50|

**VO_OSD_RGB2YUV_COEFF11** <a id="VO_OSD_RGB2YUV_COEFF11"></a><br>
Offset Address: 0x358  Total Reset Value: 0x132<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:12]|- |- | -| Reserved|
|[11:0]|RW |VO_OSD_RGB2YUV_COEFF11|RGB -> YUV444 coefficient.| 0xea5|

**VO_OSD_RGB2YUV_COEFF12** <a id="VO_OSD_RGB2YUV_COEFF12"></a><br>
Offset Address: 0x35c  Total Reset Value: 0x132<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:12]|- |- | -| Reserved|
|[11:0]|RW |VO_OSD_RGB2YUV_COEFF12|RGB -> YUV444 coefficient.| 0x20b|

**VO_OSD_RGB2YUV_COEFF13** <a id="VO_OSD_RGB2YUV_COEFF13"></a><br>
Offset Address: 0x360  Total Reset Value: 0x132<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:12]|- |- | -| Reserved|
|[11:0]|RW |VO_OSD_RGB2YUV_COEFF13|RGB -> YUV444 coefficient.| 0x80|

**VO_OSD_RGB2YUV_COEFF20** <a id="VO_OSD_RGB2YUV_COEFF20"></a><br>
Offset Address: 0x364  Total Reset Value: 0x132<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:12]|- |- | -| Reserved|
|[11:0]|RW |VO_OSD_RGB2YUV_COEFF20|RGB -> YUV444 coefficient.| 0x20b|

**VO_OSD_RGB2YUV_COEFF21** <a id="VO_OSD_RGB2YUV_COEFF21"></a><br>
Offset Address: 0x368  Total Reset Value: 0x132<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:12]|- |- | -| Reserved|
|[11:0]|RW |VO_OSD_RGB2YUV_COEFF21|RGB -> YUV444 coefficient.| 0xe4a|

**VO_OSD_RGB2YUV_COEFF22** <a id="VO_OSD_RGB2YUV_COEFF22"></a><br>
Offset Address: 0x36c  Total Reset Value: 0x132<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:12]|- |- | -| Reserved|
|[11:0]|RW |VO_OSD_RGB2YUV_COEFF22|RGB -> YUV444 coefficient.| 0xfab|

**VO_OSD_RGB2YUV_COEFF23** <a id="VO_OSD_RGB2YUV_COEFF23"></a><br>
Offset Address: 0x370  Total Reset Value: 0x132<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:12]|- |- | -| Reserved|
|[11:0]|RW |VO_OSD_RGB2YUV_COEFF23|RGB -> YUV444 coefficient.| 0x80|

**VO_DISP_YUV2RGB_CTL** <a id="VO_DISP_YUV2RGB_CTL"></a><br>
Offset Address: 0x380  Total Reset Value: 0x132<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:1]|- |- | -| Reserved|
|[0]|RW |VO_DISP_YUV2RGB_EN|When ‘1’, YUV444 -> RGB after display mixer is enabled.<br>When ‘0’, YUV444 -> RGB after display mixer is disabled.| 0x1|

**VO_OSD_YUV2RGB_COEFF00** <a id="VO_OSD_YUV2RGB_COEFF00"></a><br>
Offset Address: 0x384  Total Reset Value: 0x132<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:12]|- |- | -| Reserved|
|[11:0]|RW |VO_OSD_YUV2RGB_COEFF00|RGB -> YUV444 coefficient.| 0x400|

**VO_OSD_YUV2RGB_COEFF01** <a id="VO_OSD_YUV2RGB_COEFF01"></a><br>
Offset Address: 0x388  Total Reset Value: 0x132<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:12]|- |- | -| Reserved|
|[11:0]|RW |VO_OSD_YUV2RGB_COEFF01|RGB -> YUV444 coefficient.| 0x0|

**VO_OSD_YUV2RGB_COEFF02** <a id="VO_OSD_YUV2RGB_COEFF02"></a><br>
Offset Address: 0x38c  Total Reset Value: 0x132<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:12]|- |- | -| Reserved|
|[11:0]|RW |VO_OSD_YUV2RGB_COEFF02|RGB -> YUV444 coefficient.| 0x5a1|

**VO_OSD_YUV2RGB_COEFF03** <a id="VO_OSD_YUV2RGB_COEFF03"></a><br>
Offset Address: 0x390  Total Reset Value: 0x132<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:12]|- |- | -| Reserved|
|[11:0]|RW |VO_OSD_YUV2RGB_COEFF03|RGB -> YUV444 coefficient.| 0xf4c|

**VO_OSD_YUV2RGB_COEFF10** <a id="VO_OSD_YUV2RGB_COEFF10"></a><br>
Offset Address: 0x394  Total Reset Value: 0x132<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:12]|- |- | -| Reserved|
|[11:0]|RW |VO_OSD_YUV2RGB_COEFF10|RGB -> YUV444 coefficient.| 0x400|

**VO_OSD_YUV2RGB_COEFF11** <a id="VO_OSD_YUV2RGB_COEFF11"></a><br>
Offset Address: 0x398  Total Reset Value: 0x132<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:12]|- |- | -| Reserved|
|[11:0]|RW |VO_OSD_YUV2RGB_COEFF11|RGB -> YUV444 coefficient.| 0xe9e|

**VO_OSD_YUV2RGB_COEFF12** <a id="VO_OSD_YUV2RGB_COEFF12"></a><br>
Offset Address: 0x39c  Total Reset Value: 0x132<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:12]|- |- | -| Reserved|
|[11:0]|RW |VO_OSD_YUV2RGB_COEFF12|RGB -> YUV444 coefficient.| 0xd22|

**VO_OSD_YUV2RGB_COEFF13** <a id="VO_OSD_YUV2RGB_COEFF13"></a><br>
Offset Address: 0x3a0  Total Reset Value: 0x132<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:12]|- |- | -| Reserved|
|[11:0]|RW |VO_OSD_YUV2RGB_COEFF13|RGB -> YUV444 coefficient.| 0x88|

**VO_OSD_YUV2RGB_COEFF20** <a id="VO_OSD_YUV2RGB_COEFF20"></a><br>
Offset Address: 0x3a4  Total Reset Value: 0x132<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:12]|- |- | -| Reserved|
|[11:0]|RW |VO_OSD_YUV2RGB_COEFF20|RGB -> YUV444 coefficient.| 0x400|

**VO_OSD_YUV2RGB_COEFF21** <a id="VO_OSD_YUV2RGB_COEFF21"></a><br>
Offset Address: 0x3a8  Total Reset Value: 0x132<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:12]|- |- | -| Reserved|
|[11:0]|RW |VO_OSD_YUV2RGB_COEFF21|RGB -> YUV444 coefficient.| 0x71e|

**VO_OSD_YUV2RGB_COEFF22** <a id="VO_OSD_YUV2RGB_COEFF22"></a><br>
Offset Address: 0x3ac  Total Reset Value: 0x132<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:12]|- |- | -| Reserved|
|[11:0]|RW |VO_OSD_YUV2RGB_COEFF22|RGB -> YUV444 coefficient.| 0x0|

**VO_OSD_YUV2RGB_COEFF23** <a id="VO_OSD_YUV2RGB_COEFF23"></a><br>
Offset Address: 0x3b0  Total Reset Value: 0x132<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:12]|- |- | -| Reserved|
|[11:0]|RW |VO_OSD_YUV2RGB_COEFF23|RGB -o> YUV444 coefficient.| 0xf1c|

**VO_DISP_MIX_LAYER_GLB_ALPHA0** <a id="VO_DISP_MIX_LAYER_GLB_ALPHA0"></a><br>
Offset Address: 0x3c4  Total Reset Value: 0xffffffff<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:24]|RW |VO_DISP_LAYER3_GLB_ALPHA|layer 3 global alpha value| 0xff|
|[23:16]|RW |VO_DISP_LAYER2_GLB_ALPHA|layer 2 global alpha value| 0xff|
|[15:8]|RW |VO_DISP_LAYER1_GLB_ALPHA|layer 1 global alpha value| 0xff|
|[7:0]|RW |VO_DISP_LAYER0_GLB_ALPHA|layer 0 global alpha value| 0xff|

**VO_DISP_MIX_LAYER_GLB_ALPHA1** <a id="VO_DISP_MIX_LAYER_GLB_ALPHA1"></a><br>
Offset Address: 0x3c8  Total Reset Value: 0xffffffff<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:24]|RW |VO_DISP_OSD3_GLB_ALPHA|OSD 3 global alpha value| 0xff|
|[23:16]|RW |VO_DISP_OSD2_GLB_ALPHA|OSD 2 global alpha value| 0xff|
|[15:8]|RW |VO_DISP_OSD1_GLB_ALPHA|OSD 1 global alpha value| 0xff|
|[7:0]|RW |VO_DISP_OSD0_GLB_ALPHA|OSD 0 global alpha value| 0xff|

**VO_DISP_MIX_LAYER_GLB_ALPHA2** <a id="VO_DISP_MIX_LAYER_GLB_ALPHA2"></a><br>
Offset Address: 0x940  Total Reset Value: 0xffffffff<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:24]|RW |VO_DISP_OSD7_GLB_ALPHA|OSD 7 global alpha value| 0xff|
|[23:16]|RW |VO_DISP_OSD6_GLB_ALPHA|OSD 6 global alpha value| 0xff|
|[15:8]|RW |VO_DISP_OSD5_GLB_ALPHA|OSD 5 global alpha value| 0xff|
|[7:0]|RW |VO_DISP_OSD4_GLB_ALPHA|OSD 4 global alpha value| 0xff|

**VO_DISP_MIX_SEL0** <a id="VO_DISP_MIX_SEL0"></a><br>
Offset Address: 0x3cc  Total Reset Value: 0x3210<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:16]|- |- | -| Reserved|
|[15:12]|RW |VO_DISP_LAYER3_SEL|Mixer layer 3 source selection:<br>4’h0: layer 0<br>4’h1: layer 1<br>4’h2: layer 2<br>4’h3: layer 3<br>4’h4: OSD0<br>4’h5: OSD1<br>4’h6: OSD2<br>4’h7: OSD3<br>4’h8: OSD4<br>4’h9: OSD5<br>4’h10: OSD6<br>4’h11: OSD7| 0x3|
|[11:8]|RW |VO_DISP_LAYER2_SEL|Mixer layer 2 source selection:<br>4’h0: layer 0<br>4’h1: layer 1<br>4’h2: layer 2<br>4’h3: layer 3<br>4’h4: OSD0<br>4’h5: OSD1<br>4’h6: OSD2<br>4’h7: OSD3<br>4’h8: OSD4<br>4’h9: OSD5<br>4’h10: OSD6<br>4’h11: OSD7| 0x2|
|[7:4]|RW |VO_DISP_LAYER1_SEL|Mixer layer 1 source selection:<br>4’h0: layer 0<br>4’h1: layer 1<br>4’h2: layer 2<br>4’h3: layer 3<br>4’h4: OSD0<br>4’h5: OSD1<br>4’h6: OSD2<br>4’h7: OSD3<br>4’h8: OSD4<br>4’h9: OSD5<br>4’h10: OSD6<br>4’h11: OSD7| 0x1|
|[3:0]|RW |VO_DISP_LAYER0_SEL|Mixer layer 0 source selection:<br>4’h0: layer 0<br>4’h1: layer 1<br>4’h2: layer 2<br>4’h3: layer 3<br>4’h4: OSD0<br>4’h5: OSD1<br>4’h6: OSD2<br>4’h7: OSD3<br>4’h8: OSD4<br>4’h9: OSD5<br>4’h10: OSD6<br>4’h11: OSD7| 0x0|

**VO_DISP_MIX_SEL1** <a id="VO_DISP_MIX_SEL1"></a><br>
Offset Address: 0x950  Total Reset Value: 0x3210<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[831:28]|RW |VO_DISP_OSD7_SEL|Mixer OSD 7 source selection:<br>4’h0: layer 0<br>4’h1: layer 1<br>4’h2: layer 2<br>4’h3: layer 3<br>4’h4: OSD0<br>4’h5: OSD1<br>4’h6: OSD2<br>4’h7: OSD3<br>4’h8: OSD4<br>4’h9: OSD5<br>4’h10: OSD6<br>4’h11: OSD7| 0x7|
|[27:24]|RW |VO_DISP_OSD6_SEL|Mixer OSD 6 source selection:<br>4’h0: layer 0<br>4’h1: layer 1<br>4’h2: layer 2<br>4’h3: layer 3<br>4’h4: OSD0<br>4’h5: OSD1<br>4’h6: OSD2<br>4’h7: OSD3<br>4’h8: OSD4<br>4’h9: OSD5<br>4’h10: OSD6<br>4’h11: OSD7| 0x7|
|[23:20]|RW |VO_DISP_OSD5_SEL|Mixer OSD 5 source selection:<br>4’h0: layer 0<br>4’h1: layer 1<br>4’h2: layer 2<br>4’h3: layer 3<br>4’h4: OSD0<br>4’h5: OSD1<br>4’h6: OSD2<br>4’h7: OSD3<br>4’h8: OSD4<br>4’h9: OSD5<br>4’h10: OSD6<br>4’h11: OSD7| 0x9|
|[19:16]|RW |VO_DISP_OSD4_SEL|Mixer OSD 4 source selection:<br>4’h0: layer 0<br>4’h1: layer 1<br>4’h2: layer 2<br>4’h3: layer 3<br>4’h4: OSD0<br>4’h5: OSD1<br>4’h6: OSD2<br>4’h7: OSD3<br>4’h8: OSD4<br>4’h9: OSD5<br>4’h10: OSD6<br>4’h11: OSD7| 0x8|
|[15:12]|RW |VO_DISP_OSD3_SEL|Mixer OSD 3 source selection:<br>4’h0: layer 0<br>4’h1: layer 1<br>4’h2: layer 2<br>4’h3: layer 3<br>4’h4: OSD0<br>4’h5: OSD1<br>4’h6: OSD2<br>4’h7: OSD3<br>4’h8: OSD4<br>4’h9: OSD5<br>4’h10: OSD6<br>4’h11: OSD7| 0x7|
|[11:8]|RW |VO_DISP_OSD2_SEL|Mixer OSD 2 source selection:<br>4’h0: layer 0<br>4’h1: layer 1<br>4’h2: layer 2<br>4’h3: layer 3<br>4’h4: OSD0<br>4’h5: OSD1<br>4’h6: OSD2<br>4’h7: OSD3<br>4’h8: OSD4<br>4’h9: OSD5<br>4’h10: OSD6<br>4’h11: OSD7| 0x6|
|[7:4]|RW |VO_DISP_OSD1_SEL|Mixer OSD 1 source selection:<br>4’h0: layer 0<br>4’h1: layer 1<br>4’h2: layer 2<br>4’h3: layer 3<br>4’h4: OSD0<br>4’h5: OSD1<br>4’h6: OSD2<br>4’h7: OSD3<br>4’h8: OSD4<br>4’h9: OSD5<br>4’h10: OSD6<br>4’h11: OSD7| 0x5|
|[3:0]|RW |VO_DISP_OSD0_SEL|Mixer OSD 0 source selection:<br>4’h0: layer 0<br>4’h1: layer 1<br>4’h2: layer 2<br>4’h3: layer 3<br>4’h4: OSD0<br>4’h5: OSD1<br>4’h6: OSD2<br>4’h7: OSD3<br>4’h8: OSD4<br>4’h9: OSD5<br>4’h10: OSD6<br>4’h11: OSD7| 0x4|

**VO_DISP_BACKGROUND** <a id="VO_DISP_BACKGROUND"></a><br>
Offset Address: 0x3d0  Total Reset Value: 0xff<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:24]|- |- | -| Reserved|
|[23:16]|RW |VO_DISP_BACKGROUND_V|B component color of background| 0x0|
|[15:8]|RW |VO_DISP_BACKGROUND_U|G component color of background| 0x0|
|[7:0]|RW |VO_DISP_BACKGROUND_Y|R component color of background| 0xff|

**VO_DISP_DITH_CTL** <a id="VO_DISP_DITH_CTL"></a><br>
Offset Address: 0x3d4  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:1]|- |- | -| Reserved|
|[0]|RW |VO_DISP_DITH_EN|when ‘1’, 10 to 8-bit dither after display mixer is enabled.<br>when ‘0’, 10 to 8-bit dither after display mixer is disabled.| 0x0|

**VO_DISP_CLUT_CTL** <a id="VO_DISP_CLUT_CTL"></a><br>
Offset Address: 0x3d8  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:1]|- |- | -| Reserved|
|[0]|RW |VO_DISP_CLUT_EN|when ‘1’, gamma correction is enabled.<br>when ‘0’, gamma correction is disabled.| 0x0|

**VO_DISP_IRQ0_CTL** <a id="VO_DISP_IRQ0_CTL"></a><br>
Offset Address: 0x3e0  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:21]|- |- | -| Reserved|
|[20]|RW |VO_DISP_IRQ0_EN|when ‘1’, irq0 (Vsync IRQ) is enabled.<br>when ‘0’, irq0 (Vsync IRQ) is disabled.| 0x0|
|[19:0]|- |- | -| Reserved|

**VO_DISP_IRQ1_CTL** <a id="VO_DISP_IRQ1_CTL"></a><br>
Offset Address: 0x3e4  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:21]|- |- | -| Reserved|
|[20]|RW |VO_DISP_IRQ1_EN|when ‘1’, irq1 (Line number trigger IRQ) is enabled.<br>when ‘0’, irq1 (Line number trigger IRQ) is disabled.| 0x0|
|[19:0]|- |- | -| Reserved|
|[12:0]|RW |VO_DISP_IRQ1_VPOS|Multiple line numbers of 2 to the power of n (n =VO_DISP_IRQ1_VPOS)  to trigger irq2. And, irq2 is high active, level.| 0x0|

**VO_DISP_IRQ2_CTL** <a id="VO_DISP_IRQ2_CTL"></a><br>
Offset Address: 0x3e8  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:21]|- |- | -| Reserved|
|[20]|RW |VO_DISP_IRQ2_EN|when ‘1’, irq2 (DPI buffer underrun IRQ) is enabled.<br>when ‘0’, irq2 (DPI buffer underrun IRQ) is disabled.| 0x0|
|[19:0]|- |- | -| Reserved|

**VO_DISP_IRQ** <a id="VO_DISP_IRQ"></a><br>
Offset Address: 0x3ec  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:29]|- |- | -| Reserved|
|[28]|W |VO_ADDR_FLAG|Current frame use address set 0 or 1| 0x0|
|[27:24]|- |- | -| Reserved|
|[23:16]|W |VO_UNDERRUN_CNT|DPI buffer under flow counter in 64 frames| 0x0|
|[14]|W |OSD7_underflow_clr|Write ‘1’ to clear OSD7_underflow, write only.| 0x0|
|[14]|R |OSD7_underflow|Vo OSD7 underflow status, read only.| 0x0|
|[13]|W |OSD6_underflow_clr|Write ‘1’ to clear OSD6_underflow, write only.| 0x0|
|[13]|R |OSD6_underflow|Vo OSD6 underflow status, read only.| 0x0|
|[12]|W |OSD5_underflow_clr|Write ‘1’ to clear OSD5_underflow, write only.| 0x0|
|[12]|R |OSD5_underflow|Vo OSD5 underflow status, read only.| 0x0|
|[11]|W |OSD4_underflow_clr|Write ‘1’ to clear OSD4_underflow, write only.| 0x0|
|[11]|R |OSD4_underflow|Vo OSD4 underflow status, read only.| 0x0|
|[10]|W |OSD3_underflow_clr|Write ‘1’ to clear OSD3_underflow, write only.| 0x0|
|[10]|R |OSD3_underflow|Vo OSD3 underflow status, read only.| 0x0|
|[9]|W |OSD2_underflow_clr|Write ‘1’ to clear OSD2_underflow, write only.| 0x0|
|[9]|R |OSD2_underflow|Vo OSD2 underflow status, read only.| 0x0|
|[8]|W |OSD1_underflow_clr|Write ‘1’ to clear OSD1_underflow, write only.| 0x0|
|[8]|R |OSD1_underflow|Vo OSD1 underflow status, read only.| 0x0|
|[7]|W |OSD0_underflow_clr|Write ‘1’ to clear OSD0_underflow, write only.| 0x0|
|[7]|R |OSD0_underflow|Vo OSD0 underflow status, read only.| 0x0|
|[6]|W |Layer3_underflow_clr|Write ‘1’ to clear Layer3_underflow, write only.| 0x0|
|[6]|R |Layer3_underflow|Vo layer3 underflow status, read only.| 0x0|
|[5]|W |Layer2_underflow_clr|Write ‘1’ to clear Layer2_underflow, write only.| 0x0|
|[5]|R |Layer2_underflow|Vo layer2 underflow status, read only.| 0x0|
|[4]|W |Layer1_underflow_clr|Write ‘1’ to clear Layer1_underflow, write only.| 0x0|
|[4]|R |Layer1_underflow|Vo layer1 underflow status, read only.| 0x0|
|[3]|W |Layer0_underflow_clr|Write ‘1’ to clear Layer0_underflow, write only.| 0x0|
|[3]|R |Layer0_underflow|Vo layer0 underflow status, read only.| 0x0|
|[2]|W |VO_DISP_IRQ2_CLR|Write ‘1’ to clear VO_DISP_IRQ2,write only.| 0x0|
|[2]|R |VO_DISP_IRQ2|VO_DISP_IRQ2 status, read only.| 0x0|
|[1]|W |VO_DISP_IRQ1_CLR|Write ‘1’ to clear VO_DISP_IRQ1,write only.| 0x0|
|[1]|R |VO_DISP_IRQ1|VO_DISP_IRQ1 status, read only.| 0x0|
|[0]|W |VO_DISP_IRQ0_CLR|Write ‘1’ to clear VO_DISP_IRQ0,write only.| 0x0|
|[0]|R |VO_DISP_IRQ0|VO_DISP_IRQ0 status, read only.| 0x0|

**VO_WB_DMA_CH_WR_EN** <a id="VO_WB_DMA_CH_WR_EN"></a><br>
Offset Address: 0x400  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:1]|- |- | -| Reserved|
|[0]|RW |VO_WB_DMA_CH_WR_EN|VO_WB_DMA_WR_EN<br>1’b0: disable ; 1’b1: enable| 0x0|

**VO_WB_MODE** <a id="VO_WB_MODE"></a><br>
Offset Address: 0x404  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:3]|- |- | -| Reserved|
|[2]|RW |IN_CH_MODE|Input channel mode, 1x(2 ccyle/pixel)/2x(one cycle/pixel) <br>  0: BT656; 1:BT1120/mipi<br>only valid for DVP Interface| 0x0|
|[1:0]|- |- | -| Reserved|

**VO_WB_PIXEL_FORMAT_OUT** <a id="VO_WB_PIXEL_FORMAT_OUT"></a><br>
Offset Address: 0x408  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:8]|- |- | -| Reserved|
|[7:5]|RW ||RGB/RAW pixel width <br>0:8bit;<br> 1:10bit; <br> 2:12bit;<br> 3:14bit; <br> 4:16bit;<br> 5:18bit;<br>6:20bit;<br> 7:24bit;| 0x0|
|[4:3]|RW ||YUV422 pixel order 0:YUYV <br> 1:YVYU <br>2:UYVY<br> 3:VYUY| 0x0|
|[2]|RW ||YUV/RGB out put format <br> 0:YUV422;1:YUV420(YUV)| 0x0|
|[1]|RW ||YUV input format<br>0:YUV422;1:YUV420| 0x0|
|[0]|RW ||YUV/RGB(RAW) format,<br>0:RGB(RAW);1:YUV| 0x0|

**VO_WB_FRM_BASE_OUT_ADDR0_Y** <a id="VO_WB_FRM_BASE_OUT_ADDR0_Y"></a><br>
Offset Address: 0x40c  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |VO_WB_FRM_BASE_OUT_ADDR0_Y|Write Back base address(Y0)| 0x0|

**VO_WB_FRM_BASE_OUT_ADDR1_Y** <a id="VO_WB_FRM_BASE_OUT_ADDR1_Y"></a><br>
Offset Address: 0x410  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |VO_WB_FRM_BASE_OUT_ADDR1_Y|Write Back base address(Y1)| 0x0|

**VO_WB_FRM_BASE_OUT_ADDR0_UV** <a id="VO_WB_FRM_BASE_OUT_ADDR0_UV"></a><br>
Offset Address: 0x414  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |VO_WB_FRM_BASE_OUT_ADDR0_UV|Write Back base address(UV0)| 0x0|

**VO_WB_FRM_BASE_OUT_ADDR1_UV** <a id="VO_WB_FRM_BASE_OUT_ADDR1_UV"></a><br>
Offset Address: 0x418  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:0]|RW |VO_WB_FRM_BASE_OUT_ADDR1_UV|Write Back base address(UV1)| 0x0|

**VO_WB_HSTRIDE_OUT_Y** <a id="VO_WB_HSTRIDE_OUT_Y"></a><br>
Offset Address: 0x41c  Total Reset Value: 0x0

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:13]|- |- | -| Reserved|
|[12:0]|RW |VO_WB_HSTRIDE_OUT_Y|Write Back line stride（Y）| 0x0|

**VO_WB_HSTRIDE_OUT_UV** <a id="VO_WB_HSTRIDE_OUT_UV"></a><br>
Offset Address: 0x420  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:13]|- |- | -| Reserved|
|[12:0]|RW |VO_WB_HSTRIDE_OUT_UV|Write Back line stride（UV）| 0x0|

**VO_WB_FRM_BUF_SIZE_OUT** <a id="VO_WB_FRM_BUF_SIZE_OUT"></a><br>
Offset Address: 0x424  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:16]|- |- | -| Reserved|
|[15:0]|RW |VO_WB_FRM_BUF_SIZE_OUT|Write Back frame buffer size, 64KByte unit,64K*N/Stride=Int (N=1,2,4,8)| 0x0|

**VO_WB_V_SIZE_ACTIVE_OUT** <a id="VO_WB_V_SIZE_ACTIVE_OUT"></a><br>
Offset Address: 0x428  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:13]|- |- | -| Reserved|
|[12:0]|RW |VO_WB_V_SIZE|Write Back Active vertical size,(actual -1),| 0x0|

**VO_WB_H_SIZE_ACTIVE_OUT** <a id="VO_WB_H_SIZE_ACTIVE_OUT"></a><br>
Offset Address: 0x42c  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:13]|- |- | -| Reserved|
|[12:0]|RW |VO_WB_H_SIZE|Write Back Active horizontal size,(actual -1),| 0x0|

**VO_WB_CH0_DMA_MODE** <a id="VO_WB_CH0_DMA_MODE"></a><br>
Offset Address: 0x440  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:29]|- |- | -| Reserved|
|[28]|RW |VO_WB_DMA_WR_ERR_MODE_EN|dma write channel error detection enable| 0x0|
|[27:16]|- |- | -| Reserved|
|[15]|RW |VO_WB_DMA_WR_OUT_SWAP|dma Y/UV output swap enable<br>1'b0:<br>64bit mode<br>{P0,P1,P2,P3,P4,P5,P6,P7 }<br>128bit mode<br>{P0,P1,P2,P3,P4,P5,P6,P7, P8,P9,P10,P11,P12,P13,P14,P15} <br>1'b1:<br>64bit mode<br>{P7,P6,P5,P4,P3,P2,P1,P0 }<br>128bit mode<br>{P15,P14,P13,P12,P11,P10,P9,P8 P7,P6,P5,P4,P3,P2,P1,P0 | 0x0|
|[14]|RW |VO_WB_DMA_WR_DATA_MODE|dma Y/UV<br>0: continuous input mode enable <br>1: non-continuous input mode enable| 0x0|
|[13]|- |- | -| Reserved|
|[12]|RW |VO_WB_DMA_WR_BLEN|Write channel burst length<br>0: burst length =8; <br>0: burst length =16 mode enable| 0x0|
|[11:4]|- |- | -| Reserved|
|[3:0]|RW |VO_WB_DMA_WR_OT_NUM|[3:0]: Write channel outstanding number, burst length=16: max 4; burst length =8: max 8;| 0x0|

**VO_WB_CH0_ERROR_UNIT** <a id="VO_WB_CH0_ERROR_UNIT"></a><br>
Offset Address: 0x444  Total Reset Value: 0x1<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:8]|- |- | -| Reserved|
|[7:0]|RW |VO_WB_ERROR_CHK_UNIT_WR|[7:0] dma write channel error interrupt generate threshold,frame level min=1; max =255.interrupt will generate when error counter equivalent to threshold.| 0x1|

**VO_WB_CH0_ERROR_TH** <a id="VO_WB_CH0_ERROR_TH"></a><br>
Offset Address: 0x448  Total Reset Value: 0x1<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:8]|- |- | -| Reserved|
|[7:0]|RW |VO_WB_DMA_CH0_ERROR_TH|[7:0] dma write channel error interrupt generate threshold,frame level min=1; max =255.interrupt will generate when error counter equivalent to threshold.| 0x1|

**VO_WB_CH0_INFO_CLR** <a id="VO_WB_CH0_INFO_CLR"></a><br>
Offset Address: 0x44c  Total Reset Value: 0x1<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:4]|- |- | -| Reserved|
|[3:0]|RW |VO_WB_CH0_INFO_CLR|dma_y write channel<br>[0]: frame counter clear, high active <br>[1]: fifo error counter clear, high active<br>[2]: max bandwidth information clear, high active <br>[3]: total bandwidth information clear, high active| 0x1|

**VO_WB_CH0_RST_REQ** <a id="VO_WB_CH0_RST_REQ"></a><br>
Offset Address: 0x44c  Total Reset Value: 0x1<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:1]|- |- | -| Reserved|
|[0]|RW |VO_WB_CH0_RST_REQ|write reset request, high active| 0x0|

**VO_WB_CH1_DMA_MODE** <a id="VO_WB_CH1_DMA_MODE"></a><br>
Offset Address: 0x460  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:29]|- |- | -| Reserved|
|[28]|RW |VO_WB_DMA_WR_ERR_MODE_EN|dma write channel error detection enable| 0x0|
|[27:16]|- |- | -| Reserved|
|[15]|RW |VO_WB_DMA_WR_OUT_SWAP|dma Y/UV output swap enable<br>1'b0:<br>64bit mode<br>{P0,P1,P2,P3,P4,P5,P6,P7 }<br>128bit mode<br>{P0,P1,P2,P3,P4,P5,P6,P7, P8,P9,P10,P11,P12,P13,P14,P15} <br>1'b1:<br>64bit mode<br>{P7,P6,P5,P4,P3,P2,P1,P0 }<br>128bit mode<br>{P15,P14,P13,P12,P11,P10,P9,P8 P7,P6,P5,P4,P3,P2,P1,P0 | 0x0|
|[14]|RW |VO_WB_DMA_WR_DATA_MODE|dma Y/UV<br>0: continuous input mode enable <br>1: non-continuous input mode enable| 0x0|
|[13]|- |- | -| Reserved|
|[12]|RW |VO_WB_DMA_WR_BLEN|Write channel burst length<br>0: burst length =8; <br>0: burst length =16 mode enable| 0x0|
|[11:4]|- |- | -| Reserved|
|[3:0]|RW |VO_WB_DMA_WR_OT_NUM|[3:0]: Write channel outstanding number, burst length=16: max 4; burst length =8: max 8;| 0x0|

**VO_WB_CH1_ERROR_UNIT** <a id="VO_WB_CH1_ERROR_UNIT"></a><br>
Offset Address: 0x464  Total Reset Value: 0x1<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:8]|- |- | -| Reserved|
|[7:0]|RW |VO_WB_ERROR_CHK_UNIT_WR|[7:0] dma write channel error interrupt generate threshold,frame level min=1; max =255.interrupt will generate when error counter equivalent to threshold.| 0x1|

**VO_WB_CH1_ERROR_TH** <a id="VO_WB_CH1_ERROR_TH"></a><br>
Offset Address: 0x468  Total Reset Value: 0x1<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:8]|- |- | -| Reserved|
|[7:0]|RW |VO_WB_DMA_CH1_ERROR_TH|[7:0] dma write channel error interrupt generate threshold,frame level min=1; max =255.interrupt will generate when error counter equivalent to threshold.| 0x1|

**VO_WB_CH1_INFO_CLR** <a id="VO_WB_CH1_INFO_CLR"></a><br>
Offset Address: 0x46c  Total Reset Value: 0x1<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:4]|- |- | -| Reserved|
|[3:0]|RW |VO_WB_CH1_INFO_CLR|dma_y write channel<br>[0]: frame counter clear, high active <br>[1]: fifo error counter clear, high active<br>[2]: max bandwidth information clear, high active <br>[3]: total bandwidth information clear, high active| 0x1|

**VO_WB_CH1_RST_REQ** <a id="VO_WB_CH1_RST_REQ"></a><br>
Offset Address: 0x470  Total Reset Value: 0x1<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:1]|- |- | -| Reserved|
|[0]|RW |VO_WB_CH1_RST_REQ|write reset request, high active| 0x0|

**VO_WB_Y_WR_OUT_IDLE** <a id="VO_WB_Y_WR_OUT_IDLE"></a><br>
Offset Address: 0x480  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:1]|- |- | -| Reserved|
|[0]|RW |VO_WB_Y_WR_OUT_IDLE|Write back DMA channel Idle(Y)<br>1'b0: busy; 1'b1: idle| 0x0|

**VO_WB_UV_WR_OUT_IDLE** <a id="VO_WB_UV_WR_OUT_IDLE"></a><br>
Offset Address: 0x484  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:1]|- |- | -| Reserved|
|[0]|RW |VO_WB_UV_WR_OUT_IDLE|Write back DMA channel Idle (UV)<br>1'b0: busy; 1'b1: idle| 0x0|

**VO_WB_Y_WR_OUT_INT** <a id="VO_WB_Y_WR_OUT_INT"></a><br>
Offset Address: 0x488  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:1]|- |- | -| Reserved|
|[0]|RW |VO_WB_Y_WR_OUT_INT_ST|[0]: Write back DMA channel Int State (Y)High active| 0x0|

**VO_WB_UV_WR_OUT_INT** <a id="VO_WB_UV_WR_OUT_INT"></a><br>
Offset Address: 0x48c  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:1]|- |- | -| Reserved|
|[0]|RW |VO_WB_UV_WR_OUT_INT_ST|[0]: Write back DMA channel Int State (UV)High active| 0x0|

**VO_WB_Y_WR_OUT_FUNC_0** <a id="VO_WB_Y_WR_OUT_FUNC_0"></a><br>
Offset Address: 0x490  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:16]|RW |VO_WB_Y_WR_OUT_FUNC_0_ERR_CNT|Write Back DMA channel (UV) Buffer error counter, frame unit.No more than one error will generate per one frame Frame counter| 0x0|
|[15:0]|RW |VO_WB_Y_WR_OUT_FUNC_0_FRM_CNT|Write Back DMA channel (Y) Frame counter| 0x0|

**VO_WB_Y_WR_OUT_FUNC_1** <a id="VO_WB_Y_WR_OUT_FUNC_1"></a><br>
Offset Address: 0x494  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31]|RW |VO_WB_Y_WR_OUT_FUNC_0_DMA_IDLE|DMA_IDLE:state machine dma controller. 1'b0:dma idle , can be reset by software; 1'b1 dma busy| 0x0|
|[30]|RW |VO_WB_Y_WR_OUT_FUNC_0_BASE_SEL|frame base selection:<br>1'b0: frame base0 ; 1'b1: frame base1| 0x0|
|[29:26]|- |- | -| Reserved|
|[25:8]|RW |VO_WB_Y_WR_OUT_FUNC_0_BD_TOTAL|bw_total:total bandwidth form last clear, Mbyte unit| 0x0|
|[7:0]|RW |VO_WB_Y_WR_OUT_FUNC_1_BD_MAX|BW_max:<br>max bandwidth per frame , 128KByte unit| 0x0|

**VO_WB_UV_WR_OUT_FUNC_0** <a id="VO_WB_UV_WR_OUT_FUNC_0"></a><br>
Offset Address: 0x490  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:16]|RW |VO_WB_UV_WR_OUT_FUNC_0_ERR_CNT|Write Back DMA channel (UV) Buffer error counter, frame unit.No more than one error will generate per one frame Frame counter| 0x0|
|[15:0]|RW |VO_WB_UV_WR_OUT_FUNC_0_FRM_CNT|Write Back DMA channel (UV) Frame counter| 0x0|

**VO_WB_UV_WR_OUT_FUNC_1** <a id="VO_WB_UV_WR_OUT_FUNC_1"></a><br>
Offset Address: 0x494  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31]|RW |VO_WB_UV_WR_OUT_FUNC_0_DMA_IDLE|DMA_IDLE:state machine dma controller. 1'b0:dma idle , can be reset by software; 1'b1 dma busy| 0x0|
|[30]|RW |VO_WB_UV_WR_OUT_FUNC_0_BASE_SEL|frame base selection:<br>1'b0: frame base0 ; 1'b1: frame base1| 0x0|
|[29:26]|- |- | -| Reserved|
|[25:8]|RW |VO_WB_UV_WR_OUT_FUNC_0_BD_TOTAL|bw_total:total bandwidth form last clear, Mbyte unit| 0x0|
|[7:0]|RW |VO_WB_UV_WR_OUT_FUNC_1_BD_MAX|BW_max:<br>max bandwidth per frame , 128KByte unit| 0x0|

**ctrl_fill_info_area_0_0** <a id="ctrl_fill_info_area_0_0"></a><br>
Offset Address: 0x600 <br>

rectangle and line draw control information(area_0-area_31):2x32=64,(0x0000-0x00FF) 64bit register per control information.
ch[N] _area_N_0: 0x0600+0x0000+(N*4*2+0x0000)
ch[N]_area_N_1: 0x0600+0x0000+(N*4*2+0x0004)

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31]|- |- | -| Reserved|
|[30]|RW |h_line_u_en|vertical line in up boundry draw enable| 0x0|
|[29]|RW |h_line_b_en|horizontal line in bottom boundry draw enable| 0x0|
|[28:16]|RW |line_start_pos_x|horizontal direction position start,pixel unit| 0x0|
|[15]|RW |v_line_l_en|vertical line in left boundry draw enable| 0x0|
|[14]|RW |v_line_r_en|vertical line in right boundry of full image draw enable| 0x0|
|[13]|RW |line_draw_en|rectangle area/line draw enable| 0x0|
|[12:0]|RW |line_end_pos_x|horizontal direction position end, pixel unit| 0x0|

**ctrl_fill_info_area_0_1** <a id="ctrl_fill_info_area_0_1"></a><br>
Offset Address: 0x4  Total Reset Value: 0x0<br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:29]|RW |line_width_h|bit[5:3] of line width , pixel unit| 0x0|
|[28:16]|RW |line_start_pos_y|vertical direction position start, pixel unit| 0x0|
|[15:13]|RW |line_width_l|bit[2:0] of line width , pixel unit| 0x0|
|[12:0]|RW |line_end_pos_y|vertical direction position end, pixel unit| 0x0|

**ctrl_fill_data_area_0_0** <a id="ctrl_fill_data_area_0_0"></a><br>
Offset Address: 0x100  <br>

rectangle and line draw data information(data_0-data_31):1x32=32,(0x0100-0x017F) 32bit register per control information.
ch[N] _data_N_0: 0x0600+0x0100+(N*4+0x0000)

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31:24]|RW |Fill_alpha|Alpha value of mixer between background and lines pixel_remap=pixel_src*alpha+('d256-alpha)*fill_data| 0x0|
|[23:16]|RW |fill_value_y|Value of Y component| 0x0|
|[15:13]|RW |fill_value_cb|Value of Cb component| 0x0|
|[7:0]|RW |fill_value_cr|Value of Cr component| 0x0|

**ctrl_fill_cmd** <a id="ctrl_fill_cmd"></a><br>
Offset Address: 0x100  <br>

|bits |Access |Name |Descriptions   |Reset|
|-----|-------|-----|---------------|-----|
|[31]|RW |fill_en_yuv|YUV(BT1120) channel fill enable| 0x0|
|[30:29]|- |- | -| Reserved|
|[28:16]|RW |image_active_v|Full Image vertical height (actual -1)| 0x0|
|[15]|RW |fill_en_rgb|RGB channel fill enable| 0x0|
|[14:13]|- |- | -| Reserved|
|[12:0]|RW |image_active_h|Full Image horizonal width(actual -1)| 0x0|

## 8.3 MIPI RX

### 8.3.1 Overview

&#8195; &#8195; MIPI RX implements the physical layer for the MIPI D-PHY interface, stacked in a two data lanes and one clock lane configuration. Data Lanes are unidirectional for HS support and ULPS. Clocklane is unidirectional supporting HS and ULPS.

The PHY is used for CSI-2 host applications.

The PHY is targeted for high-speed digital data reception between a host processor and camera interfaces supporting a maximum effective bit rate of 2.5 Gbps (per lane). The assembled two data lanes system enables up to 5 Gbps aggregate communication throughputs, delivering the bandwidth needed for high throughput data reception.

### 8.3.2 Function description

#### 8.3.2.1 Features

The PHY has the following features:

- configuration clock-27MHz
- Lane operation ranging from 80 Mbps to 2.5 Gbps in forward direction
- Aggregate throughput up to 5 Gbps with two data lanes
- Maximum LP data rate supported of 10Mbps
- PHY-Protocol Interface (PPI) for clock and data lanes
- Low-power Escape modes and Ultra Low Power state
- HS RX Automatic deskew calibration
- HS RX Equalizer up to 3dB
- Optional usage of external reference resistor (200 Ω)
- HS RX automatic offset cancellation
- Intra-PHY Testability
- Inter-PHY Testability
- PHY-2-PHY HS Checker
- PHY-2-PHY Low power loopback
- PHY-2-PHY HS loopback
- Analog Test Bus
-Internal ADC for digital voltage sensing
- Power Collapsing
- 1.8 V +10%,-7% analog high voltage supply operation (vph)
- 0.8 V +10%,-7% analog low voltage supply operation (vp)
- 0.8 V +10%,-7% digital supply operation (vdd)

#### 8.3.2.2  Control Mode

&#8195; &#8195; Control mode is the default operating mode. After the initialization is completed, the PHY remains in this default mode until a request is made either by the protocol layer, or directly through the sequence of lowpower signals in the lanes in case of RX. While in control mode, the transmitter side sets the LP-11 state in the lines - this is also called the Stop state.
The receiver side remains in control mode while receiving LP-11 in the lines. Any request must start from and end in Stop state. Following a request, a lane can leave control mode for either high-speed data transfer mode, Escape mode, or Ultra Low Power state.

#### 8.3.2.3  High-Speed Data Reception

&#8195; &#8195; Once the initialization sequence is completed, the PHY remains in control mode, which is the default operating mode, until some request appears. High-speed is one of the possible requests at this point. Highspeed data transfer occurs in bursts. Only during these bursts the lane is in high-speed mode. A high-speed burst must start from and return to a Stop state (control mode). A high-speed burst allows for the transmission of payload data by the data lanes.

Inherent to such data transmission is the existence of a valid DDR clock in the clock lane.

High speed data bursts should start synchronously in all datalanes (one UI difference in HS-SYNC is tolerated), but may end independently of the state of the remaining data lanes due to an unequal amount of received bytes per datalane.

For clock and data lanes the HS-RX receivers are enabled with the reception of the low power transition (LP11>L01) followed by the enable of the termination when the LP01>LP00 transition is received in the respective lines.

To neglect transition effects on clock and data, after these transitions RX waits (using counters counter_for_des_en and hsrxthssettle) for TCLK-SETTLE and THS-SETTLE to expire (while in TCLK-zero and THS-zero state).

Before the payload data there’s a leader sequence (HS-SYNC value 1’h1D) that allow for the receiver synchronization. The transmission of such sequence requires the existence of a valid high-speed clock signal in the clock lane

The clock lane will enter the high-speed mode before a high-speed data transmission (TCLK-PRE) begins and it must not leave this state before all the lanes finish their respective high-speed. The operation sequence when leaving the high-speed mode is slightly different for data and clock lanes. For a clock lane, the high-speed transfer always ends with a HS-0 state, this absence of clock transitions will be detected by RX (TCLK-MISS) followed by the disabling of the HS-RX of the clocklane.

As for a data lane, transmission ends with the differential state opposite to the last bit transmitted and then Stop state is observed in the lines (LP11) and the PHY returns to Control Mode

#### 8.3.2.4  Control and Test Modes

&#8195; &#8195; The PHY contains a set of control registers that are primarily used for the PHY configuration of its normal operating modes but that are also used for testing either under the scope of normal silicon characterization or debug activities and production testing in the ATE environment. These control registers are accessible through the PHY test and control interface signals (testdin[7:0], testdout[7:0], testen, testclk and testclr).
For correct configuration and testability of the PHY, ensure that this test and control interface is accessible through the link controller and/or by any other means (multiplex/demultiplex layer to chip I/Os, JTAG controller, and so on).

&#8195; &#8195; This section details the procedure for configuring a test control register in the PHY. The standard procedure is two-folded; first the necessary control register address is programmed and then the related test data is set to the tester's inputs.
All PHY related configurations that impact its functional operation need to be done with the PHY in shutdown mode. The correct operation of the PHY may be compromised if the test and control interface is used during active modes to change the PHY operation configuration. It is allowed to use the test and control interface during active modes for debugging purposes and signals observability only. At the first power-up, it is recommended to apply a tester reset pulse (testclr = 1) before any test control register is set.

&#8195; &#8195; Each control register address is composed by a 4-bit word (testcode MSBs) and an 8-bit word (testcode LSBs). With an 8-bit test and control interface, to access each control register, it is necessary to perform two write operations to respectively set the control register address 12-bit testcode MSB + testcode LSB.

The test code programming is done using the following steps:

1. For writing the 4-bit testcode MSBs:

    a. Ensure that testclk and testen is set to low

    b. Set testen to high

    c. Set testclk to high

    d. Place 0x00 in testdin

    e. Set testclk to low (with the falling edge on testclk, the testdin signal content is latched internally)

    f. Set testen to low

    g. Place the 8-bit word corresponding to the testcode MSBs in testdin

    h. Set testclk to high

2. For writing the 8-bit testcode LSBs:

    a. Set testclk to low

    b. Set testen to high

    c. Set testclk to high

    d. Place the 8-bit word test data in testdin

    e. Set testclk to low (with the falling edge on testclk, the testdin signal content is latched internally)

    f. Set testen to low

3. For writing the data:

    a. Place the 8-bit word corresponding to the page offset in testdin

    b. Set testclk to high (test data is programmed internally)

  It is only required to write the 4-bit testcode MSBs if they change for the next testcode to be written. If not, they do not need to be written again. This represents executing steps 2 and 3 above.

  The steps above for writing the data can be repeated for different test data to be written to the same test code.

  Repeat the above procedure to program subsequent test codes. Additionally, a test reset procedure (testclr = 1) is only needed if you wish to reset the PHY configuration to its default values and override any changes made meanwhile.

  After a test code is effectively programmed, testdout[7:0] asynchronously outputs relevant data for that specific control register, whether it is pure read-back data or other meaningful signals

### 8.3.3 Register summary

### 8.3.4 Register description

<span id = "jump95_dphy2rxtester_DIG_testcode_x_reg">Name=dphy2rxtester_DIG_testcode_x_reg,offset=0x0</span>

| Bits  | Access Mode  | Name | Description  |
|  ---- |  ----------- |  --- |  ----------  |
| 7:4 | R/W  | reserved  | "Description: Unused<br>Value After Reset: 0x0"  |
| 3:0 | R/W  | testcode_x  | "Description:  Extends the testcode's MSB <br> Value After Reset: 0x0  |

<span id = "jump96_dphy2rxtester_DIG_RDWR_RX_SYS_0">Name=dphy2rxtester_DIG_RDWR_RX_SYS_0,offset=0x1</span>

| Bits  | Access Mode  | Name | Description  |
|  ---- |  ----------- |  --- |  ----------  |
| 7:6 | R/W  | reserved  | "Description: Reserved field<br>Value After Reset: 0x0"  |
| 5 | R/W  | hsfreqrange_ovr_en_rw  | "Description: HS frequency range of operation selection override<br>Value After Reset: 0x0"  |
| 4:1 | R/W  | target_state_rw[3:0]  | "Description: Target FSM state to which FSM will move when<br>force_state = 1'b1<br> 'b0000: POWERDWN: Power Down<br>4'b0001: BGPON: Common block enable<br>4'b0010: CAL_TYPE: Termination Calibration Type<br>4'b0011: BURNIN_CAL: Termination Calibration without rext<br>4'b0100: TERMCAL: Termination Calibration with rext<br>4'b0110: OFFSET_LANE Data Lane Offset Calibration<br>4'b0111: IDLE: system boot completed<br>4'b1000: ULP: system in global ULP<br>4'b1001: DDLTUNNING: DDL tunning Calibration<br>4'b1010: SKEW_BACKWARD: Backwards Compatibility<br>Skew Compensation<br>all others: reserved<br>Value After Reset: 0x0"  |
| 0 |  R/W | force_state_rw | Description: Force FSM to move to target state <br> Value After Reset: 0x0 |

<span id = "jump97_dphy2rxtester_DIG_RDWR_RX_SYS_1">Name=dphy2rxtester_DIG_RDWR_RX_SYS_1,offset=0x2</span>

| Bits  | Access Mode  | Name | Description |
|  ---- |  ----------- |  --- |  ---------- |
| 7 | R/W  | timebase_ovr_en_rw  | "Description: 4us timebase override enable.<br>Value After Reset: 0x0"|
| 6:0 | R/W  | hsfreqrange_ovr_rw[6:0]  | "Description: HS frequency range of operation selection override<br>Value After Reset: 0x0" |

<span id = "jump98_dphy2rxtester_DIG_RDWR_RX_SYS_2">Name=dphy2rxtester_DIG_RDWR_RX_SYS_2,offset=0x3</span>

| Bits  | Access Mode  | Name | Description |
|  ---- |  ----------- |  --- |  ---------- |
| 7:0 | R/W | timebase_ovr_rw[7:0]| Description: 4us timebase override.<br>Value After Reset: 0x0 |

<span id = "jump99_dphy2rxtester_DIG_RDWR_RX_SYS_3">Name=dphy2rxtester_DIG_RDWR_RX_SYS_3,offset=0x4</span>

| Bits  | Access Mode  | Name | Description |
|  ---- |  ----------- |  --- |  ---------- |
| 7:6 | R/W  | reserved  | "Description: Reserved field<br>Value After Reset: 0x0"|
| 5 | R/W  | cmp_polarity_rw  | "Description: Comparator polarity<br>Value After Reset: 0x0"|
| 4 | R/W  | noext_burnin_res_cal_rw  | "Description: Selection between type of calibration (if 1, no<br>REXT will be done)<br> Value After Reset: 0x0" |
| 3 | R/W  | hsdirect_rw  | "Description: Allows to set PHY in HS mode without going<br>through LP states<br>Value After Reset: 0x0" |
| 2 | R/W  | reserved  | "Description: Reserved field<br>Value After Reset: 0x0" |
| 1 | R/W  | thsexit_min_ovr_en_rw  | "Description: Ths-exit minimum time override enable<br>Value after Reset: 0x0" |
| 0 | R/W  | thsexit_min_ovr_rw  | Description: Ths-exit minimum time override enable value <br> Value after Reset: 0x0|

<span id = "jump100_dphy2rxtester_DIG_RDWR_RX_SYS_4">Name=dphy2rxtester_DIG_RDWR_RX_SYS_4,offset=0x5</span>

| Bits  | Access Mode  | Name | Description |
|  ---- |  ----------- |  --- |  ---------- |
| 7 | R/W  | reserved  | "Description: Reserved field<br>Value After Reset: 0x0"|
| 6 | R/W  | hsrxtclkmisspd_ovr_en_rw  | "Description: Tclk-miss detection override enable.<br>Value After Reset: 0x0"|
| 5 | R/W  | hsrxtclkmisspd_ovr_rw  | "Description: Tclk-miss detection override.<br>Value After Reset: 0x0"|
| 4:3 | R/W  | tclk_miss_opt_rw[1:0]  | "Description: Allows optimization of Tclk-miss detection<br>structure response.  <br> hould only be used for lower cfg_clk<br>frequencies and according to databook table.<br>Value After Reset: 0x3" |
| 2:0 | R/W  | number_of_ready_count_rw[2:0]  | "Description: Latency of measurement of analog data for<br>data lane offset  <br> al after changing setting<br>Value After Reset: 0x1" |

<span id = "jump101_dphy2rxtester_DIG_RDWR_RX_SYS_5">Name=dphy2rxtester_DIG_RDWR_RX_SYS_5,offset=0x6</span>

| Bits  | Access Mode  | Name | Description |
|  ---- |  ----------- |  --- |  ---------- |
| 7:0 | R/W  | offset_comp_threshold_rw[7:0]  | "Description: 1s 0s threshold to increase/decrease offset voltage setting <br>Value After Reset: 0x3f" |

<span id = "jump102_dphy2rxtester_DIG_RDWR_RX_SYS_6">Name=dphy2rxtester_DIG_RDWR_RX_SYS_6,offset=0x7</span>

| Bits  | Access Mode  | Name | Description |
|  ---- |  ----------- |  --- |  ---------- |
| 7:0 | R/W  | tolerance_rw[7:0]  | "Description: Tolerance of offset comparator threshold<br>(register 0x76)<br>Value After Reset: 0x2" |

<span id = "jump103_dphy2rxtester_DIG_RDWR_RX_SYS_7">Name=dphy2rxtester_DIG_RDWR_RX_SYS_7,offset=0x8</span>

| Bits  | Access Mode  | Name | Description |
|  ---- |  ----------- |  --- |  ---------- |
| 7 | R/W  | tclk_miss_div2_ovr_en_rw  | "Description: Use divider by 2 on Tclk-miss detection circuit<br>override.<br>Value After Reset: 0x0" |
| 6 | R/W  | tclk_miss_div2_ovr_rw  | "Description: Use divider by 2 on Tclk-miss detection circuit<br>override.<br>Value After Reset: 0x0" |
| 5 | R/W  | deskew_polarity_rw  | "Description: De-skew Calibration pattern control (only used in backwards compatibility)<br>Value After Reset: 0x0" |
| 4:3 | R/W  | deskew_latency_rw[1:0]  | "Description: number of cycles<br>2'b00: 3 cycles<br>2'b01: 4 cycles<br>2'b10: 5 cycles<br>2'b11: 6 cycles<br>Value After Reset: 0x3" |
| 2 | R/W  | reserved  | "Description: Reserved field<br>Value After Reset: 0x0"|
| 1 | R/W  | skew_mux_sel_rw  | "Description: Selects between auto mode and manual<br>selection of de-skew cal mechanism Value After Reset: 0x0" |
| 0 | R/W  | skew_mux_run_rw  | "Description: Selects type of de-skew calibration mode to run (internal or burst based).  For 1.5gbps or 2.0gbps. 0 is for backwards compatibility (requires skew_mux_sel = 1'b1)<br>Value After Reset: 0x0" |

<span id = "jump104_dphy2rxtester_DIG_RDWR_RX_SYS_8">Name=dphy2rxtester_DIG_RDWR_RX_SYS_8,offset=0x9</span>

| Bits  | Access Mode  | Name | Description |
|  ---- |  ----------- |  --- |  ---------- |
| 7 | R/W  | tafailsafez_rw  | "Description: Enable error contention detection in all LP<br>modes<br>Value After Reset: 0x0"|
| 6:5 | R/W  | aligner_dk_cnf_rw[1:0]  | "Description: aligner config<br>Value After Reset: 0x0"|
| 4 | R/W  | noalign_error_rw  | "Description: No alignment error bit. Selects how<br>errsotsynchs_*behaves (if 1 only flag own lane's alignment,<br>if 0, all errsotsynchs_* behave as a single link)<br>Value After Reset: 0x0" |
| 3:2 | R/W  | deskew_jump2steps_rw[1:0]  | "Description: De-skew Calibration steps control. Jumps 2 steps at a time in the de-skew calibration machine (reduces calibration time but results in higher sampling error)<br>Value After Reset: 0x0" |
| 1 | R/W  | deskew_overflow_rw  | "Description: Feature that forces de-skew algorithm convergence by setting 2nd edge pointer to step 31 (for situations where eventual DDL variation over PVT could cause potential failures).<br>Value After Reset: 0x0" |
| 0 | R/W  | deskew_numedges_update_rw  | "Description: Procedure<br>Set deskew_nemedge_update to 1'b0;<br>Change deskew_numedges to desired value;<br>Set deskew_nemedge_update to 1'b1;<br>Circuitry ensures synchronous update of internal counters<br>Value After Reset: 0x1" |

<span id = "jump105_dphy2rxtester_DIG_RDWR_RX_SYS_9">Name=dphy2rxtester_DIG_RDWR_RX_SYS_9,offset=0xa</span>

| Bits  | Access Mode  | Name | Description |
|  ---- |  ----------- |  --- |  ---------- |
| 7:0 | R/W  | deskew_numedges_rw[7:0]  | "Description: [7:4] De-skew accumulator size (sinusoildal<br>jitter).<br>[3:0]  controls the F jump, meaning the number of phases which are jumped after the algorithm finds the first edge (edge1pointer)<br>Value After Reset: 0x40" |

<span id = "jump106_dphy2rxtester_DIG_RD_RX_SYS_0">Name=dphy2rxtester_DIG_RD_RX_SYS_0,offset=0x1e</span>

| Bits  | Access Mode  | Name | Description |
|  ---- |  ----------- |  --- |  ---------- |
| 7:6 | R  | reserved  | "Description: Reserved field<br>Value After Reset: 0x0" |
| 5 | R  | hsdirect_if  | "Description: Direct HS indication<br>Value After Reset: 0x0" |
| 4 | R  | cb_det_supply  | "Description: Supply presence detection<br>Value After Reset: 0x0" |
| 3:0 | R  | state_main[3:0]  | "Description: Main FSM state<br>Value After Reset: 0x0  |

<span id = "jump107_dphy2rxtester_DIG_RD_RX_SYS_1">Name=dphy2rxtester_DIG_RD_RX_SYS_1,offset=0x1f</span>

| Bits  | Access Mode  | Name | Description |
|  ---- |  ----------- |  --- |  ---------- |
| 7 | R  | reserved  | "Description: Reserved field<br>Value After Reset: 0x0"|
| 6:0 | R  | hsfreqrange[6:0]  | "Description: HS frequency range selected<br>Value After Reset: 0x0" |

<span id = "jump108_dphy2rxtester_DIG_RD_RX_SYS_2">Name=dphy2rxtester_DIG_RD_RX_SYS_2,offset=0x20</span>

| Bits  | Access Mode  | Name | Description |
|  ---- |  ----------- |  --- |  ---------- |
| 7:0 | R  | timebase[7:0]  | "Description: 4us timebase<br>Value After Reset: 0x0" |

<span id = "jump109_dphy2rxtester_DIG_RD_RX_SYS_3">Name=dphy2rxtester_DIG_RD_RX_SYS_3,offset=0x21</span>

| Bits  | Access Mode  | Name | Description |
|  ---- |  ----------- |  --- |  ---------- |
| 7 | R  | ulpsactivenot_global  | "Description: Global ULPS entry signal (from all lanes)<br>Value After Reset: 0x0"|
| 6 | R  | txulpsexit_global  | "Description: Global ULPS exit signal (from all lanes)<br>Value After Reset: 0x0"|
| 5 | R  | cb_cal_en_ifpowerctrl  | "Description: Output of main FSM signaling termination<br>calibration enable<br>Value After Reset: 0x0" |
| 4 | R  | lptxenpulldwn_ifpowerctrl  | "Description: Main FSM's LP-TX pull down enable<br>Value After Reset: 0x0"|
| 3 | R  | lptxdin_ifpowerctrl  | "Description: Main FSM's LP-TX data in<br>Value After Reset: 0x0"|
| 2 | R  | lptxena_ifpowerctrl  | "Description: Main FSM's LP-TX driver enable<br>Value After Reset: 0x0"|
| 1 | R  | lptxpon_ifpowerctrl  | "Description: Main FSM's LP-TX driver power on<br>Value After Reset: 0x0"|
| 0 | R  | bintpon_ifpowerctrl  | "Description: Main FSM's level shifter power on<br>Value After Reset: 0x0" |

<span id = "jump110_dphy2rxtester_DIG_RD_CONT_DATA_0">Name=dphy2rxtester_DIG_RD_CONT_DATA_0,offset=0x23</span>

| Bits  | Access Mode  | Name | Description |
|  ---- |  ----------- |  --- |  ---------- |
| 7 | R  | reserved  | "Description: Reserved field<br>Value After Reset: 0x0"|
| 6:0 | R  | cont_data[6:0]  | "Description: top level cont_data observability<br>Value After Reset: 0x0" |

<span id = "jump111_dphy2rxtester_DIG_RD_RX_SYS_4">Name=dphy2rxtester_DIG_RD_RX_SYS_4,offset=0x25</span>

| Bits  | Access Mode  | Name | Description |
|  ---- |  ----------- |  --- |  ---------- |
| 7:2 | R  | reserved  | "Description: Reserved field<br>Value After Reset: 0x0"|
| 1:0 | R  | rx_rxhs_prog[1:0]  | "Description: Analog programmability<br>Value After Reset: 0x0" |

<span id = "jump112_dphy2rxtester_DIG_RDWR_RX_SYS_DDL_0">Name=dphy2rxtester_DIG_RDWR_RX_SYS_DDL_0,offset=0x37</span>

| Bits  | Access Mode  | Name | Description |
|  ---- |  ----------- |  --- |  ---------- |
| 7:0 | R/W  | rx_ddl_offset_error_rw[7:0]  | "Description: bits [7:0]: RX DDL offset error<br>Value After Reset: 0x32" |

<span id = "jump113_dphy2rxtester_DIG_RDWR_RX_SYS_DDL_1">Name=dphy2rxtester_DIG_RDWR_RX_SYS_DDL_1,offset=0x38</span>

| Bits  | Access Mode  | Name | Description |
|  ---- |  ----------- |  --- |  ---------- |
| 7:4 | R/W  | reserved  | "Description: Reserved field<br>Value After Reset: 0x0"|
| 3:0 | R/W  | rx_ddl_offset_error_rw[11:8]  | "Description: bits [7:0]: RX DDL offset error<br>Value After Reset: 0x0" |

<span id = "jump114_dphy2rxtester_DIG_RDWR_RX_SYS_DDL_2">Name=dphy2rxtester_DIG_RDWR_RX_SYS_DDL_2,offset=0x39</span>

| Bits  | Access Mode  | Name | Description |
|  ---- |  ----------- |  --- |  ---------- |
| 7:2 | R/W  | reserved  | "Description: Reserved field<br>Value After Reset: 0x0"|
| 1:0 | R/W  | rx_rxhs_ddl_clk_out_div_rw[1:0]  | "Description: RX HS DDL output clock divider bits<br>Value After Reset: 0x2" <br> |

<span id = "jump115_dphy2rxtester_DIG_RDWR_RX_SYSTIMERS_0">Name=dphy2rxtester_DIG_RDWR_RX_SYSTIMERS_0,offset=0x4e</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:0 | R/W   | timeinitbg_rw[7:0]  | "Description: Timer is loaded with value 10'bXXXXXXXX00 <br> Value After Reset: 0x10" |

<span id = "jump116_dphy2rxtester_DIG_RDWR_RX_SYSTIMERS_1">Name=dphy2rxtester_DIG_RDWR_RX_SYSTIMERS_1,offset=0x4f</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:2 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 1:0 | R/W   | timeinitbg_rw[9:8]  | "Description: Timer is loaded with value 10'bXXXXXXXX00 <br> Value After Reset: 0x1"  |

<span id = "jump117_dphy2rxtester_DIG_RDWR_RX_SYSTIMERS_2">Name=dphy2rxtester_DIG_RDWR_RX_SYSTIMERS_2,offset=0x50</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:6 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 5:0 | R/W   | ttago_rw[5:0]   | "Description: Number of cycles that the TX drives the bridge <br> state during a turnaround procedure <br> Value After Reset: 0x3" |

<span id = "jump118_dphy2rxtester_DIG_RDWR_RX_SYSTIMERS_3">Name=dphy2rxtester_DIG_RDWR_RX_SYSTIMERS_3,offset=0x51</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:6 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 5:0 | R/W   | ttasure_rw[5:0]   | "Description: Number of cycles that the RX waits after a <br> bridge state has been detected during a turnaround <br> procedure <br> Value After Reset: 0x1" |

<span id = "jump119_dphy2rxtester_DIG_RDWR_RX_SYSTIMERS_4">Name=dphy2rxtester_DIG_RDWR_RX_SYSTIMERS_4,offset=0x52</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:6 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 5:0 | R/W   | ttawait_rw[5:0]   | "Description: Number of cycles that the PHY waits for until a <br> turnaround request is processed <br> Value After Reset: 0x32"  |

<span id = "jump120_dphy2rxtester_DIG_RDWR_RX_SYSTIMERS_5">Name=dphy2rxtester_DIG_RDWR_RX_SYSTIMERS_5,offset=0x53</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:0 | R/W   | twakeupulpm_rw[7:0]   | "Description: Timer is loaded with value 10'bXXXXXXXX11 <br> Value After Reset: 0x44" |

<span id = "jump121_dphy2rxtester_DIG_RDWR_RX_SYSTIMERS_6">Name=dphy2rxtester_DIG_RDWR_RX_SYSTIMERS_6,offset=0x54</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:2 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 1:0 | R/W   | twakeupulpm_rw[9:8]   | "Description: Timer is loaded with value 10'bXXXXXXXX11 <br> Value After Reset: 0x1"  |

<span id = "jump122_dphy2rxtester_DIG_RDWR_RX_SYSTIMERS_7">Name=dphy2rxtester_DIG_RDWR_RX_SYSTIMERS_7,offset=0x55</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:0 | R/W   | txdindlytime_rw[7:0]  | "Description: Timer is loaded with value 10'bXXXXXXXX00 <br> Value After Reset: 0x1c" |

<span id = "jump123_dphy2rxtester_DIG_RDWR_RX_SYSTIMERS_8">Name=dphy2rxtester_DIG_RDWR_RX_SYSTIMERS_8,offset=0x56</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:2 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 1:0 | R/W   | txdindlytime_rw[9:8]  | "Description: Timer is loaded with value 10'bXXXXXXXX00 <br> Value After Reset: 0x0"  |

<span id = "jump124_dphy2rxtester_DIG_RDWR_RX_SYSTIMERS_9">Name=dphy2rxtester_DIG_RDWR_RX_SYSTIMERS_9,offset=0x57</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:0 | R/W   | txstarttime_rw[7:0]   | "Description: Timer is loaded with value 10'bXXXXXXXX00 <br> Value After Reset: 0x10" |

<span id = "jump125_dphy2rxtester_DIG_RDWR_RX_SYSTIMERS_10">Name=dphy2rxtester_DIG_RDWR_RX_SYSTIMERS_10,offset=0x58</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:2 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 1:0 | R/W   | txstarttime_rw[9:8]   | "Description: Timer is loaded with value 10'bXXXXXXXX00 <br> Value After Reset: 0x1"  |

<span id = "jump126_dphy2rxtester_DIG_RDWR_RX_SYSTIMERS_11">Name=dphy2rxtester_DIG_RDWR_RX_SYSTIMERS_11,offset=0x59</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:0 | R/W   | rxpontime_rw[7:0]   | "Description: Timer used in offset calibration for state <br> machine power up. <br> Value After Reset: 0x5" |

<span id = "jump127_dphy2rxtester_DIG_RD_RX_SYSTIMERS_0">Name=dphy2rxtester_DIG_RD_RX_SYSTIMERS_0,offset=0x7a</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 6:0 | R   | hsrxthssettle_datalanes[6:0]  | "Description: HS RX THSSettle Timing Counter <br> Value After Reset: 0x0" |

<span id = "jump128_dphy2rxtester_DIG_RD_RX_RX_STARTUP_OBS_0">Name=dphy2rxtester_DIG_RD_RX_RX_STARTUP_OBS_0,offset=0xc7</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7 | R   | hsrxpon_clklane_ifpowerctrl   | "Description: Output of main FSM enabling clock lane HS <br> receiver analog circuitry <br> Value After Reset: 0x0" |
| 6 | R   | hsrxencal_lane_offset_ifpowerctrl   | "Description: Output of main FSM enabling digital data lane <br> offset calibration machine <br> Value After Reset: 0x0" |
| 5 | R   | clk_en_lanes  | "Description: Clock enable lanes <br> Value After Reset: 0x0" |
| 4 | R   | "des_en_for_datalane_offset_cal_i <br> fpowerctrl" | "Description: Output of main FSM enabling feed of clock <br> lane receivers with internal oscillator signal <br> Value After Reset: 0x0" |
| 3 | R   | rxlane_feed_int_clk_ifpowerctrl   | "Description: Output of main FSM enabling feed of data lane <br> receivers with internal oscillator signal <br> Value After Reset: 0x0" |
| 2 | R   | rxclk_rxhs_feed_int_clk_if  | "Description: Observes the selection between internal clock <br> source or external (receiver) override mux output <br> Value After Reset: 0x0" |
| 1 | R   | rxclk_feed_int_clk_ifpowerctrl  | "Description: Output of main FSM enabling feed of clock <br> lane receivers with internal oscillator signal <br> Value After Reset: 0x0" |
| 0 | R   | burnin_cal_en_if  | "Description: Burnin oscillator enable signal <br> Value After Reset: 0x0"  |

<span id = "jump129_dphy2rxtester_DIG_RD_RX_RX_STARTUP_OBS_1">Name=dphy2rxtester_DIG_RD_RX_RX_STARTUP_OBS_1,offset=0xc8</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7 | R   | skew_back_comp_en   | "Description: de-skew backwards compatibility observation <br> Value After Reset: 0x0"  |
| 6 | R   | skew_back_comp_en_ifpowerctrl   | "Description: Output of main FSM signalling backwards <br> compatibility de-skew compensation enable <br> Value After Reset: 0x0" |
| 5 | R   | perform_skew  | "Description: Internal signaling to distinguish de-skew <br> calibration through internal oscillator or external burst <br> training sequence (1 if compatibility mode) <br> Value After Reset: 0x0" |
| 4 | R   | rx_rxhs_compatibility_mode  | "Description: compatibility mode observation <br> Value After Reset: 0x0" |
| 3 | R   | global_ddltunning_done  | "Description: Flag indicating that the DDL calibrations for all <br> the active lanes are finished <br> Value After Reset: 0x0" |
| 2 | R   | ddltunning_en_ifpowerctrl   | "Description: Output of main FSM enabling DDL calibration <br> Value After Reset: 0x0"  |
| 1 | R   | global_offset_cal_done  | "Description: Flag indicating that the offset calibration for all <br> the active lanes are finished <br> Value After Reset: 0x0" |
| 0 | R   | hsrxpon_datalane_ifpowerctrl  | "Description: Output of main FSM enabling data lane HS <br> receiver analog circuitry <br> Value After Reset: 0x0" |

<span id = "jump130_dphy2rxtester_DIG_RD_RX_RX_STARTUP_OBS_2">Name=dphy2rxtester_DIG_RD_RX_RX_STARTUP_OBS_2,offset=0xc9</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:6 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 5 | R   | deskew_legacyz  | "Description: De-skew algorithm currently enabled (1'b0 for <br> backwards compatibility) <br> Value After Reset: 0x0" |
| 4 | R   | enable_lanes  | "Description: Lanes enable observation <br> Value After Reset: 0x0" |
| 3:2 | R   | rx_rxhs_gmode[1:0]  | "Description: RX HS gmode observation <br> Value After Reset: 0x0"  |
| 1 | R   | align_error   | "Description: No alignment error bit. Selects how <br> errsotsynchs_*behaves (if 1 only flag own lane's alignment, <br> if 0, all errsotsynchs_* behave as a single link) <br> Value After Reset: 0x0" |
| 0 | R   | global_skew_cal_done  | "Description: Flag indicating that the de-skew calibrations for <br> all the active lanes are finished <br> Value After Reset: 0x0" |

<span id = "jump131_dphy2rxtester_DIG_RD_RX_RX_STARTUP_OBS_3">Name=dphy2rxtester_DIG_RD_RX_RX_STARTUP_OBS_3,offset=0xca</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:4 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 3:0 | R   | counter_for_des_en_if[3:0]  | "Description: Observation of the counter needed to meet <br> GTP ( min and max clocklane settle time) <br> Value After Reset: 0x0" |

<span id = "jump132_dphy2rxtester_DIG_RD_RX_RX_STARTUP_OBS_4">Name=dphy2rxtester_DIG_RD_RX_RX_STARTUP_OBS_4,offset=0xcb</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 6:0 | R   | hsfreqrange_top[6:0]  | "Description: hsfreqrange observation after mux override <br> Value After Reset: 0x0" |

<span id = "jump133_dphy2rxtester_DIG_RDWR_RX_RX_STARTUP_OVR_0">Name=dphy2rxtester_DIG_RDWR_RX_RX_STARTUP_OVR_0,offset=0xe0</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7 | R/W   | "rx_rxhs_compatibility_mode_ovr_<br> en_rw"  | "Description: compatibility mode override enable <br> Value After Reset: 0x0" |
| 6 | R/W   | bypass_skew_machine_rw  | "Description: Bypass of de-skew machine <br> Value After Reset: 0x0"  |
| 5 | R/W   | skew_back_comp_en_ovr_rw  | "Description: de-skew backwards compatibility override <br> enable value <br> Value After Reset: 0x0" |
| 4 | R/W   | skew_back_comp_en_ovr_en_rw   | "Description: de-skew back comparator override enable <br> control <br> Value After Reset: 0x0" |
| 3 | R/W   | bypass_ddltunning_machine_rw  | "Description: Bypass DDL tunning machine <br> Value After Reset: 0x0" |
| 2 | R/W   | bypass_offset_machine_rw  | "Description: Bypass offset machine bit <br> Value After Reset: 0x0"  |
| 1 | R/W   | clk_en_lanes_tester_rw  | "Description: Clock enable lanes for tester <br> Value After Reset: 0x0"  |
| 0 | R/W   | clk_en_lanes_bypass_rw  | "Description: Clock enable lanes bypass <br> Value After Reset: 0x0"  |

<span id = "jump134_dphy2rxtester_DIG_RDWR_RX_RX_STARTUP_OVR_1">Name=dphy2rxtester_DIG_RDWR_RX_RX_STARTUP_OVR_1,offset=0xe1</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:6 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 5 | R/W   | deskew_legacyz_ovr_en_rw  | "Description: De-skew algorithm override enable. <br> Value After Reset: 0x0" |
| 4 | R/W   | deskew_legacyz_ovr_rw   | "Description: De-skew algorithm override (requires <br> deskew_legacyz_ovr_en = 1'b1). <br> Value After Reset: 0x0" |
| 3 | R/W   | enable_lanes_ovr_rw   | "Description: Lanes enable override (requires <br> enable_lanes_ovr_e = 1'b1) <br> Value After Reset: 0x0" |
| 2 | R/W   | enable_lanes_ovr_en_rw  | "Description: Lanes enable override enable <br> Value After Reset: 0x0" |
| 1 | R/W   | "rxclk_rxhs_ddr_clk_en_bypass_r <br> w"  | "Description: HS RX DDR clock enable bypass control <br> Value After Reset: 0x0"  |
| 0 | R/W   | "rx_rxhs_compatibility_mode_ovr_r <br> w"  | "Description: compatibility mode override value (needs <br> rx_rxhs_compatibility_mode_ovr_en = 1'b1) <br> Value After Reset: 0x0" |

<span id = "jump135_dphy2rxtester_DIG_RDWR_RX_RX_STARTUP_OVR_2">Name=dphy2rxtester_DIG_RDWR_RX_RX_STARTUP_OVR_2, Offset = 0xe2</span>

| Bits  |  Access Mode  |   Name  |  Description |
| ----- | ------------- | ----- | ----------- |
| 7:0 | R/W   | ddl_osc_freq_target_ovr_rw[7:0]   | "Description: DDL oscillation frequency override value ( Main ) <br> Value After Reset: 0x0" |

<span id = "jump136_dphy2rxtester_DIG_RDWR_RX_RX_STARTUP_OVR_3">Name=dphy2rxtester_DIG_RDWR_RX_RX_STARTUP_OVR_3,offset=0xe3</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:4 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 3:0 | R/W   | ddl_osc_freq_target_ovr_rw[11:8]  | "Description: DDL oscillation frequency override value ( Main ) <br> Value After Reset: 0x0" |

<span id = "jump137_dphy2rxtester_DIG_RDWR_RX_RX_STARTUP_OVR_4">Name=dphy2rxtester_DIG_RDWR_RX_RX_STARTUP_OVR_4,offset=0xe4</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:4 | R/W   | "counter_for_des_en_config_if_rw[ <br> 3:0]" | "Description: Override value of the counter used to meet the <br> min and max clocklane settle time <br> Value After Reset: 0x0" |
| 3:2 | R/W   | rx_rxhs_gmode_if_ovr_rw[1:0]  | "Description: RX HS gmode override value <br> Value After Reset: 0x0" |
| 1 | R/W   | rx_rxhs_gmode_if_ovr_en_rw  | "Description: RX HS gmode override enable control <br> Value After Reset: 0x0"  |
| 0 | R/W   | ddl_osc_freq_target_ovr_en_rw   | "Description: DDL oscillation frequency override enable <br> Value After Reset: 0x0"  |

<span id = "jump138_dphy2rxtester_DIG_RDWR_RX_RX_STARTUP_OVR_5">Name=dphy2rxtester_DIG_RDWR_RX_RX_STARTUP_OVR_5,offset=0xe5</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:1 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 0 | R/W   | counter_for_des_en_bypass_rw  | "Description: Override enable of the counter used to meet <br> the min and max clocklane settle time <br> Value After Reset: 0x0" |

<span id = "jump139_dphy2rxtester_DIG_RDWR_RX_RX_STARTUP_OVR_17">Name=dphy2rxtester_DIG_RDWR_RX_RX_STARTUP_OVR_17,offset=0xf1</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7 | R/W   | "hsrxthssettle_ovr_en_datalanes_r <br> w"  | "Description: HS_SETTLE timer override enable for <br> datalanes <br> Value After Reset: 0x0" |
| 6:0 | R/W   | "hsrxthssettle_datalanes_ovr_rw[6: <br> 0]" | "Description: HS_SETTLE timer override value for <br> datalanes <br> Value After Reset: 0x0" |

<span id = "jump140_dphy2rxtester_DIG_RDWR_RX_BIST_0">Name=dphy2rxtester_DIG_RDWR_RX_BIST_0,offset=0x107</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:4 | R/W   | pg_mode_r_rw[3:0]   | "Description: Pattern Generator modes selection <br> Value After Reset: 0x7"  |
| 3:0 | R/W   | Reserved  | "Description: Reserved <br> Value After Reset: 0x0" |

<span id = "jump141_dphy2rxtester_DIG_RDWR_RX_BIST_1">Name=dphy2rxtester_DIG_RDWR_RX_BIST_1,offset=0x108</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:0 | R/W   | pg_usert_pat_rw[7:0]  | "Description: Pattern Generator User Defined Data Control <br> Value After Reset: 0x0"  |

<span id = "jump142_dphy2rxtester_DIG_RDWR_RX_BIST_2">Name=dphy2rxtester_DIG_RDWR_RX_BIST_2,offset=0x109</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:0 | R/W   | Reserved  | "Description: Reserved <br> Value After Reset: 0xaa"  |

<span id = "jump143_dphy2rxtester_DIG_RDWR_RX_BIST_OVR_3">Name=dphy2rxtester_DIG_RDWR_RX_BIST_OVR_3,offset=0x113</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7 | R/W   | rx_rxhs_prog_ovr_en_rw  | "Description: AFE internal clock routing attachment to <br> receiver override enable. <br> Value After Reset: 0x0" |
| 6:5 | R/W   | rx_rxhs_prog_ovr_rw[1:0]  | "Description: bit [1] is unused and should be considered <br> reserved. <br> Value After Reset: 0x0" |
| 4 | R/W   | rxclk_lb_sel_ovr_en_rw  | "Description: Analog loopback multiplexer override enable. <br> Value After Reset: 0x0" |
| 3 | R/W   | rxclk_lb_sel_ovr_rw   | "Description: Analog loopback multiplexer override. Used to <br> force AFE to recover data from internal loopback driver. <br> Value After Reset: 0x0" |
| 2 | R/W   | Reserved  | "Description: Reserved <br> Value After Reset: 0x0" |
| 1 | R/W   | Reserved  | "Description: Reserved <br> Value After Reset: 0x0" |
| 0 | R/W   | del_datalane_ovr_en_rw  | "Description: Serializer timer override enable. <br> Value After Reset: 0x0"  |

<span id = "jump144_dphy2rxtester_DIG_RDWR_RX_BIST_PIPE_TIMER">Name=dphy2rxtester_DIG_RDWR_RX_BIST_PIPE_TIMER,offset=0x114</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:0 | R/W   | pipe_clean_time_rw[7:0]   | "Description: Timer set in pulses of cfg_clk. <br> Value After Reset: 0x80" |

<span id = "jump145_dphy2rxtester_DIG_RD_RX_BIST_0">Name=dphy2rxtester_DIG_RD_RX_BIST_0,offset=0x11e</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:5 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 4 | R   | rx1_error_latch_if  | "Description: Lane 1 error indication <br> Value After Reset: 0x0"  |
| 3 | R   | rx0_error_latch_if  | "Description: Lane 0 error indication <br> Value After Reset: 0x0"  |
| 2 | R   | pg_sel  | "Description: Indication that Pattern Checker is enabled <br> Value After Reset: 0x0" |
| 1 | R   | Reserved  | "Description: Reserved <br> Value After Reset: 0x0" |
| 0 | R   | Reserved  | "Description: Reserved <br> Value After Reset: 0x0" |

<span id = "jump146_dphy2rxtester_DIG_RDWR_RX_RX_DUAL_PHY_0">Name=dphy2rxtester_DIG_RDWR_RX_RX_DUAL_PHY_0,offset=0x133</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:1 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 0 | R/W   | mastermacro_rw  | "Description: PHY which has its own clock lane enabled <br> should set this field to 1'b1 (master PHY). The other should <br> set it to 1'b0 (slave PHY). <br> Value After Reset: 0x1" |

<span id = "jump147_dphy2rxtester_DIG_RD_RX_DUAL_PHY_0">Name=dphy2rxtester_DIG_RD_RX_DUAL_PHY_0,offset=0x148</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7 | R   | rxclk_rxhs_rx_en_in   | "Description: Input rxclk_rxhs_rx_en_in of slave PHY should <br> be connected to output rxclk_rxhs_rx_en_out of master PHY. <br> Input rxclk_rxhs_rx_en_in of master PHY must be tied to <br> 1'b0. <br> Value After Reset: 0x0" |
| 6 | R   | rxclk_rxhs_rx_en_out  | "Description: Output rxclk_rxhs_rx_en_out of master PHY <br> should be connected to input rxclk_rxhs_rx_en_out of <br> master PHY. Output rxclk_rxhs_rx_en_out of slave PHY <br> should be left floating. <br> Value After Reset: 0x0" |
| 5 | R   | rxclk_rxhs_rx_pon_in  | "Description: Input rxclk_rxhs_rx_pon_in of slave PHY <br> should be connected to output rxclk_rxhs_rx_pon_out of <br> master PHY. Input rxclk_rxhs_rx_pon_in of master PHY <br> must be tied to 1'b0. <br> Value After Reset: 0x0" |
| 4 | R   | rxclk_rxhs_rx_pon_out   | "Description: Output rxclk_rxhs_rx_pon_out of master PHY <br> should be connected to input rxclk_rxhs_rx_pon_out of <br> master PHY. Output rxclk_rxhs_rx_pon_out of slave PHY <br> should be left floating. <br> Value After Reset: 0x0" |
| 3 | R   | rxclk_rxhs_rx_enlogic_in  | "Description: Input rxclk_rxhs_rx_enlogic_in of slave PHY <br> should be connected to output rxclk_rxhs_rx_enlogic_out of <br> master PHY. Input rxclk_rxhs_rx_enlogic_in of master PHY <br> must be tied to 1'b0. <br> Value After Reset: 0x0" |
| 2 | R   | rxclk_rxhs_rx_enlogic_out   | "Description: Output rxclk_rxhs_rx_enlogic_out of master <br> PHY should be connected to input <br> rxclk_rxhs_rx_enlogic_out of master PHY. Output <br> rxclk_rxhs_rx_enlogic_out of slave PHY should be left <br> floating. <br> Value After Reset: 0x0" |
| 1 | R   | rxclk_rxhs_clk_en_in  | "Description: Input rxclk_rxhs_clk_en_in of slave PHY <br> should be connected to output rxclk_rxhs_clk_en_out of <br> master PHY. Input rxclk_rxhs_clk_en_in of master PHY must <br> be tied to 1'b0. <br> Value After Reset: 0x0" |
| 0 | R   | rxclk_rxhs_clk_en_out   | "Description: Output rxclk_rxhs_clk_en_out of master PHY <br> should be connected to input rxclk_rxhs_clk_en_out of <br> master PHY. Output rxclk_rxhs_clk_en_out of slave PHY <br> should be left floating. <br> Value After Reset: 0x0" |
| Bits  | Access Mode   | Name  | Description |

<span id = "jump148_dphy2rxtester_DIG_RD_RX_DUAL_PHY_1">Name=dphy2rxtester_DIG_RD_RX_DUAL_PHY_1,offset=0x149</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 6 | R   | rxclk_rxhs_feed_int_clk_in  | "Description: Input rxclk_rxhs_feed_int_clk_in of slave PHY <br> should be connected to output rxclk_rxhs_feed_int_clk_out <br> of master PHY. Input rxclk_rxhs_feed_int_clk_in of master <br> PHY must be tied to 1'b0. <br> Value After Reset: 0x0" |
| 5 | R   | rxclk_rxhs_feed_int_clk_out   | "Description: Output rxclk_rxhs_feed_int_clk_out of master <br> PHY should be connected to input <br> rxclk_rxhs_feed_int_clk_out of master PHY. Output <br> rxclk_rxhs_feed_int_clk_out of slave PHY should be left <br> floating. <br> Value After Reset: 0x0" |
| 4:3 | R   | rx_rxhs_prog_in[1:0]  | "Description: Input rx_rxhs_prog_in of slave PHY should be <br> connected to output rx_rxhs_prog_out of master PHY. Input <br> rx_rxhs_prog_in of master PHY must be tied to 1'b0. <br> Value After Reset: 0x0" |
| 2:1 | R   | rx_rxhs_prog_out[1:0]   | "Description: Output rx_rxhs_prog_out of master PHY <br> should be connected to input rx_rxhs_prog_out of master <br> PHY. Output rx_rxhs_prog_out of slave PHY should be left <br> floating. <br> Value After Reset: 0x0" |
| 0 | R   | ulpsactivenotclk_in   | "Description: Input ulpsactivenotclk_in of slave PHY should <br> be connected to output ulpsactivenotclk of master PHY. Input <br> ulpsactivenotclk_in of master PHY must be tied to 1'b0. <br> Value After Reset: 0x0" |

<span id = "jump149_dphy2rxtester_DIG_RD_RX_DUAL_PHY_2">Name=dphy2rxtester_DIG_RD_RX_DUAL_PHY_2,offset=0x14a</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:2 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 1 | R   | launch_des_en_in  | "Description: Input launch_des_en_in of slave PHY should <br> be connected to output launch_des_en_out of master PHY. <br> Input launch_des_en_in of master PHY must be tied to 1'b0. <br> Value After Reset: 0x0" |
| 0 | R   | launch_des_en_out   | "Description: Output launch_des_en_out of master PHY <br> should be connected to input launch_des_en_out of master <br> PHY. Output launch_des_en_out of slave PHY should be left <br> floating. <br> Value After Reset: 0x0" |

<span id = "jump150_dphy2rxtester_DIG_RDWR_RX_CB_0">Name=dphy2rxtester_DIG_RDWR_RX_CB_0,offset=0x1aa</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 6:5 | R/W   | cb_sel_vrefcd_lprx_rw[1:0]  | "Description: LPTX voltage reference selection: <br> 0 : 1100mV <br> 1 : 1200mV <br> Value After Reset: 0x1" |
| 4:2 | R/W   | cb_sel_v400_prog_rw[2:0]  | "Description: Select value of cb_v400 <br> 1XX : 400mV <br> 011 : 450mV <br> 010 : 350mV <br> 001 : 300mV <br> 000 : 200mV <br> Value After Reset: 0x4" |
| 1 | R/W   | cb_sel_chop_clk_rw  | "Description: Select bandgap clock source: <br> 0 : Internal oscillator (internal clk source) <br> 1 : External clock signal (cb_chop_clk) <br> Value After Reset: 0x1" |
| 0 | R/W   | cb_chop_clk_en_rw   | "Description: Bandgap chop clock enable <br> 0 : Chop clock gated <br> 1 : Chop clock switching <br> Value After Reset: 0x1" |

<span id = "jump151_dphy2rxtester_DIG_RDWR_RX_CB_1">Name=dphy2rxtester_DIG_RDWR_RX_CB_1,offset=0x1ab</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 6 | R/W   | cb_atb_vbe_sel_rw   | "Description: VBe selection to Analog Test Bus <br> Value After Reset: 0x0" |
| 5:3 | R/W   | txlp_prog_rw[2:0]   | "Description: LP-TX programmability <br> Value After Reset: 0x0"  |
| 2 | R/W   | cb_sel_vreflptx_prog_rw   | "Description: LPRX contention detector voltage reference <br> selection: <br> 00 : 275mV <br> 01 : 300mV <br> 10 : 325mV <br> 11: 350mV <br> Value After Reset: 0x1" |
| 1:0 | R/W   | cb_sel_vref_lprx_rw[1:0]  | "Description: LPRX voltage reference selection: <br> 00 : 600mV <br> 01 : 625mV <br> 10 : 650mV <br> 11 : 675mV <br> Value After Reset: 0x1" |

<span id = "jump152_dphy2rxtester_DIG_RDWR_RX_CB_2">Name=dphy2rxtester_DIG_RDWR_RX_CB_2,offset=0x1ac</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 6 | R/W   | rx_rxlp_bias_prog_rw  | "Description: LP-RX biasing control <br> Value After Reset: 0x0"  |
| 5:4 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 3 | R/W   | rx_cb_pre_iref_on_rw  | "Description: common block reference current control <br> Value After Reset: 0x1" |
| 2 | R/W   | cb_atb_ext_con_rw   | "Description: allows direct connecting ATB line into ATB pin: <br> 0 : disable <br> 1 : enable <br> Value After Reset: 0x0" |
| 1:0 | R/W   | cb_atb_sel_rw[1:0]  | "Description: Analog Test Bus selection: <br> cb_atb_sel[1]: <br> 0 : ATB LINE (atb_line) <br> 1 : External resistors <br> cb_atb_sel[0]: <br> 0 : DAC <br> 1 : TX/RX replica <br> Value After Reset: 0x3" |

<span id = "jump153_dphy2rxtester_DIG_RDWR_RX_CB_3">Name=dphy2rxtester_DIG_RDWR_RX_CB_3,offset=0x1ad</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7 | R/W   | cb_lpibias_en_ovr_en_rw   | "Description: Override Enable voltage control to LPTX and <br> currents for LPTX, LPRX <br> Value After Reset: 0x0" |
| 6 | R/W   | cb_bg_en_ovr_rw   | "Description: Bandgap enable override <br> Value After Reset: 0x0"  |
| 5 | R/W   | cb_bg_en_ovr_en_rw  | "Description: Bandgap enable override <br> Value After Reset: 0x0"  |
| 4 | R/W   | cb_atb_comp_clk_ovr_rw  | "Description: Clock used in analog comparator override <br> Value After Reset: 0x0" |
| 3 | R/W   | cb_atb_comp_clk_ovr_en_rw   | "Description: Clock used in analog comparator override <br> Value After Reset: 0x0" |
| 2:0 | R/W   | Reserved  | "Description: Reserved <br> Value After Reset: 0x0" |

<span id = "jump154_dphy2rxtester_DIG_RDWR_RX_CB_4">Name=dphy2rxtester_DIG_RDWR_RX_CB_4,offset=0x1ae</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7 | R/W   | cb_atb_on_ovr_en_rw   | "Description: Analog Test Bus enable override <br> Value After Reset: 0x0"  |
| 6:3 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 2 | R/W   | cb_on_ovr_rw  | "Description: Common Block power on override control <br> Value After Reset: 0x0" |
| 1 | R/W   | cb_on_ovr_en_rw   | "Description: Common Block power on override control <br> Value After Reset: 0x0" |
| 0 | R/W   | cb_lpibias_en_ovr_rw  | "Description: Override Enable voltage control to LPTX and <br> currents for LPTX, LPRX <br> Value After Reset: 0x0" |

<span id = "jump155_dphy2rxtester_DIG_RDWR_RX_CB_5">Name=dphy2rxtester_DIG_RDWR_RX_CB_5,offset=0x1af</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:1 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 0 | R/W   | cb_atb_on_ovr_rw  | "Description: Analog Test Bus enable override <br> Value After Reset: 0x0"  |

<span id = "jump156_dphy2rxtester_DIG_RDWR_RX_CB_6">Name=dphy2rxtester_DIG_RDWR_RX_CB_6,offset=0x1b0</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:5 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 4 | R/W   | rx_cb_lb_en_rext_if_rw  | "Description: Static termination driver test, REXT enable <br> Value After Reset: 0x0"  |
| 3:1 | R/W   | rx_cb_lb_setrx_if_rw[2:0]   | "Description: comparator threshold (resistance mismatch to <br> REXT) <br> : 3'b111: -20% <br> : 3'b011: -15% <br> : 3'b101: -10% <br> : 3'b001: -5% <br> : 3'b110: 5% <br> : 3'b010: 10% <br> : 3'b100: 15% <br> : 3'b000: 20% <br> Value After Reset: 0x0" |
| 0 | R/W   | rx_cb_ibias_en_if_rw  | "Description: Enable currents for LP-TX, LP-RX and HS-RX <br> Value After Reset: 0x1" |

<span id = "jump157_dphy2rxtester_DIG_RD_RX_ANA_CB_0">Name=dphy2rxtester_DIG_RD_RX_ANA_CB_0,offset=0x1c4</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:6 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 5 | R   | cb_on   | "Description: Common block level shifter enable <br> Value After Reset: 0x0"  |
| 4 | R   | cb_lpibias_en   | "Description: Enable voltage currents for LP-TX and LP-RX <br> Value After Reset: 0x0"  |
| 3 | R   | cb_ical_x4  | "Description: Programmable current for external resistor <br> calibration <br> Value After Reset: 0x0" |
| 2 | R   | cb_bg_en  | "Description: Bandgap enable <br> Value After Reset: 0x0" |
| 1 | R   | cb_atb_on   | "Description: Analog test bus enable <br> Value After Reset: 0x0" |
| 0 | R   | cb_atb_comp_clk   | "Description: Analog test bus comparator clock <br> Value After Reset: 0x0" |

<span id = "jump158_dphy2rxtester_DIG_RDWR_RX_DAC_0">Name=dphy2rxtester_DIG_RDWR_RX_DAC_0,offset=0x1da</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:2 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 1 | R/W   | adc_done_clear_rw   | "Description: Clears last ADC procedure status <br> Value After Reset: 0x0" |
| 0 | R/W   | adc_en_rw   | "Description: ADC enable, triggers ADC conversion <br> Value After Reset: 0x0"  |

<span id = "jump159_dphy2rxtester_DIG_RDWR_RX_DAC_1">Name=dphy2rxtester_DIG_RDWR_RX_DAC_1,offset=0x1db</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:0 | R/W   | cb_dac_prog_ovr_rw[7:0]   | "Description: Digital word to be translated to analog voltage <br> override <br> Value After Reset: 0x0" |

<span id = "jump160_dphy2rxtester_DIG_RDWR_RX_DAC_2">Name=dphy2rxtester_DIG_RDWR_RX_DAC_2,offset=0x1dc</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:2 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 1:0 | R/W   | cb_dac_prog_ovr_rw[9:8]   | "Description: Digital word to be translated to analog voltage <br> override <br> Value After Reset: 0x0" |

<span id = "jump161_dphy2rxtester_DIG_RDWR_RX_DAC_3">Name=dphy2rxtester_DIG_RDWR_RX_DAC_3,offset=0x1dd</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:1 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 0 | R/W   | cb_dac_prog_ovr_en_rw   | "Description: Digital word to be translated to analog voltage <br> override enable <br> Value After Reset: 0x0" |

<span id = "jump162_dphy2rxtester_DIG_RD_RX_DAC_0">Name=dphy2rxtester_DIG_RD_RX_DAC_0,offset=0x1f2</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:1 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 0 | R   | adc_done  | "Description: Done flag for observation in ADC machine <br> Value After Reset: 0x0" |

<span id = "jump163_dphy2rxtester_DIG_RD_RX_DAC_1">Name=dphy2rxtester_DIG_RD_RX_DAC_1,offset=0x1f3</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:0 | R   | cb_dac_prog[7:0]  | "Description: ADC digital word representing analog voltage <br> SAR algorithm result <br> Value After Reset: 0x0" |

<span id = "jump164_dphy2rxtester_DIG_RD_RX_DAC_2">Name=dphy2rxtester_DIG_RD_RX_DAC_2,offset=0x1f4</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:2 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 1:0 | R   | cb_dac_prog[9:8]  | "Description: ADC digital word representing analog voltage <br> SAR algorithm result <br> Value After Reset: 0x0" |

<span id = "jump165_dphy2rxtester_DIG_RDWR_RX_TERM_CAL_0">Name=dphy2rxtester_DIG_RDWR_RX_TERM_CAL_0,offset=0x209</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:4 | R/W   | cb_cal_repl_ovr_rw[3:0]   | "Description: Calibration word for termination lower section <br> override <br> Value After Reset: 0x0" |
| 3:2 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 1 | R/W   | cb_cal_en_ovr_rw  | "Description: Allow to override the lower part termination <br> control <br> Value After Reset: 0x0" |
| 0 | R/W   | cb_cal_en_ovr_en_rw   | "Description: Allow to override the lower part termination <br> control <br> Value After Reset: 0x0" |

<span id = "jump166_dphy2rxtester_DIG_RDWR_RX_TERM_CAL_1">Name=dphy2rxtester_DIG_RDWR_RX_TERM_CAL_1,offset=0x20a</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7 | R/W   | cb_en_45_ohm_rw   | "Description: Selection for 45ohm termination impedance <br> Value After Reset: 0x0"  |
| 6:1 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 0 | R/W   | cb_cal_repl_ovr_en_rw   | "Description: Calibration word for termination lower section <br> replica override enable <br> Value After Reset: 0x0" |

<span id = "jump167_dphy2rxtester_DIG_RDWR_RX_TERM_CAL_2">Name=dphy2rxtester_DIG_RDWR_RX_TERM_CAL_2,offset=0x20b</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:2 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 1 | R/W   | cb_ical_x4_ovr_rw   | "Description: Programming current for termination <br> calibration algorithm override <br> Value After Reset: 0x0" |
| 0 | R/W   | cb_ical_x4_ovr_en_rw  | "Description: Programming current for termination <br> calibration algorithm override <br> Value After Reset: 0x0" |

<span id = "jump168_dphy2rxtester_DIG_RD_RX_TERM_CAL_0">Name=dphy2rxtester_DIG_RD_RX_TERM_CAL_0,offset=0x220</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:6 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 5:2 | R   | cb_cal_repl[3:0]  | "Description: Termination lower section replica setting <br> Value After Reset: 0x0"  |
| 1 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 0 | R   | cb_cal_en   | "Description: Termination lower section analog circuitry <br> enable <br> Value After Reset: 0x0" |

<span id = "jump169_dphy2rxtester_DIG_RD_RX_TERM_CAL_1">Name=dphy2rxtester_DIG_RD_RX_TERM_CAL_1,offset=0x221</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7 | R   | rescal_done   | "Description: Lower section termination calibration algorithm <br> done <br> Value After Reset: 0x0" |
| 6 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 5 | R   | rescal_en   | "Description: Lower section termination calibration algorithm <br> enable <br> Value After Reset: 0x0" |
| 4 | R   | cb_comp_out   | "Description: Analog comparator output <br> Value After Reset: 0x0" |
| 3:0 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |

<span id = "jump170_dphy2rxtester_DIG_RD_RX_TERM_CAL_2">Name=dphy2rxtester_DIG_RD_RX_TERM_CAL_2,offset=0x222</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:1 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 0 | R   | rescal_error  | "Description: Termination lower section calibration algorithm <br> error <br> This bit corresponds to a multi-toggle flag which is not <br> considered an error <br> Value After Reset: 0x0" |

<span id = "jump171_dphy2rxtester_DIG_RDWR_RX_NOREXTTUNE_0">Name=dphy2rxtester_DIG_RDWR_RX_NOREXTTUNE_0,offset=0x237</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:0 | R/W   | count_ref_rw[7:0]   | "Description: Termination calibration without REXT decision <br> threshold (to increase/decrease resistance) <br> Value After Reset: 0x96"  |

<span id = "jump172_dphy2rxtester_DIG_RDWR_RX_NOREXTTUNE_1">Name=dphy2rxtester_DIG_RDWR_RX_NOREXTTUNE_1,offset=0x238</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:2 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 1:0 | R/W   | count_ref_rw[9:8]   | "Description: Termination calibration without REXT decision <br> threshold (to increase/decrease resistance) <br> Value After Reset: 0x0" |

<span id = "jump173_dphy2rxtester_DIG_RDWR_RX_NOREXTTUNE_2">Name=dphy2rxtester_DIG_RDWR_RX_NOREXTTUNE_2,offset=0x239</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:4 | R/W   | setr_min_rw[3:0]  | "Description: Termination calibration without REXT minimum <br> oscillation threshold <br> Value After Reset: 0x4" |
| 3:0 | R/W   | setr_max_rw[3:0]  | "Description: Termination calibration without REXT <br> maximum oscillation threshold <br> Value After Reset: 0xb" |

<span id = "jump174_dphy2rxtester_DIG_RDWR_RX_NOREXTTUNE_3">Name=dphy2rxtester_DIG_RDWR_RX_NOREXTTUNE_3,offset=0x23a</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:4 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 3:0 | R/W   | setr_typ_rw[3:0]  | "Description: Termination calibration without REXT typical <br> oscillation threshold <br> Value After Reset: 0x7" |

<span id = "jump175_dphy2rxtester_DIG_RDWR_RX_NOREXTTUNE_4">Name=dphy2rxtester_DIG_RDWR_RX_NOREXTTUNE_4,offset=0x23b</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:0 | R/W   | stability_time_rw[7:0]  | "Description: Additional stability time for internal oscillator <br> used for termination calibration without REXT <br> Value After Reset: 0x0" |

<span id = "jump176_dphy2rxtester_DIG_RDWR_RX_NOREXTTUNE_5">Name=dphy2rxtester_DIG_RDWR_RX_NOREXTTUNE_5,offset=0x23c</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:5 | R/W   | rx_rxhs_setr_ovr_rw[2:0]  | "Description: Termination calibration word override (needs <br> rx_rxhs_setr_ovr_en = 1'b1) <br> Value After Reset: 0x0" |
| 4 | R/W   | rx_rxhs_setr_ovr_en_rw  | "Description: Termination calibration word override enable <br> Value After Reset: 0x0" |
| 3 | R/W   | rxclk_rxhs_osc_res_en_ovr_rw  | "Description: Oscillator mode (poly/MOS) to analog circuitry <br> override <br> Value After Reset: 0x0" |
| 2 | R/W   | "rxclk_rxhs_osc_res_en_ovr_en_r <br> w"  | "Description: Oscillator mode (poly/MOS) to analog circuitry <br> override enable <br> Value After Reset: 0x0" |
| 1 | R/W   | rxclk_rxhs_osc_pon_ovr_rw   | "Description: Oscillator power-on override <br> Value After Reset: 0x0" |
| 0 | R/W   | rxclk_rxhs_osc_pon_ovr_en_rw  | "Description: Oscillator power-on override enable <br> Value After Reset: 0x0"  |

<span id = "jump177_dphy2rxtester_DIG_RDWR_RX_NOREXTTUNE_6">Name=dphy2rxtester_DIG_RDWR_RX_NOREXTTUNE_6,offset=0x23d</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:4 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 3 | R/W   | burnin_cal_en_ovr_rw  | "Description: Burnin oscillator setting override value (needs <br> burnin_cal_en_ovr_en = 1'b1) <br> Value After Reset: 0x0" |
| 2 | R/W   | burnin_cal_en_ovr_en_rw   | "Description: Burnin oscillator setting override value (needs <br> burnin_cal_en_ovr_en = 1'b1) <br> Value After Reset: 0x0" |
| 1 | R/W   | norexttune_done_ovr_rw  | "Description: Termination calibration (without external <br> reference resistor) override control <br> Value After Reset: 0x0" |
| 0 | R/W   | norexttune_done_ovr_en_rw   | "Description: Termination calibration (without external <br> reference resistor) override control <br> Value After Reset: 0x0" |

<span id = "jump178_dphy2rxtester_DIG_RD_RX_NOREXTTUNE_0">Name=dphy2rxtester_DIG_RD_RX_NOREXTTUNE_0,offset=0x252</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:0 | R   | count_osc0[7:0]   | "Description: Counter Oscillator <br> Value After Reset: 0x0" |

<span id = "jump179_dphy2rxtester_DIG_RD_RX_NOREXTTUNE_1">Name=dphy2rxtester_DIG_RD_RX_NOREXTTUNE_1,offset=0x253</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:2 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 1:0 | R   | count_osc0[9:8]   | "Description: Counter Oscillator <br> Value After Reset: 0x0" |

<span id = "jump180_dphy2rxtester_DIG_RD_RX_NOREXTTUNE_2">Name=dphy2rxtester_DIG_RD_RX_NOREXTTUNE_2,offset=0x254</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:0 | R   | count_osc1[7:0]   | "Description: Counter oscillator <br> Value After Reset: 0x0" |

<span id = "jump181_dphy2rxtester_DIG_RD_RX_NOREXTTUNE_3">Name=dphy2rxtester_DIG_RD_RX_NOREXTTUNE_3,offset=0x255</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:6 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 5:2 | R   | setr_burnin[3:0]  | "Description: NOREXT calibration result word <br> Value After Reset: 0x0" |
| 1:0 | R   | count_osc1[9:8]   | "Description: Counter oscillator <br> Value After Reset: 0x0" |

<span id = "jump182_dphy2rxtester_DIG_RD_RX_NOREXTTUNE_4">Name=dphy2rxtester_DIG_RD_RX_NOREXTTUNE_4,offset=0x256</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 6 | R   | noext_burn_error  | "Description: Termination calibration without external resistor <br> error <br> Value After Reset: 0x0" |
| 5 | R   | norexttune_done   | "Description: Termination calibration without external resistor <br> done <br> Value After Reset: 0x0" |
| 4:2 | R   | rx_rxhs_setr[2:0]   | "Description: Termination setting <br> Value After Reset: 0x0"  |
| 1 | R   | rxclk_rxhs_osc_res_en   | "Description: Burn-in oscilator mode enable <br> Value After Reset: 0x0"  |
| 0 | R   | rxclk_rxhs_osc_pon  | "Description: Burn-in oscilator power on <br> Value After Reset: 0x0" |

<span id = "jump183_dphy2rxtester_DIG_RDWR_RX_CLKLANE_LANE_0">Name=dphy2rxtester_DIG_RDWR_RX_CLKLANE_LANE_0,offset=0x301</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7 | R/W   | hsrx_en_bypass_clklane_rw   | "Description: Clock lane HS receiver override enable <br> Value After Reset: 0x0" |
| 6 | R/W   | bintpon_clklane_rw  | "Description: Bias block power-on; can be overridden if <br> bypass signal is 1'b1 <br> Value After Reset: 0x0" |
| 5 | R/W   | bintpon_bypass_clklane_rw   | "Description: Bias block power-on bypass override <br> Value After Reset: 0x0"  |
| 4:1 | R/W   | atb_sel_clklane_rw[3:0]   | "Description: Analog Test Bus signals selection: <br> 000: disconnected <br> 001: vp <br> 010: vpclk <br> 011: gd <br> 100: Voltage steering termination switches <br> Value After Reset: 0x0" |
| 0 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |

<span id = "jump184_dphy2rxtester_DIG_RDWR_RX_CLKLANE_LANE_1">Name=dphy2rxtester_DIG_RDWR_RX_CLKLANE_LANE_1,offset=0x302</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:5 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 4 | R/W   | hsrxpon_if_clklane_rw   | "Description: Power on of RX HS <br> Value After Reset: 0x0"  |
| 3 | R/W   | hsrxpon_bypass_clklane_rw   | "Description: Power on of RX HS bypass bit <br> Value After Reset: 0x0" |
| 2 | R/W   | hsrxenterm_if_clklane_rw  | "Description: RX HS enable term bit <br> Value After Reset: 0x0"  |
| 1 | R/W   | hsrxenterm_bypass_clklane_rw  | "Description: RX HS enable term bypass bit <br> Value After Reset: 0x0" |
| 0 | R/W   | hsrx_en_if_clklane_tester_rw  | "Description: HS RX clock lane enable <br> Value After Reset: 0x0"  |

<span id = "jump185_dphy2rxtester_DIG_RDWR_RX_CLKLANE_LANE_3">Name=dphy2rxtester_DIG_RDWR_RX_CLKLANE_LANE_3,offset=0x304</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7 | R/W   | lprxponcd_bypass_clklane_rw   | "Description: Power on the low power contention detector <br> receiver bypass control <br> Value After Reset: 0x0" |
| 6:0 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |

<span id = "jump186_dphy2rxtester_DIG_RDWR_RX_CLKLANE_LANE_4">Name=dphy2rxtester_DIG_RDWR_RX_CLKLANE_LANE_4,offset=0x305</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:5 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 4 | R/W   | lprxponulp_clklane_rw   | "Description: Power on of ULP mode <br> Value After Reset: 0x0" |
| 3 | R/W   | lprxponulp_bypass_clklane_rw  | "Description: Power on of ULP mode of bypass control <br> Value After Reset: 0x0" |
| 2 | R/W   | lprxponlp_clklane_rw  | "Description: Power on of the low power receiver <br> Value After Reset: 0x0" |
| 1 | R/W   | lprxponlp_bypass_clklane_rw   | "Description: Power on of the low power receiver bypass <br> control <br> Value After Reset: 0x0" |
| 0 | R/W   | lprxponcd_clklane_rw  | "Description: Power on the low power contention detector <br> receiver <br> Value After Reset: 0x0" |

<span id = "jump187_dphy2rxtester_DIG_RDWR_RX_CLKLANE_LANE_6">Name=dphy2rxtester_DIG_RDWR_RX_CLKLANE_LANE_6,offset=0x307</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7 | R/W   | "rxclk_rxhs_pull_long_channel_if_r <br> w"  | "Description: RX HS pull long channel <br> Value After Reset: 0x0"  |
| 6 | R/W   | rxclk_rxhs_int_clk_sel_rw   | "Description: RX HS internal clock selection <br> Value After Reset: 0x0" |
| 5 | R/W   | "rxclk_rxhs_feed_int_clk_ovr_en_r <br> w"  | "Description: RX HS source data override enable control <br> Value After Reset: 0x0"  |
| 4 | R/W   | rxclk_rxhs_feed_int_clk_ovr_rw  | "Description: RX HS source data override <br> Value After Reset: 0x0" |
| 3 | R/W   | rxclk_rxhs_ddr_clk_en_if_rw   | "Description: RX HS DDR clock enable bit <br> Value After Reset: 0x0" |
| 2 | R/W   | "rxclk_rxhs_clk_to_long_channel_if_rw"  | "Description: RX HS clock to long channel bits <br> Value After Reset: 0x0" |
| 1 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 0 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |

<span id = "jump188_dphy2rxtester_DIG_RDWR_RX_CLKLANE_LANE_7">Name=dphy2rxtester_DIG_RDWR_RX_CLKLANE_LANE_7,offset=0x308</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:5 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 4 | R/W   | rxclk_rxhs_rx_en200mode_if_rw   | "Description: Clock lane's 200 ohm differential termination <br> enable control <br> Value After Reset: 0x0" |
| 3 | R/W   | rxclk_rxhs_ddr_clk_sel_if_rw  | "Description: DDR clock lane source selection control <br> (internal or external through long channel) <br> Value After Reset: 0x0" |
| 2:1 | R/W   | "rxclk_rxhs_ddr_clk_div_ovr_rw[1:0]" | "Description: Clock lane's DDR clock division factor override <br> Value After Reset: 0x0"  |
| 0 | R/W   | "rxclk_rxhs_ddr_clk_div_ovr_en_rw"  | "Description: Clock lane's DDR clock division factor override <br> enable <br> Value After Reset: 0x0" |

<span id = "jump189_dphy2rxtester_DIG_RDWR_RX_CLKLANE_LANE_8">Name=dphy2rxtester_DIG_RDWR_RX_CLKLANE_LANE_8,offset=0x309</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 6:3 | R/W   | rxclk_lb_prog_if_rw[3:0]  | "Description: clock lane receiver biasing currents <br> Value After Reset: 0xf" |
| 2 | R/W   | rxclk_lb_res_cm_en_if_rw  | "Description: clock lane static termination driver middle point <br> pull down enable <br> Value After Reset: 0x0" |
| 1 | R/W   | rxclk_lb_res_dn_en_if_rw  | "Description: clock lane static termination driver test dn line <br> enable <br> Value After Reset: 0x0" |
| 0 | R/W   | rxclk_lb_res_dp_en_if_rw  | "Description: clock lane static termination driver test dp line <br> enable <br> Value After Reset: 0x0" |

<span id = "jump190_dphy2rxtester_DIG_RD_RX_CLKLANE_LANE_0">Name=dphy2rxtester_DIG_RD_RX_CLKLANE_LANE_0,offset=0x32b</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 6:5 | R   | lprxdoutlp_clklane_if[1:0]  | "Description: LP-RX receiver outputs <br> Value After Reset: 0x0" |
| 4:3 | R   | lprxdoutcd_clklane_if[1:0]  | "Description: LP-CD receiver outputs <br> Value After Reset: 0x0" |
| 2 | R   | hsrx_en_if_clklane  | "Description: HS RX clock lane enable <br> Value After Reset: 0x0"  |
| 1 | R   | enable_clklane  | "Description: Enable signal for clock lane <br> Value After Reset: 0x0" |
| 0 | R   | bintpon_if_clklane  | "Description: Bias block power-on override enable <br> Value After Reset: 0x0"  |

<span id = "jump191_dphy2rxtester_DIG_RD_RX_CLKLANE_LANE_1">Name=dphy2rxtester_DIG_RD_RX_CLKLANE_LANE_1,offset=0x32c</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:2 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 1:0 | R   | lprxdoutulp_clklane_if[1:0]   | "Description: Low power RX ULP output data <br> Value After Reset: 0x0" |

<span id = "jump192_dphy2rxtester_DIG_RD_RX_CLKLANE_LANE_2">Name=dphy2rxtester_DIG_RD_RX_CLKLANE_LANE_2,offset=0x32d</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7 | R   | rxclk_rxhs_rx_enterm_if   | "Description: Clock lane HS termination enable <br> Value After Reset: 0x0" |
| 6 | R   | rxclk_rxhs_rx_enlogic_if  | "Description: Clock lane level shifter enable <br> Value After Reset: 0x0"  |
| 5 | R   | rxclk_rxhs_rx_en_if   | "Description: Clock lane HS receiver enable <br> Value After Reset: 0x0"  |
| 4 | R   | rxclk_rxhs_osc_out_if   | "Description: Internal burnin oscillator clock <br> Value After Reset: 0x0" |
| 3 | R   | rxclk_rxhs_ddr_clk_if   | "Description: Clock lane's divided DDR clock <br> Value After Reset: 0x0" |
| 2:1 | R   | rxclk_rxhs_ddr_clk_div[1:0]   | "Description: DDR clock division ratio <br> Value After Reset: 0x0" |
| 0 | R   | lsrxclk_clklane   | "Description: Low power clock lane clock <br> Value After Reset: 0x0" |

<span id = "jump193_dphy2rxtester_DIG_RD_RX_CLKLANE_LANE_3">Name=dphy2rxtester_DIG_RD_RX_CLKLANE_LANE_3,offset=0x32e</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:4 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 3 | R   | rxclk_rxlp_ponulp_if  | "Description: Clock lane ULP receiver <br> Value After Reset: 0x0"  |
| 2 | R   | rxclk_rxlp_ponlp_if   | "Description: Clock lane LP receiver <br> Value After Reset: 0x0" |
| 1 | R   | rxclk_rxlp_poncd_if   | "Description: Clock lane LP contention detector <br> Value After Reset: 0x0"  |
| 0 | R   | rxclk_rxhs_rx_pon_if  | "Description: Clock lane HS receiver power on <br> Value After Reset: 0x0"  |

<span id = "jump194_dphy2rxtester_DIG_RDWR_RX_CLKLANE_OFFSET_CAL_0">Name=dphy2rxtester_DIG_RDWR_RX_CLKLANE_OFFSET_CAL_0,offset=0x37a</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:2 | R/W   | "rxclk_rxhs_clk_offset_cal_ovr_rw[ <br> 5:0]" | "Description: RX HS clock offset calibration override control <br> Value After Reset: 0x0"  |
| 1 | R/W   | rxclk_caldone_ovr_rw  | "Description: Clock lane offset calibration done override <br> Value After Reset: 0x0"  |
| 0 | R/W   | rxclk_caldone_ovr_en_rw   | "Description: Clock lane offset calibration done override <br> enable <br> Value After Reset: 0x0" |

<span id = "jump195_dphy2rxtester_DIG_RDWR_RX_CLKLANE_OFFSET_CAL_1">Name=dphy2rxtester_DIG_RDWR_RX_CLKLANE_OFFSET_CAL_1,offset=0x37b</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:5 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 4 | R/W   | rxclk_start_calibration_ovr_rw  | "Description: Clock lane digital offset start calibration <br> override enable control <br> Value After Reset: 0x0" |
| 3 | R/W   | rxclk_start_calibration_ovr_en_rw   | "Description: Clock lane digital offset start calibration <br> override enable control <br> Value After Reset: 0x0" |
| 2 | R/W   | "rxclk_rxhs_start_calibration_ovr_r <br> w"  | "Description: Clock lane analog offset start calibration <br> override enable control <br> Value After Reset: 0x0" |
| 1 | R/W   | "rxclk_rxhs_start_calibration_ovr_e <br> n_rw" | "Description: Clock lane analog offset start calibration <br> override enable control <br> Value After Reset: 0x0" |
| 0 | R/W   | "rxclk_rxhs_clk_offset_cal_ovr_en_rw"  | "Description: RX HS clock offset calibration override enable <br> control <br> Value After Reset: 0x0" |

<span id = "jump196_dphy2rxtester_DIG_RD_RX_CLKLANE_OFFSET_CAL_0">Name=dphy2rxtester_DIG_RD_RX_CLKLANE_OFFSET_CAL_0,offset=0x39d</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:6 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 5 | R   | rxclk_rxhs_clk_m_cal  | "Description: Clock lane offset calibration m-line comparator <br> output <br> Value After Reset: 0x0" |
| 4:1 | R   | rxclk_errcal[3:0]   | "Description: Clock lane offset calibration error <br> rxclk_errcal[3:0]=0x1 This value corresponds to a <br> multi-toggle flag which is not considered an error <br> Value After Reset: 0x0" |
| 0 | R   | rxclk_caldone   | "Description: Clock lane offset calibration done <br> Value After Reset: 0x0" |

<span id = "jump197_dphy2rxtester_DIG_RD_RX_CLKLANE_OFFSET_CAL_1">Name=dphy2rxtester_DIG_RD_RX_CLKLANE_OFFSET_CAL_1,offset=0x39e</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7 | R   | rxclk_rxhs_start_calibration  | "Description: Clock lane analog offset start calibration <br> Value After Reset: 0x0" |
| 6 | R   | rxclk_rxhs_clk_p_cal  | "Description: Clock lane offset calibration p-line comparator <br> output <br> Value After Reset: 0x0" |
| 5:0 | R   | rxclk_rxhs_clk_offset_cal[5:0]  | "Description: Clock lane offset calibration setting <br> Value After Reset: 0x0"  |

<span id = "jump198_dphy2rxtester_DIG_RD_RX_CLKLANE_OFFSET_CAL_2">Name=dphy2rxtester_DIG_RD_RX_CLKLANE_OFFSET_CAL_2,offset=0x39f</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:1 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 0 | R   | rxclk_start_calibration   | "Description: Clock lane digital offset start calibration <br> Value After Reset: 0x0"  |

<span id = "jump199_dphy2rxtester_DIG_RDWR_RX_LANE0_LANE_0">Name=dphy2rxtester_DIG_RDWR_RX_LANE0_LANE_0,offset=0x501</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7 | R/W   | hsrx_en_bypass_lane0_rw   | "Description: HS RX enable bypass <br> Value After Reset: 0x0"  |
| 6 | R/W   | bintpon_lane0_rw  | "Description: Bias block power-on; can be overridden if <br> bypass signal is 1'b1 <br> Value After Reset: 0x0" |
| 5 | R/W   | bintpon_bypass_lane0_rw   | "Description: Bias block power-on bypass override <br> Value After Reset: 0x0"  |
| 4:1 | R/W   | atb_sel_lane0_rw[3:0]   | "Description: Analog Test Bus signals selection: <br> Value After Reset: 0x0" |
| 0 | R/W   | atb_lptx1200_on_lane0_rw  | "Description: Selection to to probe in analog test bus LP <br> transmitter voltage reference <br> Value After Reset: 0x0" |

<span id = "jump200_dphy2rxtester_DIG_RDWR_RX_LANE0_LANE_1">Name=dphy2rxtester_DIG_RDWR_RX_LANE0_LANE_1,offset=0x502</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:5 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 4 | R/W   | hsrxpon_if_lane0_rw   | "Description: Power on of the RX HS <br> Value After Reset: 0x0"  |
| 3 | R/W   | hsrxpon_bypass_lane0_rw   | "Description: Power on of the RX HS bypass control <br> Value After Reset: 0x0" |
| 2 | R/W   | hsrxenterm_if_lane0_rw  | "Description: RX HS enable term <br> Value After Reset: 0x0"  |
| 1 | R/W   | hsrxenterm_bypass_lane0_rw  | "Description: Bypass control of RX high speed enable term <br> Value After Reset: 0x0"  |
| 0 | R/W   | hsrx_en_if_lane0_tester_rw  | "Description: HS RX enable for tester <br> Value After Reset: 0x0"  |

<span id = "jump201_dphy2rxtester_DIG_RDWR_RX_LANE0_LANE_3">Name=dphy2rxtester_DIG_RDWR_RX_LANE0_LANE_3,offset=0x504</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7 | R/W   | lprxponcd_bypass_lane0_rw   | "Description: LP RX Contention Detector power-on bypass <br> override <br> Value After Reset: 0x0" |
| 6:0 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |

<span id = "jump202_dphy2rxtester_DIG_RDWR_RX_LANE0_LANE_4">Name=dphy2rxtester_DIG_RDWR_RX_LANE0_LANE_4,offset=0x505</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:6 | R/W   | lptxdin_lane0_rw[1:0]   | "Description: LP TX Driver Data input, can be overridden if <br> bypass signal is 1'b1 <br> Value After Reset: 0x0" |
| 5 | R/W   | lptxdin_bypass_lane0_rw   | "Description: LP TX Driver Data input bypass override <br> Value After Reset: 0x0"  |
| 4 | R/W   | lprxponulp_lane0_rw   | "Description: LP RX ULP power-on; can be overridden if <br> bypass signal is 1'b1 <br> Value After Reset: 0x0" |
| 3 | R/W   | lprxponulp_bypass_lane0_rw  | "Description: LP RX ULP power-on bypass override <br> Value After Reset: 0x0" |
| 2 | R/W   | lprxponlp_lane0_rw  | "Description: LP RX LP power-on; can be overridden if <br> bypass signal is 1'b1 <br> Value After Reset: 0x0" |
| 1 | R/W   | lprxponlp_bypass_lane0_rw   | "Description: LP RX LP power-on bypass override <br> Value After Reset: 0x0"  |
| 0 | R/W   | lprxponcd_lane0_rw  | "Description: LP RX Contention Detector power-on; can be <br> overridden if bypass signal is 1'b1 <br> Value After Reset: 0x0" |

<span id = "jump203_dphy2rxtester_DIG_RDWR_RX_LANE0_LANE_5">Name=dphy2rxtester_DIG_RDWR_RX_LANE0_LANE_5,offset=0x506</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7 | R/W   | lptxpon_lane0_rw  | "Description: LP TX power-on <br> Value After Reset: 0x0" |
| 6 | R/W   | lptxpon_bypass_lane0_rw   | "Description: LP TX power-on bypass bit <br> Value After Reset: 0x0"  |
| 5 | R/W   | lptxenulp_lane0_rw  | "Description: LP TX enable ULP <br> Value After Reset: 0x0" |
| 4 | R/W   | lptxenulp_bypass_lane0_rw   | "Description: LP TX enable ULP bypass bit <br> Value After Reset: 0x1"  |
| 3 | R/W   | lptxenpulldwn_lane0_rw  | "Description: LP TX enable pull-down <br> Value After Reset: 0x0" |
| 2 | R/W   | lptxenpulldwn_bypass_lane0_rw   | "Description: LP TX enable pull-down bypass bit <br> Value After Reset: 0x0"  |
| 1 | R/W   | lptxena_lane0_rw  | "Description: LP TX enable <br> Value After Reset: 0x0" |
| 0 | R/W   | lptxena_bypass_lane0_rw   | "Description: LP TX enable bypass bit <br> Value After Reset: 0x0"  |

<span id = "jump204_dphy2rxtester_DIG_RDWR_RX_LANE0_LANE_6">Name=dphy2rxtester_DIG_RDWR_RX_LANE0_LANE_6,offset=0x507</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:6 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 5 | R/W   | rx0_rxhs_feed_int_clk_ovr_en_rw   | "Description: HS-RX source clock override enable control for <br> lane 0. Selects between internal clock source or external(receiver) <br> Value After Reset: 0x0" |
| 4 | R/W   | rx0_rxhs_feed_int_clk_ovr_rw  | "Description: HS-RX source clock override control for lane 0. <br> Selects between internal clock source or external (receiver) <br> Value After Reset: 0x0" |
| 3:1 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 0 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |

<span id = "jump205_dphy2rxtester_DIG_RDWR_RX_LANE0_LANE_7">Name=dphy2rxtester_DIG_RDWR_RX_LANE0_LANE_7,offset=0x508</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:6 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 5 | R/W   | "rx0_rxhs_clk_from_long_channel_ <br> if_rw"  | "Description: RX HS clock from long channel <br> Value After Reset: 0x0"  |
| 4 | R/W   | recal_lane0_ovr_rw  | "Description: Override Enable voltage control for recal <br> Value After Reset: 0x0"  |
| 3 | R/W   | recal_lane0_ovr_en_rw   | "Description: Override Enable voltage control for recal <br> Value After Reset: 0x0"  |
| 2:0 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |

<span id = "jump206_dphy2rxtester_DIG_RDWR_RX_LANE0_LANE_8">Name=dphy2rxtester_DIG_RDWR_RX_LANE0_LANE_8,offset=0x509</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7 | R/W   | rx_des_en_lane0_rw  | "Description: RX deserializer enable <br> Value After Reset: 0x0" |
| 6 | R/W   | rx_des_en_bypass_lane0_rw   | "Description: RX deserializer enable bypass control <br> Value After Reset: 0x0"  |
| 5 | R/W   | rx0_txlp_sr_bypass_if_rw  | "Description: LP TX slew-rate bypass <br> Value After Reset: 0x0" |
| 4:3 | R/W   | rx0_txlp_eniocont_if_rw[1:0]  | "Description: RX IO continuity enable <br> Value After Reset: 0x0"  |
| 2:0 | R/W   | rx0_rxhs_data_eq_if_rw[2:0]   | "Description: RX HS data equalizer <br> Value After Reset: 0x0" |

<span id = "jump207_dphy2rxtester_DIG_RDWR_RX_LANE0_LANE_9">Name=dphy2rxtester_DIG_RDWR_RX_LANE0_LANE_9,offset=0x50a</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7 | R/W   | "rx0_pm_sample_error_counter_rw"  | "Description: strobe to read the error counter <br> Value After Reset: 0x0" |
| 6 | R/W   | rx0_pm_start_control_ovr_en_rw  | "Description: Pattern matcher start override enable. <br> Value After Reset: 0x0" |
| 5 | R/W   | rx0_pm_start_control_ovr_rw   | "Description: Pattern matcher start override. <br> Value After Reset: 0x0"  |
| 4:1 | R/W   | rx0_pm_mode_r_rw[3:0]   | "Description: Configuration mode for the pattern matcher <br> Value After Reset: 0x7" |
| 0 | R/W   | "rx0_data_retiming_out_swap_sel_rw" | "Description: retiming mux control <br> Value After Reset: 0x0" |

<span id = "jump208_dphy2rxtester_DIG_RDWR_RX_LANE0_LANE_12">Name=dphy2rxtester_DIG_RDWR_RX_LANE0_LANE_12,offset=0x50d</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7 | R/W   | rx0_pm_man_error_latch_rw   | "Description: Allows manual pattern matcher error counter <br> latch. Latching is controlled by <br> rx0_pm_sample_error_counter <br> Value After Reset: 0x0" |
| 6:3 | R/W   | rx0_lb_prog_if_rw[3:0]  | "Description: lane 0 receiver biasing currents <br> Value After Reset: 0xf" |
| 2 | R/W   | rx0_lb_res_cm_en_if_rw  | "Description: lane 0 static termination driver middle point pull <br> down enable <br> Value After Reset: 0x0" |
| 1 | R/W   | rx0_lb_res_dn_en_if_rw  | "Description: lane 0 static termination driver test dn line <br> enable <br> Value After Reset: 0x0" |
| 0 | R/W   | rx0_lb_res_dp_en_if_rw  | "Description: lane 0 static termination driver test dp line <br> enable <br> Value After Reset: 0x0" |

<span id = "jump209_dphy2rxtester_DIG_RD_RX_LANE0_LANE_0">Name=dphy2rxtester_DIG_RD_RX_LANE0_LANE_0,offset=0x52b</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:4 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 3 | R   | rx0_rxhs_deserial_data_en_if  | "Description: HS-RX deserializer reset observation for lane 0 <br> Value After Reset: 0x0"  |
| 2 | R   | hsrx_en_if_lane0  | "Description: HS-RX enable of lane 0 <br> Value After Reset: 0x0" |
| 1 | R   | enable_lane0  | "Description: Signal that passes AFE control from soft macro <br> to lane 0 <br> Value After Reset: 0x0" |
| 0 | R   | bintpon_if_lane0  | "Description: Level shifter enable of lane 0 <br> Value After Reset: 0x0" |

<span id = "jump210_dphy2rxtester_DIG_RD_RX_LANE0_LANE_1">Name=dphy2rxtester_DIG_RD_RX_LANE0_LANE_1,offset=0x52c</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7 | R   | lptxpon_if_lane0  | "Description: LP-TX power on <br> Value After Reset: 0x0" |
| 6 | R   | lptxenulp_if_lane0  | "Description: LP-TX pull up enable (for stopstate) <br> Value After Reset: 0x0" |
| 5 | R   | lptxenpulldn_if_lane0   | "Description: LP-TX pull down enable (for ULP) <br> Value After Reset: 0x0" |
| 4 | R   | lptxena_if_lane0  | "Description: LP-TX driver enable <br> Value After Reset: 0x0"  |
| 3:2 | R   | lptxdin_if_lane0[1:0]   | "Description: LP-TX data in <br> Value After Reset: 0x0"  |
| 1:0 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |

<span id = "jump211_dphy2rxtester_DIG_RD_RX_LANE0_LANE_2">Name=dphy2rxtester_DIG_RD_RX_LANE0_LANE_2,offset=0x52d</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7 | R   | rx0_rxhs_rx_enterm_if   | "Description: RX HS enable term <br> Value After Reset: 0x0"  |
| 6 | R   | rx0_rxhs_rx_enlogic_if  | "Description: RX HS enlogic <br> Value After Reset: 0x0"  |
| 5 | R   | rx0_rxhs_rx_en_if   | "Description: RX HS enable <br> Value After Reset: 0x0" |
| 4:0 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |

<span id = "jump212_dphy2rxtester_DIG_RD_RX_LANE0_LANE_3">Name=dphy2rxtester_DIG_RD_RX_LANE0_LANE_3,offset=0x52e</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:6 | R   | lprxdoutlp_lane0[1:0]   | "Description: LP-RX receiver outputs <br> Value After Reset: 0x0" |
| 5:4 | R   | lprxdoutcd_lane0[1:0]   | "Description: LP-CD receiver outputs <br> Value After Reset: 0x0" |
| 3:1 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 0 | R   | rx0_rxhs_rx_pon_if  | "Description: RX HS power on <br> Value After Reset: 0x0" |

<span id = "jump213_dphy2rxtester_DIG_RD_RX_LANE0_LANE_4">Name=dphy2rxtester_DIG_RD_RX_LANE0_LANE_4,offset=0x52f</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:5 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 4 | R   | rx0_deskewcalfailed_if  | "Description: Deskew calibration failed signal <br> Value After Reset: 0x0" |
| 3 | R   | rx0_deskewcaldone_if  | "Description: Deskew calibration don <br> Value After Reset: 0x0" |
| 2 | R   | lsrxclk_lane0   | "Description: Low speed clock (XOR'ed from data lines) <br> Value After Reset: 0x0" |
| 1:0 | R   | lprxdoutulp_lane0[1:0]  | "Description: LP-RX ULP receiver outputs <br> Value After Reset: 0x0" |

<span id = "jump214_dphy2rxtester_DIG_RD_RX_LANE0_LANE_5">Name=dphy2rxtester_DIG_RD_RX_LANE0_LANE_5,offset=0x530</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:0 | R   | rx0_rxhs_data_if[7:0]   | "Description: RX HS data <br> Value After Reset: 0x0" |

<span id = "jump215_dphy2rxtester_DIG_RD_RX_LANE0_LANE_6">Name=dphy2rxtester_DIG_RD_RX_LANE0_LANE_6,offset=0x531</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:6 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 5 | R   | rx0_pm_error_pm   | "Description: Observation of the error flag generated by the <br> master <br> Value After Reset: 0x0" |
| 4:3 | R   | rx0_txlp_iocont_if[1:0]   | "Description: IO continuity receiver output <br> Value After Reset: 0x0"  |
| 2 | R   | rx0_rxhs_word_clk_if  | "Description: RX HS word clock <br> Value After Reset: 0x0" |
| 1 | R   | rx0_rxhs_feed_int_clk_if  | "Description: RX HS internal clock feedback <br> Value After Reset: 0x0"  |
| 0 | R   | rx0_rxhs_des_en_if  | "Description: RX HS deserializer enable <br> Value After Reset: 0x0"  |

<span id = "jump216_dphy2rxtester_DIG_RD_RX_LANE0_LANE_7">Name=dphy2rxtester_DIG_RD_RX_LANE0_LANE_7,offset=0x532</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:0 | R   | rx0_pm_error_counter[7:0]   | "Description: Error counter value <br> Value After Reset: 0x0"  |

<span id = "jump217_dphy2rxtester_DIG_RD_RX_LANE0_LANE_8">Name=dphy2rxtester_DIG_RD_RX_LANE0_LANE_8,offset=0x533</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:0 | R   | rx0_pm_error_counter[15:8]  | "Description: Error counter value <br> Value After Reset: 0x0"  |

<span id = "jump218_dphy2rxtester_DIG_RD_RX_LANE0_LANE_9">Name=dphy2rxtester_DIG_RD_RX_LANE0_LANE_9,offset=0x534</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:1 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 0 | R   | rx0_pm_start  | "Description: Pattern matcher start flag observation <br> Value After Reset: 0x1" |

<span id = "jump219_dphy2rxtester_DIG_RD_RX_LANE0_AFE_OBS_2">Name=dphy2rxtester_DIG_RD_RX_LANE0_AFE_OBS_2,offset=0x556</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7 | R   | tx0_txlp_enulp  | "Description: LP-TX ULP enable <br> Value After Reset: 0x0" |
| 6 | R   | tx0_txlp_ena  | "Description: LP-TX driver enable <br> Value After Reset: 0x0"  |
| 5 | R   | tx0_txlp_enlogic  | "Description: LP-TX level shifter enable <br> Value After Reset: 0x0" |
| 4 | R   | tx0_txlp_pon  | "Description: LP-TX driver power on <br> Value After Reset: 0x0"  |
| 3:0 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |

<span id = "jump220_dphy2rxtester_DIG_RD_TX_LANE0_AFE_OBS_3">Name=dphy2rxtester_DIG_RD_TX_LANE0_AFE_OBS_3,offset=0x557</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 6 | R   | tx0_rxlp_ponulp   | "Description: LP-RX ULP receiver power on <br> Value After Reset: 0x0"  |
| 5 | R   | tx0_rxlp_ponlp  | "Description: LP-RX LP receiver power on <br> Value After Reset: 0x0" |
| 4 | R   | tx0_rxlp_poncd  | "Description: LP-RX contention detector receiver power on <br> Value After Reset: 0x0"  |
| 3 | R   | tx0_txlp_sr_bypass  | "Description: HS-TX slew rate circuitry bypass <br> Value After Reset: 0x0" |
| 2 | R   | tx0_txlp_enpulldwn  | "Description: LP-TX pull down enable <br> Value After Reset: 0x0" |
| 1:0 | R   | tx0_txlp_din[1:0]   | "Description: LP-TX driver data in <br> Value After Reset: 0x0" |

<span id = "jump221_dphy2rxtester_DIG_RDWR_RX_LANE0_OFFSET_CAL_0">Name=dphy2rxtester_DIG_RDWR_RX_LANE0_OFFSET_CAL_0,offset=0x57b</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7 | R/W   | "rx0_rxhs_data_offset_cal_en_ovr_en_rw" | "Description: Data offset calibration override enable control <br> Value After Reset: 0x0"  |
| 6 | R/W   | rx0_cal_done_ovr_rw   | "Description: Calibration done override enable control <br> Value After Reset: 0x0" |
| 5 | R/W   | rx0_cal_done_ovr_en_rw  | "Description: Calibration done override enable control <br> Value After Reset: 0x0" |
| 4 | R/W   | rx0_start_calibration_ovr_rw  | "Description: RX start calibration <br> Value After Reset: 0x0" |
| 3 | R/W   | rx0_start_calibration_ovr_en_rw   | "Description: RX start calibration <br> Value After Reset: 0x0" |
| 2:0 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |

<span id = "jump222_dphy2rxtester_DIG_RDWR_RX_LANE0_OFFSET_CAL_1">Name=dphy2rxtester_DIG_RDWR_RX_LANE0_OFFSET_CAL_1,offset=0x57c</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7 | R/W   | "rx0_rxhs_data_offset_cal_ovr_en_rw"  | "Description: Offset calibration setting override <br> Value After Reset: 0x0"  |
| 6:1 | R/W   | "rx0_rxhs_data_offset_cal_ovr_rw[ <br> 5:0]" | "Description: Offset calibration setting override enable <br> Value After Reset: 0x0" |
| 0 | R/W   | "rx0_rxhs_data_offset_cal_en_ovr_rw"  | "Description: Data offset calibration override enable control <br> Value After Reset: 0x0"  |

<span id = "jump223_dphy2rxtester_DIG_RDWR_RX_LANE0_OFFSET_CAL_2">Name=dphy2rxtester_DIG_RDWR_RX_LANE0_OFFSET_CAL_2,offset=0x57d</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:0 | R/W   | rx0_rxhs_data_ovr_rw[7:0]   | "Description: RX HS data override <br> Value After Reset: 0x0"  |

<span id = "jump224_dphy2rxtester_DIG_RDWR_RX_LANE0_OFFSET_CAL_3">Name=dphy2rxtester_DIG_RDWR_RX_LANE0_OFFSET_CAL_3,offset=0x57e</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:2 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 1 | R/W   | rx0_rxhs_repeatcal_rw   | "Description: RX HS repeat calibration <br> Value After Reset: 0x0" |
| 0 | R/W   | rx0_rxhs_data_ovr_en_rw   | "Description: RX HS data override enable <br> Value After Reset: 0x0" |

<span id = "jump225_dphy2rxtester_DIG_RD_RX_LANE0_OFFSET_CAL_0">Name=dphy2rxtester_DIG_RD_RX_LANE0_OFFSET_CAL_0,offset=0x59f</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:3 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 2 | R   | rx0_cal_error   | "Description: Offset calibration algorithm error <br> Value After Reset: 0x0" |
| 1 | R   | rx0_cal_done  | "Description: Offset calibration algorithm done <br> Value After Reset: 0x0"  |
| 0 | R   | rx0_start_calibration   | "Description: Offset calibration algorithm start <br> Value After Reset: 0x0" |

<span id = "jump226_dphy2rxtester_DIG_RD_RX_LANE0_OFFSET_CAL_1">Name=dphy2rxtester_DIG_RD_RX_LANE0_OFFSET_CAL_1,offset=0x5a0</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:0 | R   | rx0_rxhs_data_int[7:0]  | "Description: HS-RX data received (AFE output) <br> Value After Reset: 0x0" |

<span id = "jump227_dphy2rxtester_DIG_RD_RX_LANE0_OFFSET_CAL_2">Name=dphy2rxtester_DIG_RD_RX_LANE0_OFFSET_CAL_2,offset=0x5a1</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 6 | R   | rx0_rxhs_data_offset_cal_en   | "Description: Offset calibration algorithm enable <br> Value After Reset: 0x0"  |
| 5:0 | R   | rx0_rxhs_data_offset_cal[5:0]   | "Description: Offset calibration algorithm setting chosen <br> Value After Reset: 0x0"  |

<span id = "jump228_dphy2rxtester_DIG_RD_RX_LANE0_OFFSET_CAL_3">Name=dphy2rxtester_DIG_RD_RX_LANE0_OFFSET_CAL_3,offset=0x5a2</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:0 | R   | rx0_total_ones[7:0]   | "Description: Offset calibration algorithm counter of 1s <br> Value After Reset: 0x0" |

<span id = "jump229_dphy2rxtester_DIG_RD_RX_LANE0_DDL_0">Name=dphy2rxtester_DIG_RD_RX_LANE0_DDL_0,offset=0x5e0</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:4 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 3 | R   | rx0_ddl_start_calibration_if  | "Description: DDL tune digital algorithm start <br> Value After Reset: 0x0" |
| 2 | R   | rx0_ddl_finished_if   | "Description: DDL tune done indication <br> Value After Reset: 0x0" |
| 1 | R   | rx0_ddl_error_flag_if   | "Description: DDL tune error <br> Value After Reset: 0x0" |
| 0 | R   | ddl_tune_en_lane0_if  | "Description: DDL tune analog circuitry enable indication <br> Value After Reset: 0x0"  |

<span id = "jump230_dphy2rxtester_DIG_RD_RX_LANE0_DDL_1">Name=dphy2rxtester_DIG_RD_RX_LANE0_DDL_1,offset=0x5e1</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:0 | R   | rx0_freq_meas_out_if[7:0]   | "Description: RX DDL tunning oscillation measurement <br> Value After Reset: 0x0" |

<span id = "jump231_dphy2rxtester_DIG_RD_RX_LANE0_DDL_2">Name=dphy2rxtester_DIG_RD_RX_LANE0_DDL_2,offset=0x5e2</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:4 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 3:0 | R   | rx0_freq_meas_out_if[11:8]  | "Description: RX DDL tunning oscillation measurement <br> Value After Reset: 0x0" |

<span id = "jump232_dphy2rxtester_DIG_RD_RX_LANE0_DDL_3">Name=dphy2rxtester_DIG_RD_RX_LANE0_DDL_3,offset=0x5e3</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:0 | R   | rx0_osc_freq_target_if[7:0]   | "Description: RX oscillator frequency target obs <br> Value After Reset: 0x0" |

<span id = "jump233_dphy2rxtester_DIG_RD_RX_LANE0_DDL_4">Name=dphy2rxtester_DIG_RD_RX_LANE0_DDL_4,offset=0x5e4</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:4 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 3:0 | R   | rx0_osc_freq_target_if[11:8]  | "Description: RX oscillator frequency target obs <br> Value After Reset: 0x0" |

<span id = "jump234_dphy2rxtester_DIG_RD_RX_LANE0_DDL_5">Name=dphy2rxtester_DIG_RD_RX_LANE0_DDL_5,offset=0x5e5</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:6 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 5 | R   | rx0_rxhs_ddl_phase_change_p_if  | "Description: RX HS DDL phase change <br> Value After Reset: 0x0" |
| 4:0 | R   | rx0_rxhs_ddl_tune_if[4:0]   | "Description: RX HS DDL tunning setting <br> Value After Reset: 0x0"  |

<span id = "jump235_dphy2rxtester_DIG_RD_RX_LANE0_DDL_6">Name=dphy2rxtester_DIG_RD_RX_LANE0_DDL_6,offset=0x5e6</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:5 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 4:0 | R   | rx0_rxhs_ddl_phase_clk_if[4:0]  | "Description: Clock DDL setting chosen <br> Value After Reset: 0x0" |

<span id = "jump236_dphy2rxtester_DIG_RD_RX_LANE0_DDL_7">Name=dphy2rxtester_DIG_RD_RX_LANE0_DDL_7,offset=0x5e7</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:4 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 3:0 | R   | rx0_rxhs_ddl_phase_data_if[3:0]   | "Description: Data DDL setting chosen <br> Value After Reset: 0x0"  |

<span id = "jump237_dphy2rxtester_DIG_RDWR_RX_LANE0_DDL_0">Name=dphy2rxtester_DIG_RDWR_RX_LANE0_DDL_0,offset=0x606</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:6 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 5 | R/W   | rx0_rxhs_ddl_tune_en_if_rw  | "Description: RX HS DDL tune enable <br> Value After Reset: 0x0"  |
| 4 | R/W   | rx0_rxhs_ddl_tune_en_bypass_rw  | "Description: RX HS DDL tune enable bypass <br> Value After Reset: 0x0" |
| 3 | R/W   | rx0_ddl_start_calibration_ovr_rw  | "Description: RX DDL tunning calibration start override <br> Value After Reset: 0x0"  |
| 2 | R/W   | "rx0_ddl_start_calibration_ovr_en_ <br> rw" | "Description: RX DDL tunning calibration start override <br> enable <br> Value After Reset: 0x0" |
| 1 | R/W   | rx0_ddl_finished_ovr_rw   | "Description: RX DDL tunning done override <br> Value After Reset: 0x0" |
| 0 | R/W   | rx0_ddl_finished_ovr_en_rw  | "Description: RX DDL tunning done override enable <br> Value After Reset: 0x0"  |

<span id = "jump238_dphy2rxtester_DIG_RDWR_RX_LANE0_DDL_1">Name=dphy2rxtester_DIG_RDWR_RX_LANE0_DDL_1,offset=0x607</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7 | R/W   | "rx0_rxhs_ddl_phase_change_p_o <br> vr_rw"  | "Description: RX HS DDL phase changed override control <br> Value After Reset: 0x0" |
| 6 | R/W   | "rx0_rxhs_ddl_phase_change_p_o <br> vr_en_rw" | "Description: RX HS DDL phase changed override control <br> Value After Reset: 0x0" |
| 5 | R/W   | rx0_rxhs_ddl_tune_ovr_en_rw   | "Description: RX HS DDL tune override enable control <br> Value After Reset: 0x0" |
| 4:0 | R/W   | rx0_rxhs_ddl_tune_ovr_rw[4:0]   | "Description: RX HS DDL tune override for lane 0 <br> Value After Reset: 0x0" |

<span id = "jump239_dphy2rxtester_DIG_RDWR_RX_LANE0_DDL_2">Name=dphy2rxtester_DIG_RDWR_RX_LANE0_DDL_2,offset=0x608</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:6 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 5 | R/W   | "rx0_rxhs_ddl_phase_clk_ovr_en_ <br> rw" | "Description: RX HS DDL phase clock override control <br> Value After Reset: 0x0" |
| 4:0 | R/W   | "rx0_rxhs_ddl_phase_clk_ovr_rw[4 <br> :0]"  | "Description: RX HS DDL phase clock override <br> Value After Reset: 0x0" |

<span id = "jump240_dphy2rxtester_DIG_RDWR_RX_LANE0_DDL_3">Name=dphy2rxtester_DIG_RDWR_RX_LANE0_DDL_3,offset=0x609</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:5 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 4 | R/W   | "rx0_rxhs_ddl_phase_data_ovr_en_rw"  | "Description: Override enable for ddl phase data <br> Value After Reset: 0x0" |
| 3:0 | R/W   | "rx0_rxhs_ddl_phase_data_ovr_rw <br> [3:0]"  | "Description: RX HS DDL phase data override <br> Value After Reset: 0x0"  |

<span id = "jump241_dphy2rxtester_DIG_RDWR_RX_LANE0_DDL_4">Name=dphy2rxtester_DIG_RDWR_RX_LANE0_DDL_4,offset=0x60a</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:0 | R/W   | "rx0_osc_freq_target_if_ovr_rw[7:0 <br> ]"  | "Description: Oscillating frequency override Target <br> Value After Reset: 0x77" |

<span id = "jump242_dphy2rxtester_DIG_RDWR_RX_LANE0_DDL_5">Name=dphy2rxtester_DIG_RDWR_RX_LANE0_DDL_5,offset=0x60b</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:4 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 3:0 | R/W   | "rx0_osc_freq_target_if_ovr_rw[11: <br> 8]" | "Description: Oscillating frequency override Target <br> Value After Reset: 0x1"  |

<span id = "jump243_dphy2rxtester_DIG_RDWR_RX_LANE0_DDL_6">Name=dphy2rxtester_DIG_RDWR_RX_LANE0_DDL_6,offset=0x60c</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:1 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 0 | R/W   | rx0_osc_freq_target_if_ovr_en_rw  | "Description: Override for oscillation frequency target <br> Value After Reset: 0x0"  |

<span id = "jump244_dphy2rxtester_DIG_RDWR_RX_LANE1_LANE_0">Name=dphy2rxtester_DIG_RDWR_RX_LANE1_LANE_0,offset=0x701</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7 | R/W   | hsrx_en_bypass_lane1_rw   | "Description: HS RX enable bypass <br> Value After Reset: 0x0"  |
| 6 | R/W   | bintpon_lane1_rw  | "Description: Bias block power-on; can be overridden if <br> bypass signal is 1'b1 <br> Value After Reset: 0x0" |
| 5 | R/W   | bintpon_bypass_lane1_rw   | "Description: Bias block power-on bypass override <br> Value After Reset: 0x0"  |
| 4:1 | R/W   | atb_sel_lane1_rw[3:0]   | "Description: Analog Test Bus signals selection: <br> Value After Reset: 0x0" |
| 0 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |

<span id = "jump245_dphy2rxtester_DIG_RDWR_RX_LANE1_LANE_1">Name=dphy2rxtester_DIG_RDWR_RX_LANE1_LANE_1,offset=0x702</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:5 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 4 | R/W   | hsrxpon_if_lane1_rw   | "Description: Power on of the RX HS <br> Value After Reset: 0x0"  |
| 3 | R/W   | hsrxpon_bypass_lane1_rw   | "Description: Power on of the RX HS bypass control <br> Value After Reset: 0x0" |
| 2 | R/W   | hsrxenterm_if_lane1_rw  | "Description: RX HS enable term <br> Value After Reset: 0x0"  |
| 1 | R/W   | hsrxenterm_bypass_lane1_rw  | "Description: Bypass control of RX high speed enable term <br> Value After Reset: 0x0"  |
| 0 | R/W   | hsrx_en_if_lane1_tester_rw  | "Description: HS RX enable for tester <br> Value After Reset: 0x0"  |

<span id = "jump246_dphy2rxtester_DIG_RDWR_RX_LANE1_LANE_3">Name=dphy2rxtester_DIG_RDWR_RX_LANE1_LANE_3,offset=0x704</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7 | R/W   | lprxponcd_bypass_lane1_rw   | "Description: LP RX Contention Detector power-on bypass <br> override <br> Value After Reset: 0x0" |
| 6:0 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |

<span id = "jump247_dphy2rxtester_DIG_RDWR_RX_LANE1_LANE_4">Name=dphy2rxtester_DIG_RDWR_RX_LANE1_LANE_4,offset=0x705</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:5 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 4 | R/W   | lprxponulp_lane1_rw   | "Description: LP RX ULP power-on; can be overridden if <br> bypass signal is 1'b1 <br> Value After Reset: 0x0" |
| 3 | R/W   | lprxponulp_bypass_lane1_rw  | "Description: LP RX ULP power-on bypass override <br> Value After Reset: 0x0" |
| 2 | R/W   | lprxponlp_lane1_rw  | "Description: LP RX LP power-on; can be overridden if <br> bypass signal is 1'b1 <br> Value After Reset: 0x0" |
| 1 | R/W   | lprxponlp_bypass_lane1_rw   | "Description: LP RX LP power-on bypass override <br> Value After Reset: 0x0"  |
| 0 | R/W   | lprxponcd_lane1_rw  | "Description: LP RX Contention Detector power-on; can be <br> overridden if bypass signal is 1'b1 <br> Value After Reset: 0x0" |

<span id = "jump248_dphy2rxtester_DIG_RDWR_RX_LANE1_LANE_6">Name=dphy2rxtester_DIG_RDWR_RX_LANE1_LANE_6,offset=0x707</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:6 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 5 | R/W   | rx1_rxhs_feed_int_clk_ovr_en_rw   | "Description: HS-RX source clock override enable control for <br> lane 1. Selects between internal clock source or external(receiver) <br> Value After Reset: 0x0" |
| 4 | R/W   | rx1_rxhs_feed_int_clk_ovr_rw  | "Description: HS-RX source clock override control for lane 1. <br> Selects between internal clock source or external (receiver) <br> Value After Reset: 0x0" |
| 3:1 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 0 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |

<span id = "jump249_dphy2rxtester_DIG_RDWR_RX_LANE1_LANE_7">Name=dphy2rxtester_DIG_RDWR_RX_LANE1_LANE_7,offset=0x708</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:6 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 5 | R/W   | "rx1_rxhs_clk_from_long_channel_ <br> if_rw"  | "Description: RX HS clock from long channel <br> Value After Reset: 0x0"  |
| 4 | R/W   | recal_lane1_ovr_rw  | "Description: Override Enable voltage control for recal <br> Value After Reset: 0x0"  |
| 3 | R/W   | recal_lane1_ovr_en_rw   | "Description: Override Enable voltage control for recal <br> Value After Reset: 0x0"  |
| 2:0 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |

<span id = "jump250_dphy2rxtester_DIG_RDWR_RX_LANE1_LANE_8">Name=dphy2rxtester_DIG_RDWR_RX_LANE1_LANE_8,offset=0x709</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7 | R/W   | rx_des_en_lane1_rw  | "Description: RX deserializer enable <br> Value After Reset: 0x0" |
| 6 | R/W   | rx_des_en_bypass_lane1_rw   | "Description: RX deserializer enable bypass control <br> Value After Reset: 0x0"  |
| 5:3 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 2:0 | R/W   | rx1_rxhs_data_eq_if_rw[2:0]   | "Description: RX HS data equalizer <br> Value After Reset: 0x0" |

<span id = "jump251_dphy2rxtester_DIG_RDWR_RX_LANE1_LANE_9">Name=dphy2rxtester_DIG_RDWR_RX_LANE1_LANE_9,offset=0x70a</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7 | R/W   | "rx1_pm_sample_error_counter_r <br> w"  | "Description: strobe to read the error counter <br> Value After Reset: 0x0" |
| 6 | R/W   | rx1_pm_start_control_ovr_en_rw  | "Description: Pattern matcher start override enable. <br> Value After Reset: 0x0" |
| 5 | R/W   | rx1_pm_start_control_ovr_rw   | "Description: Pattern matcher start override. <br> Value After Reset: 0x0"  |
| 4:1 | R/W   | rx1_pm_mode_r_rw[3:0]   | "Description: Configuration mode for the pattern matcher <br> Value After Reset: 0x7" |
| 0 | R/W   | "rx1_data_retiming_out_swap_sel_ <br> rw" | "Description: retiming mux control <br> Value After Reset: 0x0" |

<span id = "jump252_dphy2rxtester_DIG_RDWR_RX_LANE1_LANE_10">Name=dphy2rxtester_DIG_RDWR_RX_LANE1_LANE_10,offset=0x70b</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7 | R/W   | "rx1_rxhs_ddl_phase_clk_ovr_en_ <br> rw" | "Description: RX HS DDL phase data override control <br> Value After Reset: 0x0"  |
| 6:2 | R/W   | "rx1_rxhs_ddl_phase_clk_ovr_rw[4 <br> :0]"  | "Description: RX HS DDL phase clock override <br> Value After Reset: 0x0" |
| 1 | R/W   | "rx1_rxhs_ddl_phase_change_p_o <br> vr_en_rw" | "Description: RX HS DDL phase changed override control <br> Value After Reset: 0x0" |
| 0 | R/W   | "rx1_rxhs_ddl_phase_change_p_o <br> vr_rw"  | "Description: RX HS DDL phase changed override control <br> Value After Reset: 0x0" |

<span id = "jump253_dphy2rxtester_DIG_RDWR_RX_LANE1_LANE_11">Name=dphy2rxtester_DIG_RDWR_RX_LANE1_LANE_11,offset=0x70c</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:5 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 4 | R/W   | "rx1_rxhs_ddl_phase_data_ovr_en_rw"  | "Description: Override enable for ddl phase data <br> Value After Reset: 0x0" |
| 3:0 | R/W   | "rx1_rxhs_ddl_phase_data_ovr_rw <br> [3:0]"  | "Description: RX HS DDL phase clock override <br> Value After Reset: 0x0" |

<span id = "jump254_dphy2rxtester_DIG_RDWR_RX_LANE1_LANE_12">Name=dphy2rxtester_DIG_RDWR_RX_LANE1_LANE_12,offset=0x70d</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7 | R/W   | rx1_pm_man_error_latch_rw   | "Description: Allows manual pattern matcher error counter <br> latch. Latching is controlled by <br> rx1_pm_sample_error_counter <br> Value After Reset: 0x0" |
| 6:3 | R/W   | rx1_lb_prog_if_rw[3:0]  | "Description: lane 1 receiver biasing currents <br> Value After Reset: 0xf" |
| 2 | R/W   | rx1_lb_res_cm_en_if_rw  | "Description: lane 1 static termination driver middle point pull <br> down enable <br> Value After Reset: 0x0" |
| 1 | R/W   | rx1_lb_res_dn_en_if_rw  | "Description: lane 1 static termination driver test dn line <br> enable <br> Value After Reset: 0x0" |
| 0 | R/W   | rx1_lb_res_dp_en_if_rw  | "Description: lane 1 static termination driver test dp line <br> enable <br> Value After Reset: 0x0" |

<span id = "jump255_dphy2rxtester_DIG_RD_RX_LANE1_LANE_0">Name=dphy2rxtester_DIG_RD_RX_LANE1_LANE_0,offset=0x72b</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:4 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 3 | R   | rx1_rxhs_deserial_data_en_if  | "Description: HS-RX deserializer reset observation for lane 1 <br> Value After Reset: 0x0"  |
| 2 | R   | hsrx_en_if_lane1  | "Description: HS-RX enable of lane 1 <br> Value After Reset: 0x0" |
| 1 | R   | enable_lane1  | "Description: Signal that passes AFE control from soft macro <br> to lane 1 <br> Value After Reset: 0x0" |
| 0 | R   | bintpon_if_lane1  | "Description: Level shifter enable of lane 1 <br> Value After Reset: 0x0" |

<span id = "jump256_dphy2rxtester_DIG_RD_RX_LANE1_LANE_2">Name=dphy2rxtester_DIG_RD_RX_LANE1_LANE_2,offset=0x72d</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7 | R   | rx1_rxhs_rx_enterm_if   | "Description: RX HS enable term <br> Value After Reset: 0x0"  |
| 6 | R   | rx1_rxhs_rx_enlogic_if  | "Description: RX HS enlogic <br> Value After Reset: 0x0"  |
| 5 | R   | rx1_rxhs_rx_en_if   | "Description: RX HS enable <br> Value After Reset: 0x0" |
| 4:0 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |

<span id = "jump257_dphy2rxtester_DIG_RD_RX_LANE1_LANE_3">Name=dphy2rxtester_DIG_RD_RX_LANE1_LANE_3,offset=0x72e</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:6 | R   | lprxdoutlp_lane1[1:0]   | "Description: LP-RX receiver outputs <br> Value After Reset: 0x0" |
| 5:4 | R   | lprxdoutcd_lane1[1:0]   | "Description: LP-CD receiver outputs <br> Value After Reset: 0x0" |
| 3 | R   | rx1_rxlp_ponulp_if  | "Description: LP-RX ULP receiver power on <br> Value After Reset: 0x0"  |
| 2 | R   | rx1_rxlp_ponlp_if   | "Description: LP-RX LP receiver power on <br> Value After Reset: 0x0" |
| 1 | R   | rx1_rxlp_poncd_if   | "Description: LP-RX contention detector power on <br> Value After Reset: 0x0" |
| 0 | R   | rx1_rxhs_rx_pon_if  | "Description: RX HS power on <br> Value After Reset: 0x0" |

<span id = "jump258_dphy2rxtester_DIG_RD_RX_LANE1_LANE_4">Name=dphy2rxtester_DIG_RD_RX_LANE1_LANE_4,offset=0x72f</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:5 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 4 | R   | rx1_deskewcalfailed_if  | "Description: Deskew calibration failed signal <br> Value After Reset: 0x0" |
| 3 | R   | rx1_deskewcaldone_if  | "Description: Deskew calibration don <br> Value After Reset: 0x0" |
| 2 | R   | lsrxclk_lane1   | "Description: Low speed clock (XOR'ed from data lines) <br> Value After Reset: 0x0" |
| 1:00  | R   | lprxdoutulp_lane1[1:0]  | "Description: LP-RX ULP receiver outputs <br> Value After Reset: 0x0" |

<span id = "jump259_dphy2rxtester_DIG_RD_RX_LANE1_LANE_5">Name=dphy2rxtester_DIG_RD_RX_LANE1_LANE_5,offset=0x730</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:0 | R   | rx1_rxhs_data_if[7:0]   | "Description: RX HS data <br> Value After Reset: 0x0" |

<span id = "jump260_dphy2rxtester_DIG_RD_RX_LANE1_LANE_6">Name=dphy2rxtester_DIG_RD_RX_LANE1_LANE_6,offset=0x731</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:6 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 5 | R   | rx1_pm_error_pm   | "Description: Observation of the error flag generated by the <br> master <br> Value After Reset: 0x0" |
| 4:3 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 2 | R   | rx1_rxhs_word_clk_if  | "Description: RX HS word clock <br> Value After Reset: 0x0" |
| 1 | R   | rx1_rxhs_feed_int_clk_if  | "Description: RX HS internal clock feedback <br> Value After Reset: 0x0"  |
| 0 | R   | rx1_rxhs_des_en_if  | "Description: RX HS deserializer enable <br> Value After Reset: 0x0"  |

<span id = "jump261_dphy2rxtester_DIG_RD_RX_LANE1_LANE_7">Name=dphy2rxtester_DIG_RD_RX_LANE1_LANE_7,offset=0x732</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:0 | R   | rx1_pm_error_counter[7:0]   | "Description: Error counter value <br> Value After Reset: 0x0"  |

<span id = "jump262_dphy2rxtester_DIG_RD_RX_LANE1_LANE_8">Name=dphy2rxtester_DIG_RD_RX_LANE1_LANE_8,offset=0x733</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:0 | R   | rx1_pm_error_counter[15:8]  | "Description: Error counter value <br> Value After Reset: 0x0"  |

<span id = "jump263_dphy2rxtester_DIG_RD_RX_LANE1_LANE_9">Name=dphy2rxtester_DIG_RD_RX_LANE1_LANE_9,offset=0x734</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 6:2 | R   | rx1_rxhs_ddl_phase_clk_if[4:0]  | "Description: Clock DDL setting chosen <br> Value After Reset: 0x0" |
| 1 | R   | rx1_rxhs_ddl_phase_change_p_if  | "Description: DDL setting change latch pulse <br> Value After Reset: 0x0" |
| 0 | R   | rx1_pm_start  | "Description: Pattern matcher start flag observation <br> Value After Reset: 0x1" |

<span id = "jump264_dphy2rxtester_DIG_RD_RX_LANE1_LANE_10">Name=dphy2rxtester_DIG_RD_RX_LANE1_LANE_10,offset=0x735</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:4 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 3:0 | R   | rx1_rxhs_ddl_phase_data_if[3:0]   | "Description: Data DDl setting chosen <br> Value After Reset: 0x0"  |

<span id = "jump265_dphy2rxtester_DIG_RDWR_RX_LANE1_OFFSET_CAL_0">Name=dphy2rxtester_DIG_RDWR_RX_LANE1_OFFSET_CAL_0,offset=0x77b</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7 | R/W   | "rx1_rxhs_data_offset_cal_en_ovr_en_rw" | "Description: Data offset calibration override enable control <br> Value After Reset: 0x0"  |
| 6 | R/W   | rx1_cal_done_ovr_rw   | "Description: Calibration done override enable control <br> Value After Reset: 0x0" |
| 5 | R/W   | rx1_cal_done_ovr_en_rw  | "Description: Calibration done override enable control <br> Value After Reset: 0x0" |
| 4 | R/W   | rx1_start_calibration_ovr_rw  | "Description: RX start calibration <br> Value After Reset: 0x0" |
| 3 | R/W   | rx1_start_calibration_ovr_en_rw   | "Description: RX start calibration <br> Value After Reset: 0x0" |
| 2:0 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |

<span id = "jump266_dphy2rxtester_DIG_RDWR_RX_LANE1_OFFSET_CAL_1">Name=dphy2rxtester_DIG_RDWR_RX_LANE1_OFFSET_CAL_1,offset=0x77c</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7 | R/W   | "rx1_rxhs_data_offset_cal_ovr_en_rw"  | "Description: Offset calibration setting override <br> Value After Reset: 0x0"  |
| 6:1 | R/W   | "rx1_rxhs_data_offset_cal_ovr_rw[ <br> 5:0]" | "Description: Offset calibration setting override enable <br> Value After Reset: 0x0" |
| 0 | R/W   | "rx1_rxhs_data_offset_cal_en_ovr_rw"  | "Description: Data offset calibration override enable control <br> Value After Reset: 0x0"  |

<span id = "jump267_dphy2rxtester_DIG_RDWR_RX_LANE1_OFFSET_CAL_2">Name=dphy2rxtester_DIG_RDWR_RX_LANE1_OFFSET_CAL_2,offset=0x77d</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:0 | R/W   | rx1_rxhs_data_ovr_rw[7:0]   | "Description: RX HS data override <br> Value After Reset: 0x0"  |

<span id = "jump268_dphy2rxtester_DIG_RDWR_RX_LANE1_OFFSET_CAL_3">Name=dphy2rxtester_DIG_RDWR_RX_LANE1_OFFSET_CAL_3,offset=0x77e</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:2 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 1 | R/W   | rx1_rxhs_repeatcal_rw   | "Description: RX HS repeat calibration <br> Value After Reset: 0x0" |
| 0 | R/W   | rx1_rxhs_data_ovr_en_rw   | "Description: RX HS data override enable <br> Value After Reset: 0x0" |

<span id = "jump269_dphy2rxtester_DIG_RD_RX_LANE1_OFFSET_CAL_0">Name=dphy2rxtester_DIG_RD_RX_LANE1_OFFSET_CAL_0,offset=0x79f</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:3 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 2 | R   | rx1_cal_error   | "Description: Offset calibration algorithm error <br> Value After Reset: 0x0" |
| 1 | R   | rx1_cal_done  | "Description: Offset calibration algorithm done <br> Value After Reset: 0x0"  |
| 0 | R   | rx1_start_calibration   | "Description: Offset calibration algorithm start <br> Value After Reset: 0x0" |

<span id = "jump270_dphy2rxtester_DIG_RD_RX_LANE1_OFFSET_CAL_1">Name=dphy2rxtester_DIG_RD_RX_LANE1_OFFSET_CAL_1,offset=0x7a0</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:0 | R   | rx1_rxhs_data_int[7:0]  | "Description: HS-RX data received (AFE output) <br> Value After Reset: 0x0" |

<span id = "jump271_dphy2rxtester_DIG_RD_RX_LANE1_OFFSET_CAL_2">Name=dphy2rxtester_DIG_RD_RX_LANE1_OFFSET_CAL_2,offset=0x7a1</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 6 | R   | rx1_rxhs_data_offset_cal_en   | "Description: Offset calibration algorithm enable <br> Value After Reset: 0x0"  |
| 5:0 | R   | rx1_rxhs_data_offset_cal[5:0]   | "Description: Offset calibration algorithm setting chosen <br> Value After Reset: 0x0"  |

<span id = "jump272_dphy2rxtester_DIG_RD_RX_LANE1_OFFSET_CAL_3">Name=dphy2rxtester_DIG_RD_RX_LANE1_OFFSET_CAL_3,offset=0x7a2</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:0 | R   | rx1_total_ones[7:0]   | "Description: Offset calibration algorithm counter of 1s <br> Value After Reset: 0x0" |

<span id = "jump273_dphy2rxtester_DIG_RD_RX_LANE1_DDL_0">Name=dphy2rxtester_DIG_RD_RX_LANE1_DDL_0,offset=0x7e0</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:4 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 3 | R   | rx1_ddl_start_calibration_if  | "Description: DDL tune digital algorithm start <br> Value After Reset: 0x0" |
| 2 | R   | rx1_ddl_finished_if   | "Description: DDL tune done indication <br> Value After Reset: 0x0" |
| 1 | R   | rx1_ddl_error_flag_if   | "Description: DDL tune error <br> Value After Reset: 0x0" |
| 0 | R   | ddl_tune_en_lane1_if  | "Description: DDL tune analog circuitry enable indication <br> Value After Reset: 0x0"  |

<span id = "jump274_dphy2rxtester_DIG_RD_RX_LANE1_DDL_1">Name=dphy2rxtester_DIG_RD_RX_LANE1_DDL_1,offset=0x7e1</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:0 | R   | rx1_freq_meas_out_if[7:0]   | "Description: RX DDL tunning oscillation measurement <br> Value After Reset: 0x0" |

<span id = "jump275_dphy2rxtester_DIG_RD_RX_LANE1_DDL_2">Name=dphy2rxtester_DIG_RD_RX_LANE1_DDL_2,offset=0x7e2</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:4 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 3:0 | R   | rx1_freq_meas_out_if[11:8]  | "Description: RX DDL tunning oscillation measurement <br> Value After Reset: 0x0" |

<span id = "jump276_dphy2rxtester_DIG_RD_RX_LANE1_DDL_3">Name=dphy2rxtester_DIG_RD_RX_LANE1_DDL_3,offset=0x7e3</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:0 | R   | rx1_osc_freq_target_if[7:0]   | "Description: RX oscillator frequency target obs <br> Value After Reset: 0x0" |

<span id = "jump277_dphy2rxtester_DIG_RD_RX_LANE1_DDL_4">Name=dphy2rxtester_DIG_RD_RX_LANE1_DDL_4,offset=0x7e4</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:4 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 3:0 | R   | rx1_osc_freq_target_if[11:8]  | "Description: RX oscillator frequency target obs <br> Value After Reset: 0x0" |

<span id = "jump278_dphy2rxtester_DIG_RD_RX_LANE1_DDL_5">Name=dphy2rxtester_DIG_RD_RX_LANE1_DDL_5,offset=0x7e5</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:5 | R   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 4:0 | R   | rx1_rxhs_ddl_tune_if[4:0]   | "Description: RX HS DDL tunning setting <br> Value After Reset: 0x0"  |

<span id = "jump279_dphy2rxtester_DIG_RDWR_RX_LANE1_DDL_0">Name=dphy2rxtester_DIG_RDWR_RX_LANE1_DDL_0,offset=0x806</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:6 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 5 | R/W   | rx1_rxhs_ddl_tune_en_if_rw  | "Description: RX HS DDL tune enable <br> Value After Reset: 0x0"  |
| 4 | R/W   | rx1_rxhs_ddl_tune_en_bypass_rw  | "Description: RX HS DDL tune enable bypass <br> Value After Reset: 0x0" |
| 3 | R/W   | rx1_ddl_start_calibration_ovr_rw  | "Description: RX DDL tunning calibration start override <br> Value After Reset: 0x0"  |
| 2 | R/W   | "rx1_ddl_start_calibration_ovr_en_ <br> rw" | "Description: RX DDL tunning calibration start override <br> enable <br> Value After Reset: 0x0" |
| 1 | R/W   | rx1_ddl_finished_ovr_rw   | "Description: RX DDL tunning done override <br> Value After Reset: 0x0" |
| 0 | R/W   | rx1_ddl_finished_ovr_en_rw  | "Description: RX DDL tunning done override enable <br> Value After Reset: 0x0"  |

<span id = "jump280_dphy2rxtester_DIG_RDWR_RX_LANE1_DDL_1">Name=dphy2rxtester_DIG_RDWR_RX_LANE1_DDL_1,offset=0x807</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:6 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 5 | R/W   | rx1_rxhs_ddl_tune_ovr_en_rw   | "Description: RX HS DDL tune override enable control <br> Value After Reset: 0x0" |
| 4:0 | R/W   | rx1_rxhs_ddl_tune_ovr_rw[4:0]   | "Description: RX HS DDL tune override for lane 1 <br> Value After Reset: 0x0" |

<span id = "jump281_dphy2rxtester_DIG_RDWR_RX_LANE1_DDL_4">Name=dphy2rxtester_DIG_RDWR_RX_LANE1_DDL_4,offset=0x80a</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:0 | R/W   | "rx1_osc_freq_target_if_ovr_rw[7:0 <br> ]"  | "Description: Oscillating frequency override Target <br> Value After Reset: 0x77" |

<span id = "jump282_dphy2rxtester_DIG_RDWR_RX_LANE1_DDL_5">Name=dphy2rxtester_DIG_RDWR_RX_LANE1_DDL_5,offset=0x80b</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:4 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 3:0 | R/W   | "rx1_osc_freq_target_if_ovr_rw[11: <br> 8]" | "Description: Oscillating frequency override Target <br> Value After Reset: 0x1"  |

<span id = "jump283_dphy2rxtester_DIG_RDWR_RX_LANE1_DDL_6">Name=dphy2rxtester_DIG_RDWR_RX_LANE1_DDL_6,offset=0x80c</span>

| Bits  | Access Mode   | Name  | Description |
| ----- | ------------- | ----- | ----------- |
| 7:1 | R/W   | reserved  | "Description: Reserved field <br> Value After Reset: 0x0" |
| 0 | R/W   | rx1_osc_freq_target_if_ovr_en_rw  | "Description: Override for oscillation frequency target <br> Value After Reset: 0x0"  |

### 8.3.5 Application description

#### 8.3.5.1 Start-Up sequence for 2lane

&#8195; &#8195; Before D-PHY power-up, the D-PHY needs to be properly configured for the desired operation. This needs to be done with the PHY in shutdown mode and it is assumed that such configurations are static or at least are stable prior to leaving the Shutdown mode.

The following configurations need to be applied for the desired operation.

The D-PHY operating frequency, input reference clock frequency and DDL target oscillation frequency need to be configured through hsfreqrange[6:0], cfgclkfreqrange[5:0] and osc_freq_target[11:0].

- IP operating frequency: hsfreqrange[6:0]
- Input reference clock frequency: cfgclkfreqrange[5:0]
- DDL target oscillation frequency: osc_freq_target[11:0]

Regarding input system clock cfg_clk frequency, cfgclkfreqrange[5:0] needs to be configured according to the following formula: cfgclkfreqrange[5:0] = round[(Fcfg_clk(MHz)-17)*4]

Depending on the obtained cfgclkfreqrange the register counter_for_des_en_config_if_rw need also to configured according to Table 8-1.<br>
Table 8-1 counter_for_des_en configuration

|cfgclkfreqrange[5:0] (decimal) | counter_for_des_en_config_if[3:0] (decimal)|
| -- | --|
|0<= cfgclkfreqrange[5:0]<=12 |0|
|13<= cfgclkfreqrange[5:0]<=38 |1|
|39<= cfgclkfreqrange[5:0]<=40 |2|

To configure the bit rate operation you should directly configure hsfreqrange for the desired frequency range or set the register hsfreqrange, “Test Codes: 0x1 and 0x2”, with the proper code. You can only configure hsfreqrange before the D-PHY power-up. You can not change hsfreqrange setting during active operation.

The desired operating frequency configuration is required to meet the D-PHY specification global timing parameters and intervals. The D-PHY specification has several global timing parameters and intervals which have to be followed to ensure proper operation.

The DDL target oscillation frequency needs to be configured for the desired operating frequency according to “Frequency Ranges and Defaults”. It can be configured through the following test codes:

■ global control over all lanes through 0xe2, 0xe3, 0xe4<br>
■ independent lane 0 control through 0x60a, 0x60b, 0x60c<br>
■ independent lane 1 control through 0x80a, 0x80b, 0x80c<br>
Table 8-2 Frequency Ranges and Defaults

| Range (Mbps)  | Default Bit Rate (Mbps)  | hsfreqrange[6:0] | osc_freq_target[11:0] (decimal)|
|  -- |  -- |  -- |  --|
| 80 - 97.125  | 80 | 0000000 | 460|
| 80 - 107.625  | 90 | 0010000 | 460|
| 83.125 - 118.125  | 100 | 0100000 | 460|
| 92.625 - 128.625  | 110 | 0110000 | 460|
| 102.125 - 139.125  | 120 | 0000001 | 460|
| 111.625 - 149.625  | 130 | 0010001 | 460|
| 121.125 - 160.125  | 140 | 0100001 | 460|
| 130.625 - 170.625  | 150 | 0110001 | 460|
| 140.125 - 181.125  | 160 | 0000010 | 460|
| 149.625 - 191.625  | 170 | 0010010 | 460|
| 159.125 - 202.125  | 180 | 0100010 | 460|
| 168.625 - 212.625  | 190 | 0110010 | 460|
| 182.875 - 228.375  | 205 | 0000011 | 460|
| 197.125 - 244.125  | 220 | 0010011 | 460|
| 211.375 - 259.875  | 235 | 0100011 | 460|
| 225.625 - 275.625  | 250 | 0110011 | 460|
| 249.375 - 301.875  | 275 | 0000100 | 460|
| 273.125 - 328.125  | 300 | 0010100 | 460|
| 296.875 - 354.375  | 325 | 0100101 | 460|
| 320.625 - 380.625  | 350 | 0110101 | 460|
| 368.125 - 433.125  | 400 | 0000101 | 460|
| 415.625 - 485.625  | 450 | 0010110 | 460|
| 463.125 - 538.125  | 500 | 0100110 | 460|
| 510.625 - 590.625  | 550 | 0110111 | 460|
| 558.125 - 643.125  | 600 | 0000111 | 460|
| 605.625 - 695.625  | 650 | 0011000 | 460|
| 653.125 - 748.125  | 700 | 0101000 | 460|
| 700.625 - 800.625  | 750 | 0111001 | 460|
| 748.125 - 853.125  | 800 | 0001001 | 460|
| 795.625 - 905.625  | 850 | 0011001 | 460|
| 843.125 - 958.125  | 900 | 0101001 | 460|
| 890.625 - 1010.625  | 950 | 0111010 | 460|
| 938.125 - 1063.125  | 1000 | 0001010 | 460|
| 985.625 - 1115.625  | 1050 | 0011010 | 460|
| 1033.125 - 1168.125  | 1100 | 0101010 | 460|
| 1080.625 - 1220.625  | 1150 | 0111011 | 460|
| 1128.125 - 1273.125  | 1200 | 0001011 | 460|
| 1175.625 - 1325.625  | 1250 | 0011011 | 460|
| 1223.125 - 1378.125  | 1300 | 0101011 | 460|
| 1270.625 - 1430.625  | 1350 | 0111100 | 460|
| 1318.125 - 1483.125  | 1400 | 0001100 | 460|
| 1365.625 - 1535.625  | 1450 | 0011100 | 460|
| 1413.125 - 1588.125  | 1500 | 0101100 | 460|
| 1460.625 - 1640.625  | 1550 | 0111101 | 285|
| 1508.125 - 1693.125  | 1600 | 0001101 | 295|
| 1555.625 - 1745.625  | 1650 | 0011101 | 304|
| 1603.125 - 1798.125  | 1700 | 0101110 | 313|
| 1650.625 - 1850.625  | 1750 | 0111110 | 322|
| 1698.125 - 1903.125  | 1800 | 0001110 | 331|
| 1745.625 - 1955.625  | 1850 | 0011110 | 341|
| 1793.125 - 2008.125  | 1900 | 0101111 | 350|
| 1840.625 - 2060.625  | 1950 | 0111111 | 359|
| 1888.125 - 2113.125  | 2000 | 0001111 | 368|
| 1935.625 - 2165.625  | 2050 | 1000000 | 377|
| 1983.125 - 2218.125  | 2100 | 1000001 | 387|
| 2030.625 - 2270.625  | 2150 | 1000010 | 396|
| 2078.125 - 2323.125  | 2200 | 1000011 | 405|
| 2125.625 - 2375.625  | 2250 | 1000100 | 414|
| 2173.125 - 2428.125  | 2300 | 1000101 | 423|
| 2220.625 - 2480.625  | 2350 | 1000110 | 432|
| 2268.125 - 2500  | 2400 | 1000111 | 442|
| 2315.625 - 2500  | 2450 | 1001000 | 451|
| 2363.125 - 2500  | 2500 | 1001001 | 460|

The PHY consists of two data lanes, but applications can use two or lesser number data lanes. In such cases, you are granted access to individual enabling signals, enable_n, that control which lanes should be used and evolve through all the necessary initialization steps. The enable signals must not be changed during operation. They should be set in power-down.<br>
If only a single data lane is to be enabled, it must be data lane 0<br>
After the reset signals—rstz and shutdownz—are released, the PHY begins an initialization sequence that allows its correct operation. shutdownz should precede rstz; it is also assumed that the cfg_clk signal is available and stable by that time. The initialization sequence determines that the bandgap and biasing blocks are enabled first. After the current references get settled, a second step is triggered where the internal calibrations are performed<br>
This includes:<br>

1. Termination resistors calibration
2. Data and clock lane offset compensation
3. Digital Delay Line (DDL) tunning calibration
4. For operating frequencies < 1.5Gbps (DPHY1.1 backwards compatibility mode), an internal deskew compensation algorithm is executed with internal stimuli provided to data and clock lanes.<br>

The deskew algorithm selection is done automatically based on hsfreqrange[6:0] configuration but can be overridden through test control registers, as well as all other power-up calibration algorithms. When this second step is complete, the control is passed to the lanes, which handle the power management for LP/HS requests, enabling or disabling the corresponding receivers. All initialization steps are complete once the stopstatedata_n and stopstatclk outputs get asserted (if D-PHY Transmitter is driving LP11). For operating frequencies > 1.5Gbps, a deskew compensation calibration algorithm can be executed (enabled by default for operating frequencies > 1.5Gbps), if the RX D-PHY is triggered through a defined pattern sent by the TX after the D-PHY RX macro is already powered-up and in STOPSTATE.<br>
Initialization period (TINIT) is a protocol dependent parameter with a minimum 100 μs defined by the specification. The PHY does not set any limit to the initialization period, meaning it starts decoding the LP commands after the AFE initialization in RX mode. It is up to the controller or the upper layers to ensure the proper initialization times through the correct handling of the PHY control signals. This time must conform to D-PHY specification and obey the minimum specified 100 μs value<br>
Power-up configuration examples are provided as below.<br>
By default, the D-PHY power-up sequence performs termination calibration considering the presence of an external termination resistor. For this algorithm to run without external termination resistor, signal noext_burnin_res_cal needs to be configured to enable it.<br>
For D-PHY configuration or debug purposes test and control interface must be exercised after testclr pulse and before IP leaves shutdown mode (shutdownz and rstz de-assertion) and start D-PHY power-up sequence.<br>
While shutdownz and rstz are de-asserted, the DPHY remains in POWERDWN state. If the PHY properly reached the end of its startup sequence, it will be in IDLE state. <br>
Case 1 (operating rate 1 Gbps; external rext; cfg_clk=27 Mhz; D-PHY 1.1 backwards compatibility mode):

1. Set rstz = 1'b0;
2. Set shutdownz= 1'b0;
3. Set testclr = 1'b1;
4. Wait for 15 ns;
5. Set testclr = 1’b0;
6. Set hsfreqrange[6:0] = 7'b0001010;
7. Configure register 0xe5 to set counter_for_des_en_bypass (bit 0) to 1'b1;
8. Refer to Table 5-7 on page 79 and configure register 0xe4 (bits 7:4) with the appropriate value for counter_for_des_en_config_if_rw;
9. Configure register 0x1ab to set cb_sel_vref_lprx_rw (bits 1:0) to 2'b10;
10. Configure register 0x1ac to set rx_rxlp_bias_prog_rw (bit 6) to 1'b1;
11. Configure register 0x8 to set deskew_polarity_rw signal (bit 5) to 1'b1;
12. Configure register 0x307 to set rxclk_rxhs_pull_long_channel_if_rw signal (bit 7) to 1'b1;
13. Configure register 0x607 to set rx0_rxhs_ddl_tune_ovr_en_rw (bit 5) to 1'b1 and set rx0_rxhs_ddl_tune_ovr_rw[4:0] (bits 4:0) to 5'b11111;
14. Configure register 0x807 to set rx1_rxhs_ddl_tune_ovr_en_rw (bit 5) to 1'b1 and set rx1_rxhs_ddl_tune_ovr_rw[4:0] (bits 4:0) to 5'b11111;
15. Set cfgclkfreqrange[5:0] = round[(Fcfg_clk(MHz)-17)*4] = 6'b011100;
16. Apply cfg_clk signal with the appropriate frequency with 27Mhz frequency;
17. Set basedir_0 = 1'b1;
18. Set forcerxmode_n = 1'b1;
19. Set all requests inputs to zero;
20. Wait for 15 ns;
21. Set enable_n and enableclk=1'b1;
22. Wait 5ns;
23. Set shutdownz=1'b1;
24. Wait 5ns;
25. Set rstz=1'b1;
26. Wait until stopstatedata_n and stopstateclk outputs are asserted indicating PHY is receiving LP11 in enabled datalanes and clocklanes;
27. Set forcerxmode_n = 1'b0

#### 8.3.5.2 Start-Up sequence for 4lane

&#8195; &#8195; The procedure to setup and operate both PHYs as a single entity is the following:

- Turn on reset for both macros (shutdownz=rstz=1’b0)
- Define master PHY and slave PHY and configure each accordingly (this choice needs to be coherent with wiring connections mentioned above):
  - Set bit [0] (mastermacro -> set as master PHY) of register 0x133 of the master PHY to 1’b1
  - Set bit [0] (mastermacro -> set as slave PHY) of register 0x133 of the slave PHY to 1’b0
- Configure master PHY clock lane to drive long channel clock:
  - Set bit [2](rxclk_rxhs_clk_to_long_channel_if -> enable the hs clock to long channel) of register 0x307 of the master PHY to 1’b1
  - Set bit [2] (rxclk_rxhs_clk_to_long_channel_if -> disable the hs clock to long channel) of register 0x307 of the slave PHY to 1’b0
  - Set bit [7]( rxclk_rxhs_pull_long_channel) of register 0x307 of the master PHY and slave PHY to 1’b0
- Configure both master and slave PHY data lanes to get clock from long channel:
  - Set bit [5](rxhs_clk_from_long_channel_if_rw -> enable the hs clock to long channel of lane0) of register 0x508 of the master/slave PHYs to 1’b1
  - Set bit [5] (rxhs_clk_from_long_channel_if_rw of lane1 -> enable the hs clock to long channel of lane0) of register 0x708 of the master/slave PHYs to 1’b1
  - Set bit [5] (rxhs_clk_from_long_channel_if_rw of lane2 -> enable the hs clock to long channel of lane0) of register 0x908 of the master/slave PHYs to 1’b1 (lane 2 if used)
  - Set bit [5] (rxhs_clk_from_long_channel_if_rw of lane3 -> enable the hs clock to long channel of lane0) of register 0xB08 of the master/slave PHYs to 1’b1 (lane 3 if used)
- Configure slave PHY clock lane to bypass long channel clock to DDR clock:
  - Set bit [3](rxclk_rxhs_ddr_clk_sel_if -> disable the DDR clock source) of register 0x308 of the master PHY to 1’b0 ( use short channel to generate DDR)
  - Set bit [3](rxclk_rxhs_ddr_clk_sel_if -> enable the DDR clock source) of register 0x308 of the slave PHY to 1’b1 ( use long channel to generate DDR)
- Override slave PHY clock lane enable (DPHYRXCLK_CLL_demux module):
  - Set bits [1:0](clk_en_lanes_tester,clk_en_lanes_bypass -> enable the clock for tester and bypass the clock lane) of register 0x0E0 of the slave PHY to 2’b11
- Override slave PHY DDR clock lane enable (DPHYHSRX_div124 module):
  - Set bit [1]( rxclk_rxhs_ddr_clk_en_bypass –> enable DDR clock bypass) of register 0x0E1 of the slave PHY to 1’b1
  - Set bit [3]( rxclk_rxhs_ddr_clk_en –> enable the HS DDR clock) of register 0x307 of the slave PHY to 1’b1 (this configuration can be done when setting slave PHY clock lane to don’t drive long channel clock)
- Turn off slave PHY LP-RX clock lane:
  - Set bit [7]( lprxponcd_bypass_clklane -> enable the LP-CD bypass) of register 0x304 of the slave PHY to 1’b1
  - Set bits [4:0]( lprxponulp_clklane, lprxponulp_bypass_clklane, lprxponlp_clklane, lprxponlp_bypass_clklane, lprxponcd_clklane - > disable the ulp mode,LP mode and enable the ULP mode bypass control) of register 0x305 of the slave PHY to 5’b01010
- Release reset for master PHY and wait until all its lanes (including clock lane) reach STOPSTATE
- Release reset for slave PHY and wait until all its data lanes reach STOPSTATE

Aggregation Power up/initialization sequence :

1. Assert reset for both DPHYs (shutdownz=rstz=1’b0)
2. Program relevant register of both DPHYs according to DPHY “standard” initialization seq ( see DPHY-DB , set enableclk = 1’b0 of Slave DPHY )
3. Program relevant register of Master and Slave according to DPHY “aggregation” initialization seq ( see aggregation app notes)
4. Release shutdownz (shutdownz=1’b1 ) for both DPHYs
5. Release rstz (rstz =1’b1 ) for Master DPHY
6. Wait until Master DPHY asserts stopstatedata_n and stopstateclkout indicating DPHY is receiving LP11
7. Release rstz (rstz =1’b1 ) for Slave DPHY
8. Wait until Slave DPHY asserts stopstatedata_n indicating DPHY is receiving LP11
9. Both DPHYs are in LP11 state and ready to receive data/deskew bursts

## 8.4 MIPI TX

### 8.4.1 Overview

&#8195; &#8195; MIPI TX implements the physical layer of TX universal lanes for the MIPI D-PHY interface. The PHY is stacked in a configuration with four data lanes and one clock lane. Lane 0 is unidirectional for HS support and is bidirectional for Escape modes (LPDT, Trigger, ULPS) and Turnaround and other lanes are unidirectional supporting HS and TX Escape modes (Trigger, ULPS). Clocklane is unidirectional supporting HS and ULPS.<br>

The PHY can be used for DSI host applications.<br>

The PHY also includes a clock multiplier PLL for high-speed (HS) clock generation. The PHY is targeted for high-speed data digital transmission between a host processor and display drivers supporting a maximum effective bit rate of 2.5 Gbps per lane. The assembled four-data-lane system enables up to 10 Gbps aggregate communication throughput, delivering the bandwidth needed for high-throughput data transfer.<br>

There is an additional reduced-throughput, low-power data transfer mode in each differential pair, which reduces line count and minimizes cable wires and EMI shielding requirements.<br>

### 8.4.2 Function description

#### 8.4.2.1 Features

The PHY has the following features:

- Configuration clock-27MHz
- Lane operation ranging from 80 Mbps to 2.5 Gbps in forward direction
- Aggregate throughput up to 10 Gbps with four data lanes
- Attachable PLL clock multiplication unit for High-Speed operation
- 50% DDR output clock duty-cycle
- Maximum LP data rate supported of 10 Mbps
- PHY-Protocol Interface (PPI) for clock and data lanes
- Low-power Escape modes and Ultra Low Power state
- Programmable HS Amplitude Levels
- HS Slew Rate Control
- External Reference Resistor (200 Ω) required only for calibration process
- Internal Pattern Generator
- Intra-PHY testability
  - LP/ULPS External Loopback
  - I/O Continuity Test Support
- Inter-PHY testability
  - PHY-2-PHY High Speed Checker
  - PHY-2-PHY High Speed Loopback
  - PHY-2-PHY LP/ULPS External Loopback
- Analog Test Bus
- Internal ADC for digital voltage sensing
- Power Collapsing
- 1.8 V (+10%,-7%) analog high voltage supply operation (vph)
- 0.8 V (+10%,-7%) analog low-voltage analog supply operation (vp)
- 0.8 V (+10%,-7%) digital voltage supply operation (vdd)

#### 8.4.2.2 Control Mode

&#8195; &#8195; Control mode is the default operating mode. After the initialization is completed (analog calibrations and PLL locking), the PHY remains in this default mode until a request is made either by the protocol layer, or directly through the sequence of low-power signals in the lanes in case of RX (only present in data lane 0). While in control mode, the transmitter side sets the LP-11 state in the lines - this is also called the Stop state.

The receiver side remains in control mode while receiving LP-11 in the lines. Any request must start from and end in Stop state. Following a request, a lane can leave control mode for either high-speed data transfer mode, Escape mode, or Ultra Low Power state.

#### 8.4.2.3 High-Speed Data Transmission

&#8195; &#8195; Once the initialization sequence is completed, the PHY remains in control mode, which is the default operating mode, until some request appears. High-speed is one of the possible requests at this point. High-speed data transmission occurs in bursts. Only during these bursts the lanes are in high-speed mode. A high-speed burst must start from and return to a Stop state (control mode). A high-speed burst allows for the transmission of payload data by the data lanes. Inherent to such data transmission is the existence of a valid DDR clock in the clock lane. High-speed data bursts are independent for each lane, which means that each data lane can end a high-speed transmission independently of the state of the remaining data lanes. A burst contains the low-power initialization sequence, the high-speed data payload, and also the end of transmission sequence.<br>

From the transmitter side, high-speed mode is entered when the corresponding txrequesths input is set high (assuming that the PHY is in Stop state), PLL is enabled and locked. A TX HS request is not allowed if these conditions are not met. This request is processed in a slightly different way for clock and data lanes. For a clock lane, processing the high-speed starts wtih the transmission of a low-power sequence (LP01 and LP00). Only after generating this sequence the low-power driver is disabled, and the high-speed driver enabled. After the time necessary to settle TCLK-ZERO, the transmission of the high-speed DDR clock starts. For a data lane, the high-speed entry sequence is the same as for clocklanes (LP01(TLPX) followed by LP00 (THS-prepare) and by THS-ZERO), but in addition, before the payload data there is a leader sequence (THS-SYNC value 8’h1D) that allow for the receiver synchronization. The transmission of such sequence requires the existence of a valid high-speed clock signal in the clock lane. When the high-speed request input is disabled, each lane leaves the high-speed data transmission mode. It is important that a clock lane must be in high-speed mode during the complete high-speed data transmission state of all the lanes. The clock lane must enter the high-speed mode before a high-speed data transmission (Tclk-pre) begins and it must not leave this state before all the lanes finish their respective high-speed (Tclk-post). The operation sequence when leaving the high-speed mode is also slightly different for data and clock lanes. For a clock lane, the high-speed transmission always ends with a HS-0 state (TCLK-trail), followed by the disabling of the high-speed driver, and enabling of low-power driver. As for a data lane, the transmission ends with the differential state opposite to the last bit transmitted (THS-trail), followed by the disabling of the high-speed driver, and enabling of the low-power driver driving Stop state in the lines (LP11) and returning to Control Mode.<br>

![](./pictures/picture/display/tx%20hs.jpeg)

Figure 8-9 High Speed data reception

#### 8.4.2.4 Escape Mode

&#8195; &#8195; Escape mode is a special mode of operation that uses the data lanes to communicate using the low-power states at low-speed. The PHY supports this mode in both directions for data lane 0 and only in forward direction for lanes 1 to 3. A Data Lane enters the Escape mode through an Escape mode entry procedure (LP-11, LP-10, LP-00, LP-01, LP-00), if an LP-11 is detected before reaching LP-00 state, the entry is aborted and the receiver returns to the Stop state. Once the sequence is correctly completed, the transmitter sends an 8-bit command to indicate a requested action.<br>

The table shows the Escape mode supported actions. If the entry command is not valid, it is ignored, erresc error flag goes high, and the receiver waits until the transmitter returns to the Stop state. The PHY applies Spaced-One-Hot encoding (a Mark state is interleaved with a Space state) on commands and data.<br>

Each symbol consists of the following two parts:<br>

- One-Hot phase
- Space state To transmit one bit, a Mark-1 should be sent followed by the Space state. In the case of a zero bit, a Mark-0 should be sent followed by Space state.

Table 8-3 Possible Escape Mode Sequences for Data Lanes

|Escape Mode Action|Entry Command Pattern(First Bit to Last Bit to be Transmitted) |Command Type|
|--|--|--|
|Low-Power Data Transmission |8'b11100001 |mode|
|Ultra- Lower Power State |8'b00011110 |mode|
|Reset Trigger |8'b01100010 |trigger|
|Unknown - 3 |8'b01011101 |trigger|
|Unknown - 4 |8'b00100001 |trigger|
|Unknown - 5 |8'b10100000 |trigger|

**Low-Power Data Transmission (LPDT)**
In LPDT mode, the data can be transmitted by the protocol at low speed in Low-Power mode—high-speed drivers or receivers are off and low-power drivers or receivers are on. During LPDT, the protocol can pause by maintaining a Space state on the lines. The last state before exiting Escape mode is Mark-1—not considered as 1 bit—because it is followed by the Stop state.

Data shall be encoded on the lines with the same Spaced-One-Hot code as used for the Entry Commands. This encoding allows data to be self-clocked and does not rely on the Clock Lane.<br>
![](./pictures/picture/display/lpdt.jpeg)

Figure 8-10 LPDT example

**Remote Trigger**
This mode allows the protocol to send a flag to the receiving side, on request of the transmitting side. If the Entry Command Pattern matches the Reset-Trigger Command a Trigger is flagged to the protocol at the receive side through the logical PPI. Any bit received after a Trigger Command but before the Lines go to Stop state shall be ignored. Therefore, dummy bytes can be concatenated in order to provide Clock information to the receive side.

**Ultra Low Power State (ULPS)**
This mode has the lowest power consumption (which can be further reduced when PHY automatically turns off PLL and part of AFE circuitry if all enabled lanes are in forward direction and enter ULPS), excluding the Shutdown mode. For data lanes, this mode is entered by sending an Ultra Lower Power state entry command, after the Escape mode entry command. During this mode, the lines are in the Space state (LP-00). Although the Clock lane does not support regular Escape mode, the Clock lane supports ULPS.

To exit ULPS, the transmitter side drives a Mark-1 followed by a Stop state. The Twakeup time must be ensured by the protocol layer, possibly using TXUlpsExit and TXRequestEsc/TXUlpsClk control signals. By default, the PLL clock multiplier and part of AFE circuitry is switched off if all enabled lanes are in ULPS. If one of the lanes leaves ULPS (using txulpsexit), the PHY will enable the PLL and turn AFE completely on. It is required that the txbyteclkhs clock connection to txbyteclksrc is active and not gated for the ULPS exit procedure to complete. All enabled lanes need to exit ULP state at the same time. The forcepll signal can be used to maintain the PLL enabled during ULPS or to disable it during ULPS. For this, forcepll needs to be asserted before the PHY enters in ULPS state.

If PLL is disabled during ULPS, and PLL configuration is being done through the PLL SoC signals you must apply updatepll pulse before exiting from ULPS.

During ULPS state, cfg_clk external clock can be gated for additional power savings as indicated in the following reference procedure:

1. Enter ULP in all enabled lanes (including clock lane) - Global ULP state.
2. Wait until ulpsactivenot_* =1’b0 in all lanes.
3. Wait 20 cfg_clk cycles.
4. Gate cfg_clk.
5. Ungate cfg_clk, at least 20 clock cycles prior to leaving ULP.
6. Leave ULP.
7. Wait until ulpsactivenot_* =1’b1 in all lanes.

**Turnaround**
The PHY allows the transmission direction of the data lane 0 to be swapped by means of a turnaround request. The sequence of a turnaround operation occurs in this way:

1. Transmitter side<br>
a. Starts when turnrequest_0 input is set high on transmitter side, assuming the PHY is in Stop state<br>
b. Transmitter sends specific low-power sequence—LP11, LP10, LP00, L10, L00<br>
2. Receiver side<br>
a. After receiving complete low-power sequence, receiver enables low-power driver<br>
b. Transmits LP00, indicating change setting direction_0 output low<br>
c. Overlapping LP00 transmitted by initial transmitter<br>
d. Initial receiver side transmits LP10, followed by LP11, returning to Control mode<br>

The turnaround procedure is the same for a Forward-to-Reverse direction or Reverse-to-Forward direction. However, in the Reverse-to-Forward direction, lane 0 only supports Escape Mode.<br>

![](./pictures/picture/display/turnaround.jpeg)

Figure 8-11 Turnaround Timing Diagram

#### 8.4.2.5 Control and Test Modes

&#8195; &#8195; The PHY contains a set of control registers that are primarily used for the PHY configuration of its normal operating modes but that are also used for testing either under the scope of normal silicon characterization or debug activities and production testing in the ATE environment. These control registers are accessible through the PHY test and control interface signals (testdin[7:0], testdout[7:0], testen, testclk and testclr). For correct configuration and testability of the PHY, ensure that this test and control interface is accessible through the link controller and/or by any other means (multiplex/demultiplex layer to chip I/Os, JTAG controller, and so on).

This section contains the timing diagrams for configuring a test code in the PHY. The standard procedure is two-folded; first the necessary test code is programmed and then the related test data words are fed to the tester's inputs.

To configure a test code, have the PHY in shutdown mode (shutdownz=0) and then reset it (rstz=0). This avoids the transient periods in the operation during re-configuration procedures. It is also recommended to apply a tester reset pulse (testclr = 1) before any test code configuration.

The test code programming is done using the following steps:<br>

1. Set the desired test code<br>
a. Ensure that testclk is set to high.<br>
b. Place the 8-bit word corresponding to the test code in TESTDIN.<br>
c. Set testen to high.<br>
d. Set testclk to low.<br>
With the falling edge on testclk, the TESTDIN[7:0] signal content is latched internally as the
current test code.<br>
e. Set testen to low.<br>
2. Enter the necessary test data<br>
a. Set testclk to low, if not done already.<br>
b. Place the 8-bit word corresponding to the required test data in TESTDIN.<br>
c. Set testclk to high.<br>
Test data is programmed internally.<br>
d. Repeat the steps to add more test data for the same test code.<br>

Repeat the above procedure to program subsequent test codes. Additionally, a test reset procedure (testclr = 1) is only needed prior to the first programming operation or if you wish to reset the PHY's configuration to its default values and override any changes made meanwhile.

Here shows a generic timing diagram for test operation. After a test code is effectively programmed, TESTDOUT[7:0] asynchronously outputs relevant data for that specific test code, whether it is pure read-back data or other meaningful signals.<br>

![](./pictures/picture/display/testinf.jpeg)

Figure 8-12 Testability Interface Timing Diagram

### 8.4.3 Interface description

| Pins | I/O | Description |
| -- | --- | --- |
|rext_0 | IO | 200 ohm External termination resistor|
|rext_1 |IO |200 ohm External termination resistor.|
|atb_0 |IO |Analog test bus pin|
|Clkn0 |IO |Negative D-PHY Differential Clock Line|
|Clkp0 |IO |Positive D-PHY Differential Clock Line|
|Clkn1 |IO |reserved|
|Clkp1 |IO |reserved|
|datan0 |IO |Negative D-PHY Differential Data Line 0|
|datap0 |IO |Positive D-PHY Differential Data Line 0|
|datan1 |IO |Negative D-PHY Differential Data Line 1|
|datap1 |IO |Positive D-PHY Differential Data Line 1|
|datan2 |IO |Negative D-PHY Differential Data Line 2|
|datap2 |IO |Positive D-PHY Differential Data Line 2|
|datan3 |IO |Negative D-PHY Differential Data Line 3|
|datap3 |IO |Positive D-PHY Differential Data Line 3|

### 8.4.4 Register summary

| offset address | register | description|
| --- | -- | --|
|0x0000 | [TXDPHY_CFG0](#jump284_TXDPHY_CFG0) | configuration register 0 for Txdphy|
|0x0004 | [TXDPHY_CFG1](#jump285_TXDPHY_CFG1) | configuration register 1 for Txdphy|
|0x0008 | [TXDPHY_PLL_CFG](#jump286_TXDPHY_PLL_CFG) | configuration register for PLL|
|0x000c | [TXDPHY_PLL_OBS](#jump287_TXDPHY_PLL_OBS) | observe register for PLL|
|0x0010 | [TXDPHY_PLL_CFG1](#jump288_TXDPHY_PLL_CFG1) | configuration register 1 for Txdphy|
|0x0014 | [TXDPHY_PLL_OBS1](#jump289_TXDPHY_PLL_OBS1) | observe register 1 for PLL|
|0x0018 | [DSI_CFG](#jump290_DSI_CFG) | configuration register for DSI|
|0x001c | [TXDPHY_STA](#jump291_TXDPHY_STA) | status register for Txdphy|

### 8.4.5 Register description

<span id = "jump284_TXDPHY_CFG0">Name=TXDPHY_CFG0,offset=0x0  </span>

| Bits  | Access Mode | Name | Description | Reset Value |
|  ---- |  ---------- |  --- |  ---------- |  ---------- |
| 29:23 | RO | cont_data_1 | "phy1 <br>Each pin of this output bus is used to verify the continuity from the <br>chips pin all the way to the PHYs analog ports (package, bonding, <br>die, etc). For more information about test modes, see the test modes <br>section.<br>■ cont_data[0]: rext<br>■ cont_data[1]: clkn<br>■ cont_data[2]: clkp<br>■ cont_data[3]: datan0<br>■ cont_data[4]: datap0<br>■ cont_data[5]: datan1<br>■ cont_data[6]: datap1" <br>| 0x0 |
| 22:16 | RO | cont_data_0 | "phy0<br>Each pin of this output bus is used to verify the continuity from the<br>chips pin all the way to the PHYs analog ports (package, bonding,<br>die, etc). For more information about test modes, see the test modes<br>section.<br>■ cont_data[0]: rext<br>■ cont_data[1]: clkn<br>■ cont_data[2]: clkp<br>■ cont_data[3]: datan0<br>■ cont_data[4]: datap0<br>■ cont_data[5]: datan1<br>■ cont_data[6]: datap1" | 0x0 |
| 15 | RW | cont_en_1 | "This signal places the macro in IO continuity test mode. All other<br>interface signals should be placed in their default values" | 0x0 |
| 14 | RW | cont_en_0 | "This signal places the macro in IO continuity test mode. All other<br>interface signals should be placed in their default values" | 0x0 |
| 13:8 | RW | cfgclkfreqrang_1 | "phy1<br>System clock frequency configuration preset. Should be set<br>according to the following equation:<br>cfgclkfreqrange = round[(Fcfg_clk(MHz)-17)*4]" | 0x0 |
| 7:2 | RW | cfgclkfreqrang_0 | "phy0<br>System clock frequency configuration preset. Should be set<br>according to the following equation:<br>cfgclkfreqrange = round[(Fcfg_clk(MHz)-17)*4]" <br>| 0x0 |
| 1 | RW | basedir_1 | "Configures the Base Direction for Lane (TxDphy 1)<br>■ basedir_0 = 1: Configures lane as RX upon startup of the PHY<br>■ basedir_0 = 0: Configures lane as TX" | 0x0 |
| 0 | RW | basedir_0 | "Configures the Base Direction for Lane (TxDphy 0)<br>■ basedir_0 = 1: Configures lane as RX upon startup of the PHY<br>■ basedir_0 = 0: Configures lane as TX" | 0x0 |

<span id = "jump285_TXDPHY_CFG1">Name=TXDPHY_CFG1,offset=0x4, Write_enable=no </span>

| Bits  | Access Mode | Name | Description | Reset Value |
|  ---- |  ---------- |  --- |  ---------- |  ---------- |
| 23 | RW | sta_phy_clr | clear phy1 err sta | 0x0 |
| 22  | RW | phy_test_sel | 1:config  phy1    0: config phy0 | 0x0 |
| 21 | RW | turndisable_1 | "Disable Turn Around<br>This signal is used to prevent the bi-directional lane from processing<br>a turn-around request in the lane interconnection.<br>Note: This is useful to prevent a potential ""lock-up"" situation when a<br>unidirectional lane module is connected to a bi-directional lane<br>module." | 0x0 |
| 20 | RW | turndisable_0 | "Disable Turn Around<br>This signal is used to prevent the bi-directional lane from processing<br>a turn-around request in the lane interconnection.<br>Note: This is useful to prevent a potential ""lock-up"" situation when a<br>unidirectional lane module is connected to a bi-directional lane<br>module." | 0x0 |
| 19:13 | RW | hsfreqrange_1 | "High-speed Frequency Range Selection.<br>This signal should be set with the D-PHY in power-down and must<br>not change during operation.<br>This signal can be overridden through D-PHY test control registers." | 0x0 |
| 12:6 | RW | hsfreqrange_0 | "High-speed Frequency Range Selection.<br>This signal should be set with the D-PHY in power-down and must<br>not change during operation.<br>This signal can be overridden through D-PHY test control registers." | 0x0 |
| 5 | RW | forcetxstopmode_3 | "lane 3<br>Force Lane Module into Transmit Mode and Generate Stop State<br>This signal allows the protocol layer to force a bi-directional lane<br>module into transmit mode and Stop state following an error<br>indication (for example, Expired Timeout). When this signal is high,<br>the lane module immediately transitions into transmit mode and the<br>module state machine is forced into the Stop state" | 0x0 |
| 4 | RW | forcetxstopmode_2 | "lane 2<br>Force Lane Module into Transmit Mode and Generate Stop State<br>This signal allows the protocol layer to force a bi-directional lane<br>module into transmit mode and Stop state following an error<br>indication (for example, Expired Timeout). When this signal is high,<br>the lane module immediately transitions into transmit mode and the<br>module state machine is forced into the Stop state" | 0x0 |
| 3 | RW | forcetxstopmode_1 | "lane 1<br>Force Lane Module into Transmit Mode and Generate Stop State<br>This signal allows the protocol layer to force a bi-directional lane<br>module into transmit mode and Stop state following an error<br>indication (for example, Expired Timeout). When this signal is high,<br>the lane module immediately transitions into transmit mode and the<br>module state machine is forced into the Stop state" | 0x0 |
| 2 | RW | forcetxstopmode_0 | "lane 0<br>Force Lane Module into Transmit Mode and Generate Stop State<br>This signal allows the protocol layer to force a bi-directional lane<br>module into transmit mode and Stop state following an error<br>indication (for example, Expired Timeout). When this signal is high,<br>the lane module immediately transitions into transmit mode and the<br>module state machine is forced into the Stop state" | 0x0 |
| 1 | RW | forcerxmode_1 | "Force Lane Module into Receive Mode/Wait for Stop State<br>This signal allows the protocol layer to initialize a lane module or<br>force a bi-directional lane module into receive mode. This signal is<br>used to solve a contention situation. When this signal is high, the<br>lane module immediately transitions into receive control mode and<br>waits for a Stop state to appear on the Lane interconnect" | 0x0 |
| 0 | RW | forcerxmode_0 | "Force Lane Module into Receive Mode/Wait for Stop State<br>This signal allows the protocol layer to initialize a lane module or<br>force a bi-directional lane module into receive mode. This signal is<br>used to solve a contention situation. When this signal is high, the<br>lane module immediately transitions into receive control mode and<br>waits for a Stop state to appear on the Lane interconnect" | 0x0 |

<span id = "jump286_TXDPHY_PLL_CFG">Name=TXDPHY_PLL_CFG,offset=0x8, Write_enable=no </span>

| Bits  | Access Mode | Name | Description | Reset Value |
|  ---- |  ---------- |  --- |  ---------- |  ---------- |
| 30:27 | RW | n | "Control of the input frequency division ratio N (1 to 16) for SoC direct<br>PLL control.<br>This signal can control the PLL if pll_shadow_control = 1'b0" | 0x0 |
| 26:17 | RW | m | "Control of the feedback multiplication ratio M (40 to 625) for SoC<br>direct PLL control.<br>This signal can control the PLL if pll_shadow_control = 1'b0" | 0x0 |
| 16:11 | RW | int_cntrl | "Integral Charge Pump control for SoC direct PLL control.<br>This signal can control the PLL if pll_shadow_control = 1'b0<br>Power down value=000000" | 0x0 |
| 10 | RW | gp_clk_en | Enable signal for clkout_gp clock | 0x0 |
| 9:8 | RW | gmp_cntrl | "Controls the effective loop-filter resistance (=1/gmp) to<br>increase/decrease MPLL bandwidth and compensate for change in<br>divider modulus (n_cntrl). For SoC direct PLL control.<br>This signal can control the PLL if pll_shadow_control = 1'b0" | 0x0 |
| 7 | RW | force_lock | "Force lock to SOC:<br>■ 0 - according to lock detector (default)<br>■ 1 - lock indication forced" | 0x0 |
| 6:0 | RW | cpbias_cntrl | "Charge Pump bias control, for SoC direct PLL control.<br>This signal can control the PLL if pll_shadow_control = 1'b0" | 0x0 |

<span id = "jump287_TXDPHY_PLL_OBS">Name=TXDPHY_PLL_OBS,offset=0xc, Write_enable=no </span>

| Bits  | Access Mode | Name | Description | Reset Value |
|  ---- |  ---------- |  --- |  ---------- |  ---------- |
| 30:27 | RO | n_obs | "Output of multiplexer controlled by pll_shadow_control signal.<br>This output signal represents the control signal provided by PHY test<br>control registers or SoC control depending on pll_shadow_control<br>selection. Used for SOC observability of the n_obs that is controlling<br>the PLL." | 0x0 |
| 26:17 | RO | m_obs | "Output of multiplexer controlled by pll_shadow_control signal.<br>This output signal represents the control signal provided by PHY test<br>control registers or SoC control depending on pll_shadow_control<br>selection. Used for SOC observability of the m_obs that is controlling<br>the PLL" | 0x0 |
| 16 | RO | lock | "PLL Lock Signal<br>When set, it signals that the PLL acquired lock with input refclk. This<br>signal can be overridden through D-PHY test control registers" | 0x0 |
| 15:10 | RO | int_cntrl_obs | "Output of multiplexer controlled by pll_shadow_control signal.<br>This output signal represents the control signal provided by PHY test<br>control registers or SoC control depending on pll_shadow_control<br>selection. Used for SOC observability of the int_cntrl_obs that is<br>controlling the PLL." | 0x0 |
| 9:8 | RO | gmp_cntrl_obs | "Output of multiplexer controlled by pll_shadow_control signal.<br>This output signal represents the control signal provided by PHY test<br>control registers or SoC control depending on pll_shadow_control<br>selection.<br>Used for SOC observability of the gmp_cntrl_obs that is controlling<br>the PLL." | 0x0 |
| 7:1 | RO | cpbias_cntrl_obs | "Output of multiplexer controlled by pll_shadow_control signal.<br>This output signal represents the control signal provided by PHY test<br>control registers or SoC control depending on pll_shadow_control<br>selection. Used for SOC observability of the cpbias_cntrl_obs that is<br>controlling the PLL" | 0x0 |
| 0 | RO | clkout_gp | Auxiliary, general purpose clock F=VCO/2 | 0x0 |

<span id = "jump288_TXDPHY_PLL_CFG1">Name=TXDPHY_PLL_CFG1,offset=0x10, Write_enable=no </span>

| Bits  | Access Mode | Name | Description | Reset Value |
|  ---- |  ---------- |  --- |  ---------- |  ---------- |
| 16:11 | RW | vco_cntrl | "VCO operating range for SoC direct PLL control, needs to be set<br>appropriately to frequency of operation.<br>This signal can control the PLL if pll_shadow_control = 1'b0" | 0x0 |
| 10 | RW | updatepll | "Control for PLL operation frequency updated.<br>When exercised, PLL SoC control signals are latched to PLL<br>shadow_registers to set PLL operating frequency" | 0x0 |
| 9 | RW | shadow_clear | "Shadow registers clear.<br>Rise edge sensitive." | 0x0 |
| 8:3 | RW | prop_cntrl | "Proportional Charge Pump control for SoC direct PLL control.<br>This signal can control the PLL if pll_shadow_control = 1'b0<br>Power down value=000000" | 0x0 |
| 2 | RW | pll_shadow_control | "Selection of PLL configuration mechanism. PLL can be configured<br>through D-PHY or through SoC control and shadow control registers:<br>■ 0: SoC control and shadow registers<br>■ 1: D-PHY contro" | 0x0 |
| 1:0 | RW | clksel | "Control of PLL clock output selection.<br>■ 00 - Clocks stopped<br>■ 01 - Clock generation<br>■ 10 - Buffered clkext<br>■ 11 - Forbidden" | 0x0 |

<span id = "jump289_TXDPHY_PLL_OBS1">Name=TXDPHY_PLL_OBS1,offset=0x14, Write_enable=no </span>

| Bits  | Access Mode | Name | Description | Reset Value |
|  ---- |  ---------- |  --- |  ---------- |  ---------- |
| 12:7 | RO | vco_cntrl_obs | "Output of multiplexer controlled by pll_shadow_control signal.<br>This output signal represents the control signal provided by PHY test<br>control registers or SoC control depending on pll_shadow_control<br>selection. Used for SOC observability of the vco_cntrl_obs that is<br>controlling the PLL." | 0x0 |
| 6:1 | RO | prop_cntrl_obs | "Output of multiplexer controlled by pll_shadow_control signal.<br>This output signal represents the control signal provided by PHY test<br>control registers or SoC control depending on pll_shadow_control<br>selection. Used for SOC observability of the prop_cntrl_obs that is<br>controlling the PLL" | 0x0 |
| 0 | RO | pll_shadow_control_obs | "Output of multiplexer controlled by pll_shadow_control signal.<br>This output signal represents the control signal provided by PHY test<br>control registers or SoC control depending on pll_shadow_control<br>selection. Used for SOC observability of the pll_shadow_control_obs<br>that is controlling the PLL." | 0x0 |

<span id = "jump290_DSI_CFG">Name=DSI_CFG,offset=0x18, Write_enable=no </span>

| Bits  | Access Mode | Name | Description | Reset Value |
|  ---- |  ---------- |  --- |  ---------- |  ---------- |
| 2 | RW | dpiupdatecfg | Control Signal. This signal is used to indicate that the next frame<br> will have new video configuration | 0x0 |
| 1 | RW | dpicolorm | Control Signal. It is used to switch between normal color and reduced <br>color mode | 0x0 |
| 0 | RW | dpishutdn | color mode. | 0x0 |

<span id = "jump291_TXDPHY_STA">Name=TXDPHY_STA,offset=0x1c, Write_enable=no </span>

| Bits  | Access Mode | Name | Description | Reset Value |
|  ---- |  ---------- |  --- |  ---------- |  ---------- |
| 4 | RO | errsyncesc_0_phy1 |  | 0x0 |
| 3 | RO | erresc_0_phy1 |  | 0x0 |
| 2 | RO | errcontrol_0_phy1 |  | 0x0 |
| 1 | RO | errcontentionlp1_0_phy1 |  | 0x0 |
| 0 | RO | errcontentionlp0_0_phy1 |  | 0x0 |

### 8.4.6 Application description

#### 8.4.6.1 Start-Up sequence for 2lane

&#8195; &#8195; Before D-PHY power-up, the D-PHY needs to be properly configured for the desired operation. This needs to be done with the PHY in shutdown mode and it is assumed that such configurations are static or at least are stable prior to leaving the Shutdown mode.<br>

Before D-PHY power, set mpll_prg[0]=1 to set PLL regulator in bypass. This control signal can be configured to mpll_prg[0]=0 when in ULPS or power-down for reduced power consumption.<br>

The D-PHY operating frequency and input reference clock frequency need to be configured through hsfreqrange[6:0] and cfgclkfreqrange[5:0].<br>
■ IP operating frequency: hsfreqrange[6:0]<br>
■ Input reference clock frequency: cfgclkfreqrange[5:0]<br>
Regarding input system clock cfg_clk frequency, cfgclkfreqrange[5:0] needs to be configured according to the following formula:<br>
cfgclkfreqrange[5:0] = round[(Fcfg_clk(MHz)-17)*4]<br>

To configure the bit rate operation you should directly configure hsfreqrange for the desired frequency range or set the register hsfreqrange, “Test Code: 0x44”, with the proper code. You can only configure hsfreqrange before the D-PHY power-up. You can not change hsfreqrange setting during active operation.<br>

The PLL needs always to be properly configured for the desired operating frequency before D-PHY power-up. This configuration can be done through the D-PHY test and control interface or through the PLL SoC shadow registers interface. <br>

The PHY consists of four data lanes, but applications can use four or lesser number data lanes. In such cases, you are granted access to individual enabling signals (enable_n) that control which lanes should be used and evolve through all the necessary initialization steps. It is not allowed for the enable signals to be changed during operation. They should be set in power-down.When the PHY is operating in HS mode data lane 0 must be enabled.

After the PLL is configured, the D-PHY is responsible for the power-up and power-down of the PLL within its power sequence logic; this control is transparent to you. After rstz and shutdownz are released, the D-PHY starts its power-up sequence and, with it enabled, the PLL will lock to the configured operation.<br>

It is assumed that all configurations are static or at least are stable prior to leaving the Shutdown mode. This includes not only configurations through D-PHY SoC interface but all configurations done through the D-PHY test and control interface.<br>

After the reset signals (rstz and shutdownz) are released, the PHY begins an initialization sequence to allow correct operation. The sequence of the release of signals is not critical, but it is recommended that shutdownz precede rstz. It is assumed that the cfg_clk signal is available and stable by that time. If there are no test or configuration operations to be performed, the testclr signal can be kept at logic high level.<br>

Otherwise, the testclr must be de-asserted to bring the control logic out of reset and allow for the necessary configuration steps through the control interface.<br>

The D-PHY specification has many timing intervals which have to be followed to ensure proper operation.<br>

The initialization sequence ends when stopstate LP11 is driven in the lanes and the PHY reaches Control
Mode state.<br>

Table 8-4 Frequency Ranges and Defaults

| Range (Mbps)  | Default Bit Rate (Mbps)  | hsfreqrange[6:0]|
|  -- |  -- |  --|
| 80 - 97.125  | 80 | 0000000|
| 80 - 107.625  | 90 | 0010000|
| 83.125 - 118.125  | 100 | 0100000|
| 92.625 - 128.625  | 110 | 0110000|
| 102.125 - 139.125  | 120 | 0000001|
| 111.625 - 149.625  | 130 | 0010001|
| 121.125 - 160.125  | 140 | 0100001|
| 130.625 - 170.625  | 150 | 0110001|
| 140.125 - 181.125  | 160 | 0000010|
| 149.625 - 191.625  | 170 | 0010010|
| 159.125 - 202.125  | 180 | 0100010|
| 168.625 - 212.625  | 190 | 0110010|
| 182.875 - 228.375  | 205 | 0000011|
| 197.125 - 244.125  | 220 | 0010011|
| 211.375 - 259.875  | 235 | 0100011|
| 225.625 - 275.625  | 250 | 0110011|
| 249.375 - 301.875  | 275 | 0000100|
| 273.125 - 328.125  | 300 | 0010100|
| 296.875 - 354.375  | 325 | 0100101|
| 320.625 - 380.625  | 350 | 0110101|
| 368.125 - 433.125  | 400 | 0000101|
| 415.625 - 485.625  | 450 | 0010110|
| 463.125 - 538.125  | 500 | 0100110|
| 510.625 - 590.625  | 550 | 0110111|
| 558.125 - 643.125  | 600 | 0000111|
| 605.625 - 695.625  | 650 | 0011000|
| 653.125 - 748.125  | 700 | 0101000|
| 700.625 - 800.625  | 750 | 0111001|
| 748.125 - 853.125  | 800 | 0001001|
| 795.625 - 905.625  | 850 | 0011001|
| 843.125 - 958.125  | 900 | 0101001|
| 890.625 - 1010.625  | 950 | 0111010|
| 938.125 - 1063.125  | 1000 | 0001010|
| 985.625 - 1115.625  | 1050 | 0011010|
| 1033.125 - 1168.125  | 1100 | 0101010|
| 1080.625 - 1220.625  | 1150 | 0111011|
| 1128.125 - 1273.125  | 1200 | 0001011|
| 1175.625 - 1325.625  | 1250 | 0011011|
| 1223.125 - 1378.125  | 1300 | 0101011|
| 1270.625 - 1430.625  | 1350 | 0111100|
| 1318.125 - 1483.125  | 1400 | 0001100|
| 1365.625 - 1535.625  | 1450 | 0011100|
| 1413.125 - 1588.125  | 1500 | 0101100|
| 1460.625 - 1640.625  | 1550 | 0111101|
| 1508.125 - 1693.125  | 1600 | 0001101|
| 1555.625 - 1745.625  | 1650 | 0011101|
| 1603.125 - 1798.125  | 1700 | 0101110|
| 1650.625 - 1850.625  | 1750 | 0111110|
| 1698.125 - 1903.125  | 1800 | 0001110|
| 1745.625 - 1955.625  | 1850 | 0011110|
| 1793.125 - 2008.125  | 1900 | 0101111|
| 1840.625 - 2060.625  | 1950 | 0111111|
| 1888.125 - 2113.125  | 2000 | 0001111|
| 1935.625 - 2165.625  | 2050 | 1000000|
| 1983.125 - 2218.125  | 2100 | 1000001|
| 2030.625 - 2270.625  | 2150 | 1000010|
| 2078.125 - 2323.125  | 2200 | 1000011|
| 2125.625 - 2375.625  | 2250 | 1000100|
| 2173.125 - 2428.125  | 2300 | 1000101|
| 2220.625 - 2480.625  | 2350 | 1000110|
| 2268.125 - 2500  | 2400 | 1000111|
| 2315.625 - 2500  | 2450 | 1001000|
| 2363.125 - 2500  | 2500 | 1001001|

Power-up configuration examples are provided below. If the test and control interface is to be used before DPHY power-up for any additional configuration or debug purposes, it must be exercised after the testclr pulse and before shutdownz and rstz de-assertion which will start the D-PHY power-up sequence.<br>

While shutdownz and rstz are de-asserted, the DPHY remains in POWERDWN state. If the PHY properly reached the end of its startup sequence, it will be in IDLE state. <br>

Case 1 (operating rate 1 Gbps; cfg_clk=27Mhz; slew rate calibration enabled):

1. Set rstz = 1'b0.
2. Set shutdownz= 1'b0.
3. Set testclr = 1'b1.
4. Wait for 15 ns.
5. Set testclr to low.
6. Set hsfreqrange[6:0] = 7'b0001010.
7. Refer to table “Slew rate vs DDL oscillation target” on page 110 and configure test control registers
with appropriate values for the specified rise/fall time.
8. Set bits [1:0] of test control register with address 0xA3 to 2'b01 to enable slew rate calibration.
9. Set mpll_prg[0]=1'b1 hrough test control register 0x1F.
10. Configure register 0x4a to set prg_on_lane0 (bit 6) to 1'b1
11. Set cfgclkfreqrange[5:0] = round[(Fcfg_clk(MHz)-17)*4] = 6'b101000.
12. Apply cfg_clk signal with 27Mhz frequency.
13. Configure PLL operating frequency through D-PHY test control registers or through PLL SoC
shadow registers interface (see “Initialization” on page 55 for additional details).
14. Set basedir_0 = 1'b0.
15. Set all requests inputs to zero.
16. Wait for 15 ns.
17. Set enable_n and enableclk=1'b1.
18. Wait 5ns.
19. Set shutdownz=1'b1.
20. Wait 5ns.
21. Set rstz=1'b1.
22. Wait until stopstatedata_n and stopstateclk outputs are asserted indicating PHY is driving LP11 in enabled datalanes and clocklane.

#### 8.4.6.2 Start-Up sequence for 4lane

The procedure to setup and operate both PHYs is the following:

- Turn on reset for both macros (shutdownz=rstz=1’b0)
- Release reset for 1st RX PHY (shutdownz=rstz=1’b1) and wait until all its lanes reach STOPSTATE
- Release reset for 2nd RX PHY (shutdownz=rstz=1’b1) and wait until all its lanes reach STOPSTATE
