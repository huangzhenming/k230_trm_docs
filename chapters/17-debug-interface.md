# 17 Debug Interface

## 17.1 Overview

&#8195; &#8195;HDI(Hardware Debug Interface) is used to debug the key control signals (such as clock, reset, interrupt, state machine) and data signals in SoC, so as to improve the controllability and observability of the SoC internal modules.

## 17.2 Block Diagram

[Figure 17-2-1](#Figure_17-2-1) HDI Block Diagram
The block diagram of HDI is shown in Figure 17-2-1.

<div align=center>
<a id=Figure_17-2-1></a>

![](./pictures/images/hdi_block_diagram.jpg)

</div>

## 17.3 FEATURE

- Interface: APB3.0
- Bus data width: 32
- Debug the internal signal of SoC through the Pin
- Debug the signal stored in the memory through the CPU
- Clock: up to 400M

## 17.4 Function Description

There are two debug mode to debug signal on-chip, which are Pin debug mode and CPU debug mode.

### 17.4.1 Pin debug mode

&#8195; &#8195;In the Pin debug mode, It must select one of the input signals firstly. Then according to the configuration, several bits of the selected signal will output from the mapped idle Pin, which not work in the function mode.

The HDI will be started to work after the register debug_en configured from 1'b0 to 1'b1. At this time, the output data from the Pin is valid.

### 17.4.2 CPU debug mode

&#8195; &#8195;In the CPU debug mode, It must select one of the input signals firstly. When the trigger conditions are met, the selected signal will be written into the memory. It will not stop to write into the memory until the memory is full. Finally, the data stored in the memory is sent to the CPU through the APB bus.

The HDI will be started to work after the register debug_en configured from 1'b0 to 1'b1. After the memory is read empty, register debug_en is configured from 1'b1 to 1'b0.

## 17.5 Register Description

### 17.5.1 Register Summary

Table 17-1 describes HDI registers.

**Table 17-1** Summary of HDI registers (base address: 0x9110_7800)

| Offset Address | Register | DESCRIPTIONS |
|----------------|----------|--------------|
| 0x00 | [pin0_pin2bit_sel](#pin0_pin2bit_sel) | Debug signal mapped with pin0~pin3 Configuration Register. |
| 0x04 | [pin1_pin2bit_sel](#pin1_pin2bit_sel) | Debug signal mapped with pin4~pin7 Configuration Register. |
| 0x08 | [pin2_pin2bit_sel](#pin2_pin2bit_sel) | Debug signal mapped with pin8~pin11 Configuration Register. |
| 0x0C | [pin3_pin2bit_sel](#pin3_pin2bit_sel) | Debug signal mapped with pin12~pin15 Configuration Register. |
| 0x10 | [pin4_pin2bit_sel](#pin4_pin2bit_sel) | Debug signal mapped with pin16~pin19 Configuration Register. |
| 0x14 | [pin5_pin2bit_sel](#pin5_pin2bit_sel) | Debug signal mapped with pin20~pin23 Configuration Register. |
| 0x18 | [pin6_pin2bit_sel](#pin6_pin2bit_sel) | Debug signal mapped with pin24~pin27 Configuration Register. |
| 0x1C | [pin7_pin2bit_sel](#pin7_pin2bit_sel) | Debug signal mapped with pin28~pin31 Configuration Register. |
| 0x20 | [bit0_trig_type_sel](#bit0_trig_type_sel) | One of the trigger type (5 types) mapped with bit0. |
| 0x24 | [bit1_trig_type_sel](#bit1_trig_type_sel) | One of the trigger type (5 types) mapped with bit1. |
| 0x28 | [bit2_trig_type_sel](#bit2_trig_type_sel) | One of the trigger type (5 types) mapped with bit2. |
| 0x2C | [bit3_trig_type_sel](#bit3_trig_type_sel) | One of the trigger type (5 types) mapped with bit3. |
| 0x30 | [bit4_trig_type_sel](#bit4_trig_type_sel) | One of the trigger type (5 types) mapped with bit4. |
| 0x34 | [bit5_trig_type_sel](#bit5_trig_type_sel) | One of the trigger type (5 types) mapped with bit5. |
| 0x38 | [bit6_trig_type_sel](#bit6_trig_type_sel) | One of the trigger type (5 types) mapped with bit6. |
| 0x3C | [bit7_trig_type_sel](#bit7_trig_type_sel) | One of the trigger type (5 types) mapped with bit7. |
| 0x40 | [bit8_trig_type_sel](#bit8_trig_type_sel) | One of the trigger type (5 types) mapped with bit8. |
| 0x44 | [bit9_trig_type_sel](#bit9_trig_type_sel) | One of the trigger type (5 types) mapped with bit9. |
| 0x48 | [bit10_trig_type_sel](#bit10_trig_type_sel) | One of the trigger type (5 types) mapped with bit10. |
| 0x4C | [bit11_trig_type_sel](#bit11_trig_type_sel) | One of the trigger type (5 types) mapped with bit11. |
| 0x50 | [bit12_trig_type_sel](#bit12_trig_type_sel) | One of the trigger type (5 types) mapped with bit12. |
| 0x54 | [bit13_trig_type_sel](#bit13_trig_type_sel) | One of the trigger type (5 types) mapped with bit13. |
| 0x58 | [bit14_trig_type_sel](#bit14_trig_type_sel) | One of the trigger type (5 types) mapped with bit14. |
| 0x5C | [bit15_trig_type_sel](#bit15_trig_type_sel) | One of the trigger type (5 types) mapped with bit15. |
| 0x60 | [bit16_trig_type_sel](#bit16_trig_type_sel) | One of the trigger type (5 types) mapped with bit16. |
| 0x64 | [bit17_trig_type_sel](#bit17_trig_type_sel) | One of the trigger type (5 types) mapped with bit17. |
| 0x68 | [bit18_trig_type_sel](#bit18_trig_type_sel) | One of the trigger type (5 types) mapped with bit18. |
| 0x6C | [bit19_trig_type_sel](#bit19_trig_type_sel) | One of the trigger type (5 types) mapped with bit19. |
| 0x70 | [bit20_trig_type_sel](#bit20_trig_type_sel) | One of the trigger type (5 types) mapped with bit20. |
| 0x74 | [bit21_trig_type_sel](#bit21_trig_type_sel) | One of the trigger type (5 types) mapped with bit21. |
| 0x78 | [bit22_trig_type_sel](#bit22_trig_type_sel) | One of the trigger type (5 types) mapped with bit22. |
| 0x7C | [bit23_trig_type_sel](#bit23_trig_type_sel) | One of the trigger type (5 types) mapped with bit23. |
| 0x80 | [bit24_trig_type_sel](#bit24_trig_type_sel) | One of the trigger type (5 types) mapped with bit24. |
| 0x84 | [bit25_trig_type_sel](#bit25_trig_type_sel) | One of the trigger type (5 types) mapped with bit25. |
| 0x88 | [bit26_trig_type_sel](#bit26_trig_type_sel) | One of the trigger type (5 types) mapped with bit26. |
| 0x8C | [bit27_trig_type_sel](#bit27_trig_type_sel) | One of the trigger type (5 types) mapped with bit27. |
| 0x90 | [bit28_trig_type_sel](#bit28_trig_type_sel) | One of the trigger type (5 types) mapped with bit28. |
| 0x94 | [bit29_trig_type_sel](#bit29_trig_type_sel) | One of the trigger type (5 types) mapped with bit29. |
| 0x98 | [bit30_trig_type_sel](#bit30_trig_type_sel) | One of the trigger type (5 types) mapped with bit30. |
| 0x9C | [bit31_trig_type_sel](#bit31_trig_type_sel) | One of the trigger type (5 types) mapped with bit31. |
| 0xA0 | [debug_cfg](#debug_cfg) | Debug Configuration Register. |
| 0xA4 | [dug_sig_sel_cfg](#dug_sig_sel_cfg) | Select one of the input signals to debug. |
| 0xA8 | [sram](#sram) | 256X32bit SRAM. |

### 17.5.2 Detail Register Description

**pin0_pin2bit_sel** <a id="pin0_pin2bit_sel"></a><br>
Debug signal mapped with pin0~pin3 Configuration Register.

Offset Address: 0x00   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:3] | -  | reserved     | Reserved | - |
| [2:0]  | RW | pin2bit_sel  | Select one group of the debug bits mapped with the group of the pins. <br>000: bit0~bit3; <br>001: bit4~bit7; <br>... <br>111: bit28~bit31 | 0x0 |

**pin1_pin2bit_sel** <a id="pin1_pin2bit_sel"></a><br>
Debug signal mapped with pin4~pin7 Configuration Register.

Offset Address: 0x04   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:3] | -  | reserved     | Reserved | - |
| [2:0]  | RW | pin2bit_sel  | Select one group of the debug bits mapped with the group of the pins. <br>000: bit0~bit3; <br>001: bit4~bit7; <br>... <br>111: bit28~bit31 | 0x0 |

**pin2_pin2bit_sel** <a id="pin2_pin2bit_sel"></a><br>
Debug signal mapped with pin8~pin11 Configuration Register.

Offset Address: 0x08   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:3] | -  | reserved     | Reserved | - |
| [2:0]  | RW | pin2bit_sel  | Select one group of the debug bits mapped with the group of the pins. <br>000: bit0~bit3; <br>001: bit4~bit7; <br>... <br>111: bit28~bit31 | 0x0 |

**pin3_pin2bit_sel** <a id="pin3_pin2bit_sel"></a><br>
Debug signal mapped with pin12~pin15 Configuration Register.

Offset Address: 0x0C   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:3] | -  | reserved     | Reserved | - |
| [2:0]  | RW | pin2bit_sel  | Select one group of the debug bits mapped with the group of the pins. <br>000: bit0~bit3; <br>001: bit4~bit7; <br>... <br>111: bit28~bit31 | 0x0 |

**pin4_pin2bit_sel** <a id="pin4_pin2bit_sel"></a><br>
Debug signal mapped with pin16~pin19 Configuration Register.

Offset Address: 0x10   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:3] | -  | reserved     | Reserved | - |
| [2:0]  | RW | pin2bit_sel  | Select one group of the debug bits mapped with the group of the pins. <br>000: bit0~bit3; <br>001: bit4~bit7; <br>... <br>111: bit28~bit31 | 0x0 |

**pin5_pin2bit_sel** <a id="pin5_pin2bit_sel"></a><br>
Debug signal mapped with pin20~pin23 Configuration Register.

Offset Address: 0x14   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:3] | -  | reserved     | Reserved | - |
| [2:0]  | RW | pin2bit_sel  | Select one group of the debug bits mapped with the group of the pins. <br>000: bit0~bit3; <br>001: bit4~bit7; <br>... <br>111: bit28~bit31 | 0x0 |

**pin6_pin2bit_sel** <a id="pin6_pin2bit_sel"></a><br>
Debug signal mapped with pin24~pin27 Configuration Register.

Offset Address: 0x18   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:3] | -  | reserved     | Reserved | - |
| [2:0]  | RW | pin2bit_sel  | Select one group of the debug bits mapped with the group of the pins. <br>000: bit0~bit3; <br>001: bit4~bit7; <br>... <br>111: bit28~bit31 | 0x0 |

**pin7_pin2bit_sel** <a id="pin7_pin2bit_sel"></a><br>
Debug signal mapped with pin28~pin31 Configuration Register.

Offset Address: 0x1C   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:3] | -  | reserved     | Reserved | - |
| [2:0]  | RW | pin2bit_sel  | Select one group of the debug bits mapped with the group of the pins. <br>000: bit0~bit3; <br>001: bit4~bit7; <br>... <br>111: bit28~bit31 | 0x0 |

**bit0_trig_type_sel** <a id="bit0_trig_type_sel"></a><br>
One of the trigger type (5 types) mapped with bit0 Configuration Register.

Offset Address: 0x20   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:3] | -  | reserved     | Reserved | - |
| [2:0]  | RW | trig_type_sel | Select one of the trigger type (5 types) mapped with bit0. <br>000: don't care <br>001: posedge trigger <br>010: negedge trigger <br>011: high level trigger <br>100: low level trigger <br>Others: Reserved | 0x0 |

**bit1_trig_type_sel** <a id="bit1_trig_type_sel"></a><br>
One of the trigger type (5 types) mapped with bit1 Configuration Register.

Offset Address: 0x24   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:3] | -  | reserved     | Reserved | - |
| [2:0]  | RW | trig_type_sel | Select one of the trigger type (5 types) mapped with bit1. <br>000: don't care <br>001: posedge trigger <br>010: negedge trigger <br>011: high level trigger <br>100: low level trigger <br>Others: Reserved | 0x0 |

**bit2_trig_type_sel** <a id="bit2_trig_type_sel"></a><br>
One of the trigger type (5 types) mapped with bit2 Configuration Register.

Offset Address: 0x28   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:3] | -  | reserved     | Reserved | - |
| [2:0]  | RW | trig_type_sel | Select one of the trigger type (5 types) mapped with bit2. <br>000: don't care <br>001: posedge trigger <br>010: negedge trigger <br>011: high level trigger <br>100: low level trigger <br>Others: Reserved | 0x0 |

**bit3_trig_type_sel** <a id="bit3_trig_type_sel"></a><br>
One of the trigger type (5 types) mapped with bit3 Configuration Register.

Offset Address: 0x2C   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:3] | -  | reserved     | Reserved | - |
| [2:0]  | RW | trig_type_sel | Select one of the trigger type (5 types) mapped with bit3. <br>000: don't care <br>001: posedge trigger <br>010: negedge trigger <br>011: high level trigger <br>100: low level trigger <br>Others: Reserved | 0x0 |

**bit4_trig_type_sel** <a id="bit4_trig_type_sel"></a><br>
One of the trigger type (5 types) mapped with bit4 Configuration Register.

Offset Address: 0x30   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:3] | -  | reserved     | Reserved | - |
| [2:0]  | RW | trig_type_sel | Select one of the trigger type (5 types) mapped with bit4. <br>000: don't care <br>001: posedge trigger <br>010: negedge trigger <br>011: high level trigger <br>100: low level trigger <br>Others: Reserved | 0x0 |

**bit5_trig_type_sel** <a id="bit5_trig_type_sel"></a><br>
One of the trigger type (5 types) mapped with bit5 Configuration Register.

Offset Address: 0x34   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:3] | -  | reserved     | Reserved | - |
| [2:0]  | RW | trig_type_sel | Select one of the trigger type (5 types) mapped with bit5. <br>000: don't care <br>001: posedge trigger <br>010: negedge trigger <br>011: high level trigger <br>100: low level trigger <br>Others: Reserved | 0x0 |

**bit6_trig_type_sel** <a id="bit6_trig_type_sel"></a><br>
One of the trigger type (5 types) mapped with bit6 Configuration Register.

Offset Address: 0x38   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:3] | -  | reserved     | Reserved | - |
| [2:0]  | RW | trig_type_sel | Select one of the trigger type (5 types) mapped with bit6. <br>000: don't care <br>001: posedge trigger <br>010: negedge trigger <br>011: high level trigger <br>100: low level trigger <br>Others: Reserved | 0x0 |

**bit7_trig_type_sel** <a id="bit7_trig_type_sel"></a><br>
One of the trigger type (5 types) mapped with bit7 Configuration Register.

Offset Address: 0x3C   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:3] | -  | reserved     | Reserved | - |
| [2:0]  | RW | trig_type_sel | Select one of the trigger type (5 types) mapped with bit7. <br>000: don't care <br>001: posedge trigger <br>010: negedge trigger <br>011: high level trigger <br>100: low level trigger <br>Others: Reserved | 0x0 |

**bit8_trig_type_sel** <a id="bit8_trig_type_sel"></a><br>
One of the trigger type (5 types) mapped with bit8 Configuration Register.

Offset Address: 0x40   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:3] | -  | reserved     | Reserved | - |
| [2:0]  | RW | trig_type_sel | Select one of the trigger type (5 types) mapped with bit8. <br>000: don't care <br>001: posedge trigger <br>010: negedge trigger <br>011: high level trigger <br>100: low level trigger <br>Others: Reserved | 0x0 |

**bit9_trig_type_sel** <a id="bit9_trig_type_sel"></a><br>
One of the trigger type (5 types) mapped with bit9 Configuration Register.

Offset Address: 0x44   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:3] | -  | reserved     | Reserved | - |
| [2:0]  | RW | trig_type_sel | Select one of the trigger type (5 types) mapped with bit9. <br>000: don't care <br>001: posedge trigger <br>010: negedge trigger <br>011: high level trigger <br>100: low level trigger <br>Others: Reserved | 0x0 |

**bit10_trig_type_sel** <a id="bit10_trig_type_sel"></a><br>
One of the trigger type (5 types) mapped with bit10 Configuration Register.

Offset Address: 0x48   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:3] | -  | reserved     | Reserved | - |
| [2:0]  | RW | trig_type_sel | Select one of the trigger type (5 types) mapped with bit10. <br>000: don't care <br>001: posedge trigger <br>010: negedge trigger <br>011: high level trigger <br>100: low level trigger <br>Others: Reserved | 0x0 |

**bit11_trig_type_sel** <a id="bit11_trig_type_sel"></a><br>
One of the trigger type (5 types) mapped with bit11 Configuration Register.

Offset Address: 0x4C   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:3] | -  | reserved     | Reserved | - |
| [2:0]  | RW | trig_type_sel | Select one of the trigger type (5 types) mapped with bit12. <br>000: don't care <br>001: posedge trigger <br>010: negedge trigger <br>011: high level trigger <br>100: low level trigger <br>Others: Reserved | 0x0 |

**bit12_trig_type_sel** <a id="bit12_trig_type_sel"></a><br>
One of the trigger type (5 types) mapped with bit12 Configuration Register.

Offset Address: 0x50   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:3] | -  | reserved     | Reserved | - |
| [2:0]  | RW | trig_type_sel | Select one of the trigger type (5 types) mapped with bit12. <br>000: don't care <br>001: posedge trigger <br>010: negedge trigger <br>011: high level trigger <br>100: low level trigger <br>Others: Reserved | 0x0 |

**bit13_trig_type_sel** <a id="bit13_trig_type_sel"></a><br>
One of the trigger type (5 types) mapped with bit13 Configuration Register.

Offset Address: 0x54   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:3] | -  | reserved     | Reserved | - |
| [2:0]  | RW | trig_type_sel | Select one of the trigger type (5 types) mapped with bit13. <br>000: don't care <br>001: posedge trigger <br>010: negedge trigger <br>011: high level trigger <br>100: low level trigger <br>Others: Reserved | 0x0 |

**bit14_trig_type_sel** <a id="bit14_trig_type_sel"></a><br>
One of the trigger type (5 types) mapped with bit14 Configuration Register.

Offset Address: 0x58   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:3] | -  | reserved     | Reserved | - |
| [2:0]  | RW | trig_type_sel | Select one of the trigger type (5 types) mapped with bit14. <br>000: don't care <br>001: posedge trigger <br>010: negedge trigger <br>011: high level trigger <br>100: low level trigger <br>Others: Reserved | 0x0 |

**bit15_trig_type_sel** <a id="bit15_trig_type_sel"></a><br>
One of the trigger type (5 types) mapped with bit15 Configuration Register.

Offset Address: 0x5C   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:3] | -  | reserved     | Reserved | - |
| [2:0]  | RW | trig_type_sel | Select one of the trigger type (5 types) mapped with bit15. <br>000: don't care <br>001: posedge trigger <br>010: negedge trigger <br>011: high level trigger <br>100: low level trigger <br>Others: Reserved | 0x0 |

**bit16_trig_type_sel** <a id="bit16_trig_type_sel"></a><br>
One of the trigger type (5 types) mapped with bit16 Configuration Register.

Offset Address: 0x60   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:3] | -  | reserved     | Reserved | - |
| [2:0]  | RW | trig_type_sel | Select one of the trigger type (5 types) mapped with bit16. <br>000: don't care <br>001: posedge trigger <br>010: negedge trigger <br>011: high level trigger <br>100: low level trigger <br>Others: Reserved | 0x0 |

**bit17_trig_type_sel** <a id="bit17_trig_type_sel"></a><br>
One of the trigger type (5 types) mapped with bit17 Configuration Register.

Offset Address: 0x64   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:3] | -  | reserved     | Reserved | - |
| [2:0]  | RW | trig_type_sel | Select one of the trigger type (5 types) mapped with bit17. <br>000: don't care <br>001: posedge trigger <br>010: negedge trigger <br>011: high level trigger <br>100: low level trigger <br>Others: Reserved | 0x0 |

**bit18_trig_type_sel** <a id="bit18_trig_type_sel"></a><br>
One of the trigger type (5 types) mapped with bit18 Configuration Register.

Offset Address: 0x68   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:3] | -  | reserved     | Reserved | - |
| [2:0]  | RW | trig_type_sel | Select one of the trigger type (5 types) mapped with bit18. <br>000: don't care <br>001: posedge trigger <br>010: negedge trigger <br>011: high level trigger <br>100: low level trigger <br>Others: Reserved | 0x0 |

**bit19_trig_type_sel** <a id="bit19_trig_type_sel"></a><br>
One of the trigger type (5 types) mapped with bit19 Configuration Register.

Offset Address: 0x6C   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:3] | -  | reserved     | Reserved | - |
| [2:0]  | RW | trig_type_sel | Select one of the trigger type (5 types) mapped with bit19. <br>000: don't care <br>001: posedge trigger <br>010: negedge trigger <br>011: high level trigger <br>100: low level trigger <br>Others: Reserved | 0x0 |

**bit20_trig_type_sel** <a id="bit20_trig_type_sel"></a><br>
One of the trigger type (5 types) mapped with bit20 Configuration Register.

Offset Address: 0x70   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:3] | -  | reserved     | Reserved | - |
| [2:0]  | RW | trig_type_sel | Select one of the trigger type (5 types) mapped with bit20. <br>000: don't care <br>001: posedge trigger <br>010: negedge trigger <br>011: high level trigger <br>100: low level trigger <br>Others: Reserved | 0x0 |

**bit21_trig_type_sel** <a id="bit21_trig_type_sel"></a><br>
One of the trigger type (5 types) mapped with bit21 Configuration Register.

Offset Address: 0x74   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:3] | -  | reserved     | Reserved | - |
| [2:0]  | RW | trig_type_sel | Select one of the trigger type (5 types) mapped with bit21. <br>000: don't care <br>001: posedge trigger <br>010: negedge trigger <br>011: high level trigger <br>100: low level trigger <br>Others: Reserved | 0x0 |

**bit22_trig_type_sel** <a id="bit22_trig_type_sel"></a><br>
One of the trigger type (5 types) mapped with bit22 Configuration Register.

Offset Address: 0x78   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:3] | -  | reserved     | Reserved | - |
| [2:0]  | RW | trig_type_sel | Select one of the trigger type (5 types) mapped with bit22. <br>000: don't care <br>001: posedge trigger <br>010: negedge trigger <br>011: high level trigger <br>100: low level trigger <br>Others: Reserved | 0x0 |

**bit23_trig_type_sel** <a id="bit23_trig_type_sel"></a><br>
One of the trigger type (5 types) mapped with bit23 Configuration Register.

Offset Address: 0x7C   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:3] | -  | reserved     | Reserved | - |
| [2:0]  | RW | trig_type_sel | Select one of the trigger type (5 types) mapped with bit23. <br>000: don't care <br>001: posedge trigger <br>010: negedge trigger <br>011: high level trigger <br>100: low level trigger <br>Others: Reserved | 0x0 |

**bit24_trig_type_sel** <a id="bit24_trig_type_sel"></a><br>
One of the trigger type (5 types) mapped with bit24 Configuration Register.

Offset Address: 0x80   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:3] | -  | reserved     | Reserved | - |
| [2:0]  | RW | trig_type_sel | Select one of the trigger type (5 types) mapped with bit24. <br>000: don't care <br>001: posedge trigger <br>010: negedge trigger <br>011: high level trigger <br>100: low level trigger <br>Others: Reserved | 0x0 |

**bit25_trig_type_sel** <a id="bit25_trig_type_sel"></a><br>
One of the trigger type (5 types) mapped with bit25 Configuration Register.

Offset Address: 0x84   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:3] | -  | reserved     | Reserved | - |
| [2:0]  | RW | trig_type_sel | Select one of the trigger type (5 types) mapped with bit25. <br>000: don't care <br>001: posedge trigger <br>010: negedge trigger <br>011: high level trigger <br>100: low level trigger <br>Others: Reserved | 0x0 |

**bit26_trig_type_sel** <a id="bit26_trig_type_sel"></a><br>
One of the trigger type (5 types) mapped with bit26 Configuration Register.

Offset Address: 0x88   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:3] | -  | reserved     | Reserved | - |
| [2:0]  | RW | trig_type_sel | Select one of the trigger type (5 types) mapped with bit26. <br>000: don't care <br>001: posedge trigger <br>010: negedge trigger <br>011: high level trigger <br>100: low level trigger <br>Others: Reserved | 0x0 |

**bit27_trig_type_sel** <a id="bit27_trig_type_sel"></a><br>
One of the trigger type (5 types) mapped with bit27 Configuration Register.

Offset Address: 0x8C   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:3] | -  | reserved     | Reserved | - |
| [2:0]  | RW | trig_type_sel | Select one of the trigger type (5 types) mapped with bit27. <br>000: don't care <br>001: posedge trigger <br>010: negedge trigger <br>011: high level trigger <br>100: low level trigger <br>Others: Reserved | 0x0 |

**bit28_trig_type_sel** <a id="bit28_trig_type_sel"></a><br>
One of the trigger type (5 types) mapped with bit28 Configuration Register.

Offset Address: 0x90   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:3] | -  | reserved     | Reserved | - |
| [2:0]  | RW | trig_type_sel | Select one of the trigger type (5 types) mapped with bit28. <br>000: don't care <br>001: posedge trigger <br>010: negedge trigger <br>011: high level trigger <br>100: low level trigger <br>Others: Reserved | 0x0 |

**bit29_trig_type_sel** <a id="bit29_trig_type_sel"></a><br>
One of the trigger type (5 types) mapped with bit29 Configuration Register.

Offset Address: 0x94   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:3] | -  | reserved     | Reserved | - |
| [2:0]  | RW | trig_type_sel | Select one of the trigger type (5 types) mapped with bit29. <br>000: don't care <br>001: posedge trigger <br>010: negedge trigger <br>011: high level trigger <br>100: low level trigger <br>Others: Reserved | 0x0 |

**bit30_trig_type_sel** <a id="bit30_trig_type_sel"></a><br>
One of the trigger type (5 types) mapped with bit30 Configuration Register.

Offset Address: 0x98   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:3] | -  | reserved     | Reserved | - |
| [2:0]  | RW | trig_type_sel | Select one of the trigger type (5 types) mapped with bit30. <br>000: don't care <br>001: posedge trigger <br>010: negedge trigger <br>011: high level trigger <br>100: low level trigger <br>Others: Reserved | 0x0 |

**bit31_trig_type_sel** <a id="bit31_trig_type_sel"></a><br>
One of the trigger type (5 types) mapped with bit31 Configuration Register.

Offset Address: 0x9C   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:3] | -  | reserved     | Reserved | - |
| [2:0]  | RW | trig_type_sel | Select one of the trigger type (5 types) mapped with bit31. <br>000: don't care <br>001: posedge trigger <br>010: negedge trigger <br>011: high level trigger <br>100: low level trigger <br>Others: Reserved | 0x0 |

**debug_cfg** <a id="debug_cfg"></a><br>
Debug Configuration Register.

Offset Address: 0xA0   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:3] | -  | reserved | Reserved | - |
| [2]  | RW | triger_sel | Select trigger mode of and/or. <br>1: trigger with condition of and logic <br>0: trigger with condition of or logic(not support) | 0x0 |
| [1]  | RW | mode_sel | the mode of observing debug signal. <br>0: via pin <br>1: output to CPU or SPI2AXI via sram | 0x0 |
| [0]  | RW | debug_en | Debug enable,active high. | 0x0 |

**dug_sig_sel_cfg** <a id="dug_sig_sel_cfg"></a><br>
Select one of the input signals to debug.

Offset Address: 0xA4   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:4] | -  | reserved | Reserved | - |
| [3:0]  | RW | sig_sel | Select one of the all input signals to debug. <br>0000: dug_sgl_i[0] <br>0001: dug_sgl_i[1] <br>... <br>0111: dug_sgl_i[7] <br>1000: dug_sgl_i[8] | 0x0 |

**sram** <a id="sram"></a><br>
256X32bit SRAM.

Offset Address: 0xA8   Total Reset Value: -

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:0] | -  | reserved | Reserved | - |

## 17.6 Interface Descriptions

IO pads of HDI are listed in the following table.

**Table 17-2** HDI interface description

|Module Pin     | Direction | Pad Name          |
|:-:            | :-:       | :-                |
|debug_signal[0]|  O  | PAD_IO_3          |
|debug_signal[1]|  O  | PAD_IO_4          |
|debug_signal[2]|  O  | PAD_IO_5          |
|debug_signal[3]|  O  | PAD_IO_6          |
|debug_signal[4]|  O  | PAD_IO_19         |
|debug_signal[5]|  O  | PAD_IO_20         |
|debug_signal[6]|  O  | PAD_IO_21         |
|debug_signal[7]|  O  | PAD_IO_22         |
|debug_signal[8]|  O  | PAD_IO_23         |
|debug_signal[9]|  O  | PAD_IO_24         |
|debug_signal[10]| O  | PAD_IO_25         |
|debug_signal[11]| O  | PAD_IO_31         |
|debug_signal[12]| O  | PAD_IO_32         |
|debug_signal[13]| O  | PAD_IO_33         |
|debug_signal[14]| O  | PAD_IO_34         |
|debug_signal[15]| O  | PAD_IO_35         |
|debug_signal[16]| O  | PAD_IO_36         |
|debug_signal[17]| O  | PAD_IO_37         |
|debug_signal[18]| O  | PAD_IO_40         |
|debug_signal[19]| O  | PAD_IO_41         |
|debug_signal[20]| O  | PAD_IO_42         |
|debug_signal[21]| O  | PAD_IO_43         |
|debug_signal[22]| O  | PAD_IO_46         |
|debug_signal[23]| O  | PAD_IO_47         |
|debug_signal[24]| O  | PAD_IO_50         |
|debug_signal[25]| O  | PAD_IO_51         |
|debug_signal[26]| O  | PAD_IO_52         |
|debug_signal[27]| O  | PAD_IO_54         |
|debug_signal[28]| O  | PAD_IO_55         |
|debug_signal[29]| O  | PAD_IO_56         |
|debug_signal[30]| O  | PAD_IO_57         |
|debug_signal[31]| O  | PAD_IO_58         |

## 17.7 Application Notes

&#8195; &#8195;The sections describe how to debug the SoC internal signals using the HDI. There are two debug applications, Pin Debug and CPU Debug.

The mapping relationship between 9 groups of signals and 9 subsystems is as follows.

**Table 17-3** mapping relationship

|signal      | subsystem    |
|:-:         | :-:          |
|dug_sgl_i[0]| sys_ctrl     |
|dug_sgl_i[1]| ddr_controller |
|dug_sgl_i[2]| lo_sys    |
|dug_sgl_i[3]| disp_sys  |
|dug_sgl_i[4]| hi_sys    |
|dug_sgl_i[5]| shrm_sys  |
|dug_sgl_i[6]| dpu_sys   |
|dug_sgl_i[7]| kpu_sys   |
|dug_sgl_i[8]| isp_sys   |

**Table 17-4** sys_ctrl bits description

|bits    |   signal    |
|:-:     | :-:         |
|[3:0]   | pll_test_clk |
|[4]     | pll3_lock_o  |
|[5]     | pll2_lock_o  |
|[6]     | pll1_lock_o  |
|[7]     | pll0_lock_o  |
|[8]     | pll_boot_resetN_o |
|[10:9]  | pll3_fsm_stat   |
|[12:11] | pll2_fsm_stat   |
|[14:13] | pll1_fsm_stat   |
|[16:15] | pll0_fsm_stat   |
|[20:17] | soc_ctl_fsm_o   |
|[21]    | offchip_rst_sync_24m |
|[31:22] | Reserved |

**Table 17-5** ddr_controller bits description

|bits    |   signal    |
|:-:     | :-:         |
|[6:0]   | lpr_crdit_cnt |
|[17:13] | hpr_credit_cnt |
|[20:14] | wr_credit_cnt  |
|[31:21] | Reserved  |

**Table 17-6** lo_sys bits description

|bits    |   signal    |
|:-:     | :-:         |
|[0]     | DI        |
|[1]     | DI_NEW    |
|[2]     | CI_NEW    |
|[3]     | DO        |
|[4]     | 1'b0      |
|[11:5]  | REG_DiFCnt[6:0] |
|[12]    | REG_DiFFull   |
|[13]    | REG_DiF_pop   |
|[14]    | get_vld   |
|[15]    | now_rd    |
|[22:16] | REG_DoFCnt[6:0] |
|[24:23] | get_ecc[1:0] |
|[25]    | fifo_pop |
|[26]    | REG_DoF_push |
|[27]    | now_wr |
|[29:28] | do_state[1:0] |
|[31:30] | di_state[1:0] |

**Table 17-7** disp_sys bits description

|bits    |   signal    |
|:-:     | :-:         |
|[7:0]   | debug_out_gpu |
|[31:8]  | Reserved  |

**Table 17-8** hi_sys bits description(debug_bus0)

|bits    |   signal    |
|:-:     | :-:         |
|[0]     | otg1_utmi_clk |
|[1]     | otg1_IDDIG0   |
|[2]     | otg1_SUSPENDM0|
|[4:3]   | otg1_OPMODE0  |
|[5]     | otg1_TERMSEL0 |
|[7:6]   | otg1_XCVRSEL0 |
|[15:8]  | otg1_DATAIN0  |
|[16]    | otg1_TXVALID0 |
|[17]    | otg0_utmi_clk |
|[18]    | otg0_IDDIG0   |
|[19]    | otg0_SUSPENDM0|
|[21:20] | otg0_OPMODE0  |
|[22]    | otg0_TERMSEL0 |
|[24:23] | otg0_XCVRSEL0 |
|[31:25] | otg0_DATAIN0[6:0]|

**Table 17-9** hi_sys bits description(debug_bus1)

|bits    |   signal    |
|:-:     | :-:         |
|[0]     | ahb1m7s_hwrite |
|[2:1]   | ahb1m7s_htrans |
|[3]     | ahb1m7s_hready_resp_s7 |
|[4]     | ahb1m7s_hready_resp_s6 |
|[5]     | ahb1m7s_hready_resp_s5 |
|[6]     | ahb1m7s_hready_resp_s4 |
|[7]     | ahb1m7s_hready_resp_s3 |
|[8]     | ahb1m7s_hready_resp_s2 |
|[9]     | ahb1m7s_hready_resp_s1 |
|[10]    | ahb1m7s_hsel_s7 |
|[11]    | ahb1m7s_hsel_s6 |
|[12]    | ahb1m7s_hsel_s5 |
|[13]    | ahb1m7s_hsel_s4 |
|[14]    | ahb1m7s_hsel_s3 |
|[15]    | ahb1m7s_hsel_s2 |
|[16]    | ahb1m7s_hsel_s1 |
|[17]    | eh2h_mhready    |
|[18]    | eh2h_mhwrite    |
|[20:19] | eh2h_mhtrans    |
|[21]    | ahb1m2s_hready_resp_s1 |
|[22]    | hready_resp_m1 |
|[23]    | ahb1m2s_hready_resp_s2 |
|[24]    | ahb1m2s_hready_resp_s1 |
|[25]    | ahb1m2s_hwrite |
|[27:26] | ahb1m2s_htrans |
|[28]    | hwrite_m1  |
|[30:29] | htrans_m1  |

**Table 17-10** hi_sys bits description(debug_bus2)

|bits    |   signal    |
|:-:     | :-:         |
|[0]     | rready_s1 |
|[1]     | rlast_s1 |
|[2]     | rvalid_s1 |
|[3]     | arready_s1 |
|[4]     | arvalid_s1 |
|[5]     | bready_s1 |
|[6]     | bvalid_s1 |
|[7]     | wlast_s1 |
|[8]     | wready_s1 |
|[9]     | wvalid_s1 |
|[10]    | awready_s1 |
|[11]    | awvalid_s1 |
|[12]    | rready_m2 |
|[13]    | rlast_m2|
|[14]    | rvalid_m2 |
|[15]    | arready_m2 |
|[16]    | arvalid_m2 |
|[17]    | bready_m2  |
|[18]    | bvalid_m2  |
|[19]    | wlast_m2 |
|[20]    | wready_m2 |
|[21]    | wvalid_m2 |
|[22]    | awready_m2 |
|[23]    | awvalid_m2 |
|[24]    | rready_m1 |
|[25]    | rlast_m1 |
|[26]    | rvalid_m1 |
|[27]    | arready_m1 |
|[28]    | arvalid_m1 |
|[29]    | bready_m1 |
|[30]    | bvalid_m1 |
|[31]    | wlast_m1 |

**Table 17-11** hi_sys bits description(debug_bus3)

|bits    |   signal    |
|:-:     | :-:         |
|[0]     | rready_s2 |
|[1]     | rlast_s2 |
|[2]     | rvalid_s2 |
|[3]     | arready_s2 |
|[4]     | arvalid_s2 |
|[5]     | bready_s2 |
|[6]     | bvalid_s2 |
|[7]     | wlast_s2 |
|[8]     | wready_s2 |
|[9]     | wvalid_s2 |
|[10]    | awready_s2 |
|[11]    | awvalid_s2 |
|[12]    | rready_m4 |
|[13]    | rlast_m4|
|[14]    | rvalid_m4 |
|[15]    | arready_m4 |
|[16]    | arvalid_m4 |
|[17]    | bready_m4  |
|[18]    | bvalid_m4  |
|[19]    | wlast_m4 |
|[20]    | wready_m4 |
|[21]    | wvalid_m4 |
|[22]    | awready_m4 |
|[23]    | awvalid_m4 |
|[24]    | rready_m3 |
|[25]    | rlast_m3 |
|[26]    | rvalid_m3 |
|[27]    | arready_m3 |
|[28]    | arvalid_m3 |
|[29]    | bready_m3 |
|[30]    | bvalid_m3 |
|[31]    | wlast_m3 |

**Table 17-12** hi_sys bits description(debug_bus4)

|bits    |   signal    |
|:-:     | :-:         |
|[0]     | hready_usb_ahb2 |
|[1]     | hmastlock_usb_ahb2 |
|[2]     | hwrite_usb_ahb2 |
|[4:3]   | htrans_usb_ahb2 |
|[5]     | hsel_usb_ahb2 |
|[6]     | hwrite_l2 |
|[8:7]   | htrans_l2 |
|[9]     | hgrant_usbm2 |
|[10]    | otg1_m_hbusreq |
|[11]    | hwrite_l1 |
|[13:12] | htrans_l1 |
|[14]    | hgrant_usbm1 |
|[15]    | otg0_m_hbusreq |

**Table 17-13** hi_sys bits description(debug_bus5)

|bits    |   signal    |
|:-:     | :-:         |
|[0]     | rready_ssi0 |
|[1]     | rlast_ssi0 |
|[2]     | rvalid_ssi0 |
|[3]     | arready_ssi0 |
|[4]     | arvalid_ssi0 |
|[5]     | bready_ssi0 |
|[6]     | bvalid_ssi0 |
|[7]     | wlast_ssi0 |
|[8]     | wready_ssi0 |
|[9]     | wvalid_ssi0 |
|[10]    | awready_ssi0 |
|[11]    | awvalid_ssi0 |
|[12]    | hready_resp_usb |
|[13]    | hwrite_usb |
|[14]    | htrans_usb |
|[15]    | hready_resp_usb_ahb2 |
|[16]    | rready_usb |
|[17]    | rlast_usb  |
|[18]    | rvalid_usb |
|[19]    | arready_usb |
|[20]    | arvalid_usb |
|[21]    | bready_usb |
|[22]    | bvalid_usb |
|[23]    | wlast_usb |
|[24]    | wready_usb |
|[25]    | wvalid_usb |
|[26]    | awready_usb |
|[27]    | awvalid_usb |

**Table 17-14** shrm_sys bits description

|bits    |   signal    |
|:-:     | :-:         |
|[0]     | peri_dev_data_req_vec[20] |
|[1]     | peri_dev_ch_ack_vec[20]   |
|[2]     | peri_dev_ch_ack_vec[21]   |
|[3]     | peri_dev_ch_ack_vec[21]   |
|[4]     | peri_dev_data_req_vec[30] |
|[5]     | peri_dev_ch_ack_vec[30]   |
|[6]     | peri_dev_data_req_vec[22] |
|[7]     | peri_dev_ch_ack_vec[22]   |
|[8]     | peri_dev_data_req_vec[23] |
|[9]     | peri_dev_ch_ack_vec[23]   |
|[10]    | peri_dev_data_req_vec[31] |
|[11]    | peri_dev_ch_ack_vec[31]   |
|[12]    | decomp_clk_en_reg         |
|[13]    | kpu_clk_en_reg;           |
|[14]    | shrm_axis_clk_en_reg      |
|[15]    | decomp_read_req           |
|[16]    | decomp_read_ack           |
|[17]    | decomp_write_req          |
|[18]    | decomp_write_ack          |
|[19]    | axi0_awvalid              |
|[20]    | axi0_awready              |
|[21]    | axi0_wvalid               |
|[22]    | axi0_wready               |
|[23]    | decomp_rbuf0_full         |
|[24]    | decomp_rbuf1_full         |
|[25]    | gzip_state[0]             |
|[26]    | gzip_state[1]             |
|[27]    | gzip_state[2]             |
|[28]    | gzip_state[3]             |
|[29]    | ch1_lli_state[0]          |
|[30]    | ch1_lli_state[1]          |
|[31]    | ch1_lli_state[2]          |

**Table 17-15** dpu_sys bits description (gb_dpu_debug_sel == 2'b0 (LCN & QLT))

|bits    |   signal    |
|:-:     | :-:         |
|[0]     | dbg_tmpl_2_top_transfer |
|[1]     | dbg_top_2_cnt_transfer  |
|[2]     | dbg_qlt_2_tx_transfer |
|[15:3]  | 13'b0 |
|[16]     | dbg_trans_2_win_transfer |
|[17]     | dbg_lcn_2_sad_transfer  |
|[31:18]  | 14'b0 |

**Table 17-16** dpu_sys bits description (gb_dpu_debug_sel == 2'b1 (SAD))

|bits    |   signal    |
|:-:     | :-:         |
|[0]     | w_debug_sad_pe_psum_ready |
|[1]     | w_debug_ref_buf_calc_pp_flag |
|[2]     | w_debug_ref_buf_init_pp_flag |
|[3]     | w_debug_ref_fetch_busy |
|[14:4]  | w_debug_obj_y |
|[25:15] | w_debug_obj_x |
|[26]    | w_debug_obj_fetch_busy  |
|[27]    | w_debug_obj_calc_para_busy |
|[28]    | w_debug_sha_ram_data_enough |
|[29]    | w_debug_obj_ram_data_enough  |
|[30]    | w_debug_ref_ram_data_enough  |
|[31]    | w_debug_fine_flag  |

**Table 17-17** dpu_sys bits description (gb_dpu_debug_sel == 2'b2 (Post))

|bits    |   signal    |
|:-:     | :-:         |
|[0]     | i_data_valid |
|[1]     | o_data_ready |
|[2]     | o_ppeak_we  |
|[3]     | o_ppeak_ce |
|[6:4]   | o_ppeak_addr[2:0] |
|[25:15] | w_debug_obj_x |
|[7]    | o_pre_row_ppeak_we |
|[8]    | o_pre_row_ppeak_ce |
|[11:9] | o_pre_row_ppeak_addr[2:0] |
|[12]    | o_pnum_we  |
|[13]    | o_pnum_ce  |
|[16:14] | o_pnum_addr[2:0] |
|[17]     | o_plabel_we |
|[18]     | o_plabel_ce |
|[21:19]  | o_plabel_addr[2:0] |
|[25:23]  | o_pre_mask_waddr[2:0] |
|[26]    | i_disp_valid |
|[27]    | o_disp_ready |
|[28]    | i_premask_re |
|[31:29] | i_premask_raddr[2:0] |

**Table 17-18** dpu_sys bits description (gb_dpu_debug_sel == 2'b3 (Align))

|bits    |   signal    |
|:-:     | :-:         |
|[0]     | gb_align_flag_align  |
|[1]     | gb_align_flag_median |
|[2]     | gb_align_flag_upscale |
|[3]     | gb_align_flag_depth_disp |
|[4]     | gb_align_flag_msk_disp |
|[6:5]   | align_st |
|[9:7]   | align_ld_st |
|[17:10] | align_alu_c_blk_idx |
|[18]    | align_buf2align_out_rdy |
|[19]    | align_buf2align_out_ack |
|[20]    | align_alu_sram_dst_wreq  |
|[21]    | align_alu_sram_dst_wack |
|[22]    | align_m2_sram_dst_rreq |
|[23]    | align_m2_sram_dst_rack |
|[24]    | align_m2_out_rdy |
|[25]    | align_m2_out_ack |
|[26]    | align_depth_out_vld |
|[27]    | align_depth_out_ack |
|[28]    | align_resize_out_rdy |
|[29]    | align_resize_out_ack |
|[30]    | o_p3_host2biu_wvalid |
|[31]    | i_p3_biu2host_wready |

**Table 17-19** kpu_sys bits description

|bits    |   signal    |
|:-:     | :-:         |
|[7:0]   | w_tcu_debug_bus  |
|[11:8]  | dm_inst_working_cnt[3:0] |
|[15:12] | pu_inst_working_cnt[3:0] |
|[17:16] | pdp_rd_st |
|[19:18] | pdp_if_l1_fill_en |
|[22:20] | pdp_wr_st  |
|[23]    | 1'b0 |
|[27:24] | w_debug_bus_load |
|[31:28] | w_debug_bus_store |

**Table 17-20** isp_sys bits description

|bits    |   signal    |
|:-:     | :-:         |
|[1:0]   | csi0_discard_state  |
|[3:2]   | csi1_discard_state |
|[5:4]   | csi2_discard_state|
|[6]  | sony_full_0 |
|[9:7] | sony_line_sta_0 |
|[11:10] | ipi_id_csi0 |
|[14:12] | sony_pix_sta_0 |
|[15] | flash_tri1_sta |
|[16] | flash_tri0_sta |
|[19:17] | sony_line_sta_334 |
|[22:20] | sony_pix_sta_334 |
|[23]   | ipi_vsync_csi0_final  |
|[24]   | ipi_hsync_csi0_final  |
|[25]   | ipi_pixen_csi0_final |
|[26]   | ipi_vsync_csi1_final |
|[27]   | ipi_hsync_csi1_final |
|[28]   | ipi_pixen_csi1_final |
|[29]   | ipi_vsync_csi2_final |
|[30]   | ipi_hsync_csi2_final |
|[31]   | ipi_pixen_csi2_final |

### 17.7.1 Pin Debug

Step 1: Initialise - Reset the preset and hs_rstn signal.

Step 2: Configure: <br>1. Select one of the input debug signals according to congigure the Register [dug_sig_sel_cfg](#dug_sig_sel_cfg) bit[3:0] <br>2. Configure the register [debug_cfg](#debug_cfg) bit[1] to 0 <br>3. Select the output bits mappped with the Pins according to congigure the Register pini_pin2bit_sel(i=0,1,...,7) [0x00 ~ 0x1C](2:0)

Step 3: Start debug: Configure the register [debug_cfg](#debug_cfg) bit[0] to 1

### 17.7.2 CPU Debug

Step 1: Initialise - Reset the preset and hs_rstn signal.

Step 2: Configure: <br>(1) Select one of the input debug signals according to congigure the Register [dug_sig_sel_cfg](#dug_sig_sel_cfg) bit[3:0] <br>(2) Configure the register [debug_cfg](#debug_cfg) bit[1] to 1 <br>(3) Configure the register [debug_cfg](#debug_cfg) bit[2] to 1 <br>(4) Select the trigger type mappped with the bit according to congigure the Register bitj_trig_type_sel (j=0,1,2,...,30,31) [0x20 ~ 0x9C](2:0)

Step 3: Start debug: Configure the register [debug_cfg](#debug_cfg) bit[0] to 1

Step 4: Read the debug signal from SRAM via APB to CPU.
