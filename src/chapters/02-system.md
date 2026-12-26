# 2 System

## 2.1 Reset

### 2.1.1 overview

&#8195; &#8195; Reset management module (RMU) is responable for power on reset deglitch, manage wdt reset，chip soft reset and generate sub-module reset.

- Deglitch power on reset. Reset glitch length less than 8ms will be filtered. Genertate soc reset soc_core_resetn.
- Manage two watchdog reset and generate soc reset soc_core_resetn.
- Manage software soc reset para_soc_rst and generate soc reset soc_core_resetn.
- Manage sub-module software reset request para_xxx_reset_req and generate sub-module reset xxx_rstn_o
- Manage sub-module reset from power ctrl and generate sub-module reset xxx_rstn_o.

### 2.1.2 block diagram

[Figure 2-1-1](#Figure_2-1-1) reset block diagram

<div align=center>
<a id=Figure_2-1-1></a>

![](./pictures/others/reset-diagram.png)

</div>

&#8195; &#8195; There are four chip level reset source:

- RESET: reset from IO
- wdt0_soc_reset from watch-dog0
- wdt1_soc_reset from watch-dog1
- software configured reset para_soc_rst through apb bus.

&#8195; &#8195; rst_gen_core is responable for sub-module reset generation. There are three sub-module reset source:

- software configured reset para_xxx_reset_req through apb bus.
- reset request soc_boot_mod_rst_req and reset level signal soc_core_resetn from sys_ctl_boot
- pwrctl_xxx_sys_rstn from power control module sys_ctl_pwr.

### 2.1.3 Function description

#### 2.1.3.1 deglitch

&#8195; &#8195; The instability of reset from offchip will affect correct function of soc chip. Glitch of reset must be removed. Deglitch module is responsible for reset deglitch. The 24M OSC clock and internal counter is used during this process. Glitch length less than 8ms will be removed.

#### 2.1.3.2 Apb

&#8195; &#8195; CPU can configure reset module through apb interface.

#### 2.1.3.3 rst_gen_core

&#8195; &#8195; rst_gen_core is responsible for sub-module reset generation.

#### 2.1.3.4 reset for DDRC

During reset process clock must be stable. Reset sequence must be met:

- After soc power up apb reset will be deasserted at first automatically. DDRC core and AXI clock domains remain at reset status.
- Software need to check register MCTL_LPI_STAT.ddrc_init to get whether apb reset is removed. When MCTL_LPI_STAT.ddrc_init=1, apb reset is removed. Then software begin to configure DDRC.
- When configuration of DDRC is finished, configure MCTL_PWR_LPI_CTL.mctl_ddrc_init_done to 1.
- DDRC core and AXI clock domains reset deassert automatically.
- Software begin to configure DDR PHY. When configuration of DDR PHY is finished, set MCTL_LPI_STAT.mctl_dfi_init_done to 1.

#### 2.1.3.5 reset for USB

&#8195; &#8195; AHB clock domain reset must deassert after deassertion of USB phy reset. Default value of USB_RST_TIM is reasonable and it's better dont modify the default value.

### 2.1.4 Register summary

global reset base_addr: refer to [global reset base adress](#boot_base)

 Table 2-2-1 global reset

| Offset | Register | Description |
| - | - | - |
|0x60|[SOC_GLB_RST](#SOC_GLB_RST)|SOC global reset control|

module reset base_addr: refer to [RMU base adress](#rmu_base)

Table 2-1-2 module reset

| Offset | Register | Description |
| - | - | - |
|0x0 |[CPU0_RST_TIM](#CPU0_RST_TIM   ) | cpu0 reset time control  |
|0x4 |[CPU0_RST_CTL](#CPU0_RST_CTL   ) | cpu0 reset control       |
|0x8 |[CPU1_RST_TIM](#CPU1_RST_TIM   ) | cpu1 reset time control  |
|0xc |[CPU1_RST_CTL](#CPU1_RST_CTL   ) | cpu1 reset control       |
|0x10 |[AI_RST_TIM](#AI_RST_TIM   ) | AI reset time control |
|0x14 |[AI_RST_CTL](#AI_RST_CTL   ) | AI reset control      |
|0x18 |[VPU_RST_TIM](#VPU_RST_TIM   ) | VPU reset time control|
|0x1C |[VPU_RST_CTL](#VPU_RST_CTL   ) | VPU reset control     |
|0x20 |[SOC_CTL_RST_CTL](#SOC_CTL_RST_CTL  ) | soc ctl reset control|
|0x24 |[LOSYS_RST_CTL](#LOSYS_RST_CTL   ) | lo sys reset control|
|0x28 |[HISYS_HCLK_TIM](#HISYS_HCLK_TIM  ) | hi sys reset time control|
|0x2c |[HISYS_RST_CTL](#HISYS_RST_CTL   ) | hi sys reset control|
|0x30 |[SDCTL_RST_TIM](#SDCTL_RST_TIM   ) | sd reset time control|
|0x34 |[SDC_RST_CTL](#SDC_RST_CTL   ) | sd reset control|
|0x38 |[USB_RST_TIM](#USB_RST_TIM   ) | usb reset time control|
|0x3c |[USB_RST_CTL](#USB_RST_CTL   ) | usb reset control|
|0x40 |[SPI_RST_TIM](#SPI_RST_TIM   ) | spi reset time control|
|0x44 |[SPI_RST_CTL](#SPI_RST_CTL   ) | spi reset control|
|0x48 |[SEC_SYS_RST_TIM](#SEC_SYS_RST_TIM  ) | sec reset time control|
|0x4c |[SEC_RST_CTL](#SEC_RST_CTL   ) | sec reset control|
|0x50 |[DMAC_RST_TIM](#DMAC_RST_TIM   ) | dmac reset time control|
|0x54 |[DMA_RST_CTL](#DMA_RST_CTL   ) | dmac reset control|
|0x58 |[DECOMPRESS_RST_TIM](#DECOMPRESS_RST_TIM) | decompress reset time control|
|0x5c |[DECOMPRESS_RST_CTL](#DECOMPRESS_RST_CTL) | decompress reset control|
|0x60 |[SRAM_RST_TIM](#SRAM_RST_TIM   ) | sram reset time control|
|0x64 |[SRAM_RST_CTL](#SRAM_RST_CTL   ) | sram reset control|
|0x68 |[NONAI2D_RST_TIM](#NONAI2D_RST_TIM  ) | nonai-2d reset time control|
|0x6c |[NONAI2D_RST_CTL](#NONAI2D_RST_CTL  ) | nonai-2d reset control|
|0x70 |[MCTL_RST_TIM](#MCTL_RST_TIM   ) | ddrc reset time control|
|0x74 |[MCTL_RST_CTL](#MCTL_RST_CTL   ) | ddrc reset control|
|0x78 |[ISP_RST_TIM](#ISP_RST_TIM   ) | isp reset time control|
|0x7c |[ISP_DW_RST_TIM](#ISP_DW_RST_TIM  ) | isp de reset time control|
|0x80 |[ISP_RST_CTL](#ISP_RST_CTL   ) | isp reset control|
|0x84 |[DPU_RST_TIM](#DPU_RST_TIM   ) | DPU reset time control|
|0x88 |[DPU_RST_CTL](#DPU_RST_CTL   ) | DPU reset control|
|0x8c |[DISP_SYS_RST_TIM](#DISP_SYS_RST_TIM  ) | display reset time control|
|0x90 |[DISP_RST_CTL](#DISP_RST_CTL   ) | display reset control|
|0x94 |[V2P5D_SYS_RST_TIM](#V2P5D_SYS_RST_TIM  ) | video 2.5D reset time control|
|0x98 |[V2P5D_RST_CTL](#V2P5D_RST_CTL   ) | video 2.5D reset control|
|0xa0 |[AUDIO_RST_TIM](#AUDIO_RST_TIM   ) | audio reset time control|
|0xa4 |[AUDIO_RST_CTL](#AUDIO_RST_CTL   ) | audio reset control|

### 2.1.5 register description

 <a id=SOC_GLB_RST></a>SOC_GLB_RST

 Offset=0x60, Total Reset Value: 0x0000_0000, Write_enable=yes

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|4:3 |RW |wdt1_reset_cfg        |0x0,0x1: wdt1 reset soc, 0x2: wdt1 reset cpu0, 0x3: wdt1 reset cpu1                      |0x0|
|2:1 |RW |wdt0_reset_cfg        |0x0,0x1: wdt0 reset soc, 0x2: wdt0 reset cpu0, 0x3: wdt0 reset cpu1                      |0x0|
|0 |WO |soc_global_reset      |SoC core global reset.<br>0x0: no operation;<br>0x1: trigger a global reset to SoC core. |0x0|

 <a id=CPU0_RST_TIM></a>CPU0_RST_TIM

 Offset=0x0, Total Reset Value: 0x00ff_f880, Write_enable=no

 |Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|27:20 |RW |cpu0_rst_ctl_tim2 |The time period when reset is removed but clock stopped.<br>0x1: 1*0.25us;   0x2: 2*0.25us;   0x3: 3*0.25us;   . . . . . .;<br>0xF: 15*0.25us;   other values: forbidden.    |0xf|
|19:12 |RW |cpu0_rst_ctl_tim1 |The time period when reset is applied but clock stopped.<br>0x1: 1*0.25us;   0x2: 2*0.25us;   0x3: 3*0.25us;   . . . . . .;<br>0xF: 15*0.25us;   other values: forbidden.    |0xff|
|11:8 |RW |cpu0_prst_ctl_tim2 |The time period when apb reset is removed but clock stopped.<br>0x1: 1*0.25us;   0x2: 2*0.25us;   0x3: 3*0.25us;   . . . . . .;<br>0xF: 15*0.25us;   other values: forbidden.|0x8|
|7:4 |RW |cpu0_prst_ctl_tim1 |The time period when apb reset is applied but clock stopped.<br>0x1: 1*0.25us;   0x2: 2*0.25us;   0x3: 3*0.25us;   . . . . . .;<br>0xF: 15*0.25us;   other values: forbidden.|0x8|

 <a id=CPU0_RST_CTL></a>CPU0_RST_CTL

 Offset=0x4, Total Reset Value: 0x0000_7000, Write_enable=yes

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|14 |W1C |tdt_rst_done         |tdt reseting done status bit. Writing '1' to clear this status bit.<br>0x1: module reseting done;   0x0: no event.                                |0x0|
|13 |W1C |cpu0_prst_done         |CPU0  system apb reseting done status bit. Writing '1' to clear this status bit.<br>0x1: module reseting done;   0x0: no event.                   |0x0|
|12 |W1C |cpu0_rst_done         |CPU0  system reseting done status bit. Writing '1' to clear this status bit.<br>0x1: module reseting done;   0x0: no event.                       |0x0|
|4 |RWSC |cpu0_flush_req         |1: flush cpu l2chche, hard auto clear this bit when receive cpu flush done                   |0x0|
|3 |W1T |cpu1_preset_req |Cpu1 apb reset request bit. <br>0: noreset<br>1: reset         |0x0|
|2 |W1T |cpu0_preset_req |Cpu0 apb reset request bit. <br>0: noreset<br>1: reset         |0x0|
|1 |W1T |tdt_preset_req         |tdi apb reset request bit<br>0: noreset<br>1: reset            |0x0|
|0 |W1T |cpu0_reset_req         |CPU0 accellerating subsystem reset request bit. It is a write-only and self-clear bit.<br>0x0: no action;<br>0x1: request to reset cpu0 subsystem.|0x0|

 <a id=CPU1_RST_TIM></a>CPU1_RST_TIM

 Offset=0x8, Total Reset Value: 0x0006_6660, 0xWrite_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|19:16 |RW |cpu1_rst_ctl_tim2 |The time period when reset is removed but clock stopped.<br>0x1: 1*0.25us;   0x2: 2*0.25us;   0x3: 3*0.25us;   . . . . . .;<br>0xF: 15*0.25us;   other values: forbidden.    |0x6|
|15:12 |RW |cpu1_rst_ctl_tim1 |The time period when reset is applied but clock stopped.<br>0x1: 1*0.25us;   0x2: 2*0.25us;   0x3: 3*0.25us;   . . . . . .;<br>0xF: 15*0.25us;   other values: forbidden.    |0x6|
|11:8 |RW |cpu1_prst_ctl_tim2 |The time period when apb reset is removed but clock stopped.<br>0x1: 1*0.25us;   0x2: 2*0.25us;   0x3: 3*0.25us;   . . . . . .;<br>0xF: 15*0.25us;   other values: forbidden.|0x6|
|7:4 |RW |cpu1_prst_ctl_tim1 |The time period when apb reset is applied but clock stopped.<br>0x1: 1*0.25us;   0x2: 2*0.25us;   0x3: 3*0.25us;   . . . . . .;<br>0xF: 15*0.25us;   other values: forbidden.|0x6|

 <a id=CPU1_RST_CTL></a>CPU1_RST_CTL

 Offset=0xc, Total Reset Value: 0x0000_2001, Write_enable=yes

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|13 |W1C |cpu1_prst_done |CPU1 system apb reseting done status bit. Writing '1' to clear this status bit.<br>0x1: module reseting done;   0x0: no event.|0x0|
|12 |W1C |cpu1_rst_done |CPU1  system reseting done status bit. Writing '1' to clear this status bit.<br>0x1: module reseting done;   0x0: no event.   |0x0|
|4 |RWSC |cpu1_flush_req |1: flush cpu l2chche, hard auto clear this bit when receive cpu flush done                      |0x0|
|0 |RW |cpu1_reset_req |CPU1 accellerating subsystem reset request bit. <br>0: noreset<br>1: reset                      |0x1|

 <a id=AI_RST_TIM></a>AI_RST_TIM

 Offset=0x10, Total Reset Value: 0x0000_0880, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|11:8 |RW |ai_rst_ctl_tim2 |The time period when reset is removed but clock stopped.<br>0x1: 1*0.25us;   0x2: 2*0.25us;   0x3: 3*0.25us;   . . . . . .;<br>0xF: 15*0.25us;   other values: forbidden.|0x8|
|7:4 |RW |ai_rst_ctl_tim1 |The time period when reset is applied but clock stopped.<br>0x1: 1*0.25us;   0x2: 2*0.25us;   0x3: 3*0.25us;   . . . . . .;<br>0xF: 15*0.25us;   other values: forbidden.|0x8|

 <a id=AI_RST_CTL></a>AI_RST_CTL

 Offset=0x14, Total Reset Value: 0x8000_0000, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|31 |W1C |ai_rst_done |AI accellerating system reseting done status bit. Writing '1' to clear this status bit.<br>0x1: module reseting done;   0x0: no event.        |0x0|
|0 |W1T |ai_reset_req |AI accellerating subsystem reset request bit. <br>0x0: no action;<br>0x1: request to reset AI subsystem.|0x0|

 <a id=VPU_RST_TIM></a>VPU_RST_TIM

 Offset=0x18, Total Reset Value: 0x00000880, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|11:8 |RW |vpu_rst_ctl_tim2 |The time period when reset is removed but clock stopped.<br>0x1: 1*0.25us;   0x2: 2*0.25us;   0x3: 3*0.25us;   . . . . . .;<br>0xF: 15*0.25us;   other values: forbidden.|0x8|
|7:4 |RW |vpu_rst_ctl_tim1 |The time period when reset is applied but clock stopped.<br>0x1: 1*0.25us;   0x2: 2*0.25us;   0x3: 3*0.25us;   . . . . . .;<br>0xF: 15*0.25us;   other values: forbidden.|0x8|

 <a id=VPU_RST_CTL></a>VPU_RST_CTL

 Offset=0x1C, Total Reset Value: 0x8000_0000, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|31 |W1C |vpu_rst_done |VPU accellerating system reseting done status bit. Writing '1' to clear this status bit.<br>0x1: module reseting done;   0x0: no event.          |0x0|
|0 |W1T |vpu_reset_req |VPU accellerating subsystem reset request bit. <br>0x0: no action;<br>00x1: request to reset VPU subsystem.|0x0|

 <a id=SOC_CTL_RST_CTL></a>SOC_CTL_RST_CTL

 Offset=0x20, Total Reset Value: 0x000f_f0ff, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|19 |RW |pmu_reset |Pmu apbreset<br>0: reset assert, 1: reset disassert     |0x1|
|18 |RW |stc_resetn |Stc core reset<br>0: reset assert, 1: reset disassert   |0x1|
|17 |RW |mailbox_reset |Mailbox apb reset<br>0: reset assert, 1: reset disassert|0x1|
|16 |RW |ts_preset |Ts apbreset<br>0: reset assert, 1: reset disassert      |0x1|
|15 |RW |wdt_1_preset |Wdt1 apb reset<br>0: reset assert, 1: reset disassert   |0x1|
|14 |RW |wdt_0_preset |Wdt0 apb reset<br>0: reset assert, 1: reset disassert   |0x1|
|13 |RW |wdt_1_reset |Wdt1 core reset<br>0: reset assert, 1: reset disassert  |0x1|
|12 |RW |wdt_0_reset |Wdt0 core reset<br>0: reset assert, 1: reset disassert  |0x1|
|7 |RW |hdi_resetn |Hdi core reset<br>0: reset assert, 1: reset disassert   |0x1|
|6 |RW |timer_preset |Timer apb reset<br>0: reset assert, 1: reset disassert  |0x1|
|5 |RW |timer_5_reset |Timer core reset<br>0: reset assert, 1: reset disassert |0x1|
|4 |RW |timer_4_reset |0: reset assert, 1: reset disassert                     |0x1|
|3 |RW |timer_3_reset |0: reset assert, 1: reset disassert                     |0x1|
|2 |RW |timer_2_reset |0: reset assert, 1: reset disassert                     |0x1|
|1 |RW |timer_1_reset |0: reset assert, 1: reset disassert                     |0x1|
|0 |RW |timer_0_reset |0: reset assert, 1: reset disassert                     |0x1|

 <a id=LOSYS_RST_CTL></a>LOSYS_RST_CTL

 Offset=0x24, Total Reset Value: 0x007e_7fff, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|22 |RW |pwm_presetn         |pwmapb reset<br>0: reset assert, 1: reset disassert             |0x1|
|21 |RW |adc_presetn         |Adc apb reset<br>0: reset assert, 1: reset disassert            |0x1|
|20 |RW |adc_resetn         |Adc reset<br>0: reset assert, 1: reset disassert                |0x1|
|19 |RW |gpio_presetn         |Gpio apb reset<br>0: reset assert, 1: reset disassert           |0x1|
|18 |RW |gpio_db_resetn         |Gpio debounce clock reset<br>0: reset assert, 1: reset disassert|0x1|
|17 |RW |codec_presetn         |Audio apb reset<br>0: reset assert, 1: reset disassert          |0x1|
|14 |RW |jamlink3_presetn |jamlink3 apb reset<br>0: reset assert, 1: reset disassert       |0x1|
|13 |RW |jamlink2_presetn |jamlink2 apb reset<br>0: reset assert, 1: reset disassert       |0x1|
|12 |RW |jamlink1_presetn |jamlink1 apb reset<br>0: reset assert, 1: reset disassert       |0x1|
|11 |RW |jamlink0_presetn |jamlink0 apb reset<br>0: reset assert, 1: reset disassert       |0x1|
|10 |RW |i2c4_resetn         |I2c core reset<br>0: reset assert, 1: reset disassert           |0x1|
|9 |RW |i2c3_resetn         |0: reset assert, 1: reset disassert                             |0x1|
|8 |RW |i2c2_resetn         |0: reset assert, 1: reset disassert                             |0x1|
|7 |RW |i2c1_resetn         |0: reset assert, 1: reset disassert                             |0x1|
|6 |RW |i2c0_resetn         |0: reset assert, 1: reset disassert                             |0x1|
|5 |RW |uart4_resetn         |Uart core reset<br>0: reset assert, 1: reset disassert          |0x1|
|4 |RW |uart3_resetn         |0: reset assert, 1: reset disassert                             |0x1|
|3 |RW |uart2_resetn         |0: reset assert, 1: reset disassert                             |0x1|
|2 |RW |uart1_resetn         |0: reset assert, 1: reset disassert                             |0x1|
|1 |RW |uart0_resetn         |0: reset assert, 1: reset disassert                             |0x1|
|0 |RW |ls_presetn         |Low speed sys apb reset<br>0: reset assert, 1: reset disassert  |0x1|

 <a id=HISYS_HCLK_TIM></a>HISYS_HCLK_TIM

 Offset=0x28, Total Reset Value: 0x0008_0800, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|19:16 |RW |hisys_rst_ctl_tim2 |The time period when reset is removed but clock stopped.<br>0x1: 1*0.25us;   0x2: 2*0.25us;   0x3: 3*0.25us;   . . . . . .;<br>0xF: 15*0.25us;   other values: forbidden. |0x8|
|11:8 |RW |hisys_rst_ctl_tim1 |The time period when reset is applied but clock stopped.<br>0x1: 1*0.25us;   0x2: 2*0.25us;   0x3: 3*0.25us;   . . . . . .;<br>0x1F: 31*0.25us;   other values: forbidden.|0x8|

 <a id=HISYS_RST_CTL></a>HISYS_RST_CTL

 Offset=0x2c, Total Reset Value: 0x0000_0030, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|5 |W1C |hisys_ahb_rst_done |hi sys 200M ahb bridge reseting done status bit. Writing '1' to clear this status bit.<br>0x1: module reseting done;   0x0: no event.|0x0|
|4 |W1C |hisys_rst_done         |hi sys 400M ahb bridge reseting done status bit. Writing '1' to clear this status bit.<br>0x1: module reseting done;   0x0: no event.|0x0|
|1 |W1T |hisys_ahb_reset_req |hi sys ahb bridge reset,hs_hclk 200M domain       |0x0|
|0 |W1T |hisys_reset_req |hi sys ahb bridge reset,hs_hclk_high 400M domain                                |0x0|

 <a id=SDCTL_RST_TIM></a>SDCTL_RST_TIM

 Offset=0x30, Total Reset Value: 0x0008_0800, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|19:16 |RW |sdc_rst_ctl_tim2 |The time period when reset is removed but clock stopped.<br>0x1: 1*0.25us;   0x2: 2*0.25us;   0x3: 3*0.25us;   . . . . . .;<br>0xF: 15*0.25us;   other values: forbidden. |0x8|
|11:8 |RW |sdc_rst_ctl_tim1 |The time period when reset is applied but clock stopped.<br>0x1: 1*0.25us;   0x2: 2*0.25us;   0x3: 3*0.25us;   . . . . . .;<br>0x1F: 31*0.25us;   other values: forbidden.|0x8|

 <a id=SDC_RST_CTL></a>SDC_RST_CTL

 Offset=0x34, Total Reset Value: 0x7000_0000, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|30 |W1C |sdc_arst_done |Sdio 2m1s bridge reset<br>0x1: module reseting done;   0x0: no event.                              |0x0|
|29 |W1C |sdc1_rst_done |SD host controller 1 reseting done status bit. Writing '1' to clear this status bit.<br>0x1: module reseting done;   0x0: no event.                     |0x0|
|28 |W1C |sdc0_rst_done |SD host controller 0 reseting done status bit. Writing '1' to clear this status bit.<br>0x1: module reseting done;   0x0: no event.                     |0x0|
|2 |W1T |sdc_areset_req |SD axi 2m1s bridge reseting request bit. <br>0x0: no action;<br>0x1: request to reset SD host controller 0.  |0x0|
|1 |W1T |sdc1_reset_req |SD host controller 1 reseting request bit. <br>0x0: no action;<br>0x1: request to reset SD host controller 0.|0x0|
|0 |W1T |sdc0_reset_req |SD host controller 0 reseting request bit. <br>0x0: no action;<br>0x1: request to reset SD host controller 0.|0x0|

 <a id=USB_RST_TIM></a>USB_RST_TIM

 Offset=0x38, Total Reset Value: 0x0008_d288, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|23:16 |RW |usb_hreset_ctl_tim2 |Usb ahb bridge reset timing register. The time period when reset is applied but clock stopped.<br>0x1: 1*0.25us;   0x2: 2*0.25us;   0x3: 3*0.25us;   . . . . . .;<br>0xF: 15*0.25us;   other values: forbidden.       |0x8|
|15:8 |RW |usb_hreset_ctl_tim1 |Usb ahb bridge reset timing register. The time period when reset is applied and clock keeps toggling.<br>0x1: 1*0.25us;   0x2: 2*0.25us;   0x3: 3*0.25us;   . . . . . .;<br>0xF: 15*0.25us;   other values: forbidden.|0xd2|
|7:4 |RW |usb_rst_ctl_tim2 |Usb core reset timing register The time period when reset is applied but clock stopped.<br>0x1: 1*0.25us;   0x2: 2*0.25us;   0x3: 3*0.25us;   . . . . . .;<br>0xF: 15*0.25us;   other values: forbidden.              |0x8|
|3:0 |RW |usb_rst_ctl_tim1 |Usb core reset timing register . The time period when reset is applied and clock keeps toggling.<br>0x1: 1*0.25us;   0x2: 2*0.25us;   0x3: 3*0.25us;   . . . . . .;<br>0xF: 15*0.25us;   other values: forbidden.     |0x8|

 <a id=USB_RST_CTL></a>USB_RST_CTL

 Offset=0x3c, Total Reset Value: 0xf000_0000, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|31 |W1C |usb1_hreset_done |USB module ahb reseting done status bit. Writing '1' to clear this status bit.<br>0x1: module reseting done;   0x0: no event.        |0x0|
|30 |W1C |usb0_hreset_done |USB module ahb reseting done status bit. Writing '1' to clear this status bit.<br>0x1: module reseting done;   0x0: no event.        |0x0|
|29 |W1C |usb1_rst_done         |USB module por, prst_n reseting done status bit. Writing '1' to clear this status bit.<br>0x1: module reseting done;   0x0: no event.|0x0|
|28 |W1C |usb0_rst_done         |USB module por, prst_n reseting done status bit. Writing '1' to clear this status bit.<br>0x1: module reseting done;   0x0: no event.|0x0|
|1 |W1T |usb1_reset_req         |USB module reseting request bit. <br>0x0: no action;<br>0x1: request to reset USB.        |0x0|
|0 |W1T |usb0_reset_req         |USB module reseting request bit.<br>0x0: no action;<br>0x1: request to reset USB.        |0x0|

 <a id=SPI_RST_TIM></a>SPI_RST_TIM

 Offset=0x40, Total Reset Value: 0x0008_0c00, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|19:16 |RW |spi_rst_ctl_tim2 |The time period when reset is removed but clock stopped.<br>0x1: 1*0.25us;   0x2: 2*0.25us;   0x3: 3*0.25us;   . . . . . .;<br>0xF: 15*0.25us;   other values: forbidden. |0x8|
|11:8 |RW |spi_rst_ctl_tim1 |The time period when reset is applied but clock stopped.<br>0x1: 1*0.25us;   0x2: 2*0.25us;   0x3: 3*0.25us;   . . . . . .;<br>0x3F: 63*0.25us;   other values: forbidden.|0xc|

 <a id=SPI_RST_CTL></a>SPI_RST_CTL

 Offset=0x44, Total Reset Value: 0x7000_0000, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|30 |W1C |spi2_rst_done     |SPI 2 host module reseting done status bit. Writing '1' to clear this status bit.<br>0x1: module reseting done;   0x0: no event.               |0x0|
|29 |W1C |spi1_rst_done     |SPI 1 host module reseting done status bit. Writing '1' to clear this status bit.<br>0x1: module reseting done;   0x0: no event.               |0x0|
|28 |W1C |spi0_rst_done     |SPI 0 host module reseting done status bit. Writing '1' to clear this status bit.<br>0x1: module reseting done;   0x0: no event.               |0x0|
|2 |W1T |spi2_reset_req     |SPI 2 host module reset request bit. <br>0x0: no action;<br>0x1: request to reset SPI 0 host module.|0x0|
|1 |W1T |spi1_reset_req     |SPI 1 host module reset request bit. <br>0x0: no action;<br>0x1: request to reset SPI 0 host module.|0x0|
|0 |W1T |spi0_reset_req     |SPI 0 host module reset request bit. <br>0x0: no action;<br>0x1: request to reset SPI 0 host module.|0x0|

 <a id=SEC_SYS_RST_TIM></a>SEC_SYS_RST_TIM

 Offset=0x48, Total Reset Value: 0x0008_0800, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|19:16 |RW |sec_sys_rst_ctl_tim2 |The time period when reset is removed but clock stopped.<br>0x1: 1*0.25us;   0x2: 2*0.25us;   0x3: 3*0.25us;   . . . . . .;<br>0xF: 15*0.25us;   other values: forbidden.  |0x8|
|11:8 |RW |sec_sys_rst_ctl_tim1 |The time period when reset is applied but clock stopped.<br>0x1: 1*0.25us;   0x2: 2*0.25us;   0x3: 3*0.25us;   . . . . . .;<br>0xFF: 255*0.25us;   other values: forbidden.|0x8|

 <a id=SEC_RST_CTL></a>SEC_RST_CTL

 Offset=0x4c, Total Reset Value: 0x8000_0000, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|31 |W1C |sec_rst_done |sec module reseting done status bit. Writing '1' to clear this status bit.<br>0x1: module reseting done;   0x0: no event.                    |0x0|
|0 |W1T |sec_reset_req |sec host module reset request bit. <br>0x0: no action;<br>0x1: request to reset SPI 0 host module.|0x0|

 <a id=DMAC_RST_TIM></a>DMAC_RST_TIM

 Offset=0x50, Total Reset Value: 0x0004_0400, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|19:16 |RW |dmac_rst_ctl_tim2 |The time period when reset is removed but clock stopped.<br>0x1: 1*0.25us;   0x2: 2*0.25us;   0x3: 3*0.25us;   . . . . . .;<br>0x7: 7*0.25us;   other values: forbidden.|0x4|
|11:8 |RW |dmac_rst_ctl_tim1 |The time period when reset is applied but clock stopped.<br>0x1: 1*0.25us;   0x2: 2*0.25us;   0x3: 3*0.25us;   . . . . . .;<br>0x7: 7*0.25us;   other values: forbidden.|0x4|

 <a id=DMA_RST_CTL></a>DMA_RST_CTL

 Offset=0x54, Total Reset Value: 0x3000_0000, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|29 |W1C |sdma_rst_done |system DMAC reseting done status bit. Writing '1' to clear this status bit.<br>0x1: module reseting done;   0x0: no event.                           |0x0|
|28 |W1C |pdma_rst_done |Peripheral DMAC reseting done status bit. Writing '1' to clear this status bit.<br>0x1: module reseting done;   0x0: no event.                       |0x0|
|1 |W1T |sdma_reset_req |system DMAC module reseting request bit. <br>0x0: no action;<br>0x1: request to reset Peripheral DMAC.    |0x0|
|0 |W1T |pdma_reset_req |Peripheral DMAC module reseting request bit. <br>0x0: no action;<br>0x1: request to reset Peripheral DMAC.|0x0|

 <a id=DECOMPRESS_RST_TIM></a>DECOMPRESS_RST_TIM

 Offset=0x58, Total Reset Value: 0x0004_0400, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|19:16 |RW |decompress_rst_ctl_tim2 |The time period when reset is removed but clock stopped.<br>0x1: 1*0.25us;   0x2: 2*0.25us;   0x3: 3*0.25us;   . . . . . .;<br>0x7: 7*0.25us;   other values: forbidden.|0x4|
|11:8 |RW |decompress_rst_ctl_tim1 |The time period when reset is applied but clock stopped.<br>0x1: 1*0.25us;   0x2: 2*0.25us;   0x3: 3*0.25us;   . . . . . .;<br>0x7: 7*0.25us;   other values: forbidden.|0x4|

 <a id=DECOMPRESS_RST_CTL></a>DECOMPRESS_RST_CTL

 Offset=0x5c, Total Reset Value: 0x8000_0000, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|31 |W1C |decompress_rst_done |decompress reseting done status bit. Writing '1' to clear this status bit.<br>0x1: module reseting done;   0x0: no event.                       |0x0|
|0 |W1T |decompress_reset_req |decompress module reseting request bit. <br>0x0: no action;<br>0x1: request to reset Peripheral DMAC.|0x0|

 <a id=SRAM_RST_TIM></a>SRAM_RST_TIM

 Offset=0x60, Total Reset Value: 0x0002_0200, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|19:16 |RW |sram_rst_ctl_tim2 |The time period when reset is removed but clock stopped.<br>0x1: 1*0.25us;   0x2: 2*0.25us;   0x3: 3*0.25us;   . . . . . .;<br>0xF: 15*0.25us;   other values: forbidden.|0x2|
|11:8 |RW |sram_rst_ctl_tim1 |The time period when reset is applied but clock stopped.<br>0x1: 1*0.25us;   0x2: 2*0.25us;   0x3: 3*0.25us;   . . . . . .;<br>0xF: 15*0.25us;   other values: forbidden.|0x2|

 <a id=SRAM_RST_CTL></a>SRAM_RST_CTL

 Offset=0x64, Total Reset Value: 0xd000_0002, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|31 |W1C |sram_axis_rst_done |Shrm sys axi slave reseting done status bit. Writing '1' to clear this status bit.<br>0x1: module reseting done;   0x0: no event.  |0x0|
|30 |W1C |sram_axim_rst_done |shrm sys axi master  reseting done status bit. Writing '1' to clear this status bit.<br>0x1: module reseting done;   0x0: no event.|0x0|
|28 |W1C |sram_rst_done         |1: Shrm sys sram reset done                     |0x0|
|3 |W1T |shrm_axis_rst_req |1: shrm axi slave reset request                 |0x0|
|2 |W1T |shrm_axim_rst_req |1: shrm axi master reset request                |0x0|
|1 |RW |shrm_prst_req         |0: storeage system apb bridge reset             |0x1|
|0 |W1T |sram_reset_req         |SRAM reseting request bit. <br>0x0: no action;<br>0x1: request to reset SRAM.           |0x0|

 <a id=NONAI2D_RST_TIM></a>NONAI2D_RST_TIM

 Offset=0x68, Total Reset Value: 0x0002_0200, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|19:16 |RW |nonai2d_rst_ctl_tim2 |The time period when reset is removed but clock stopped.<br>0x1: 1*0.25us;   0x2: 2*0.25us;   0x3: 3*0.25us;   . . . . . .;<br>0xF: 15*0.25us;   other values: forbidden.|0x2|
|11:8 |RW |nonai2d_rst_ctl_tim1 |The time period when reset is applied but clock stopped.<br>0x1: 1*0.25us;   0x2: 2*0.25us;   0x3: 3*0.25us;   . . . . . .;<br>0xF: 15*0.25us;   other values: forbidden.|0x2|

 <a id=NONAI2D_RST_CTL></a>NONAI2D_RST_CTL

 Offset=0x6c, Total Reset Value: 0x8000_0000, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|31 |W1C |nonai2d_rst_done |nonai2d reseting done status bit. Writing '1' to clear this status bit.<br>0x1: module reseting done;   0x0: no event.                       |0x0|
|0 |W1T |nonai2d_reset_req |nonai2d module reseting request bit. <br>0x0: no action;<br>0x1: request to reset Peripheral DMAC.|0x0|

 <a id=MCTL_RST_TIM></a>MCTL_RST_TIM

 Offset=0x70, Total Reset Value: 0x0000_0304, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|13:8 |RW |pwrokin_tim         |pwrokin remain low time.                |0x3|
|5:0 |RW |mctl_rst_ctl_tim0 |The time period between ddrc_reset is applied and ddrc_reset is removed.<br>0x1: 1*0.25us;   0x2: 2*0.25us;   0x3: 3*0.25us;   . . . . . .;<br>0xF: 15*0.25us;   other values: forbidden.|0x4|

 <a id=MCTL_RST_CTL></a>MCTL_RST_CTL

 Offset=0x74, Total Reset Value: 0x0000_0000, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|31 |W1C |mctl_rst_done |Memory controller reseting done status bit. Writing '1' to clear this status bit.<br>0x1: module reseting done;   0x0: no event.                  |0x0|
|0 |W1T |mctl_reset_req |Memory controller reseting request bit. <br>0x0: no action;<br>0x1: request to reset memory controller.|0x0|

 <a id=ISP_RST_TIM></a>ISP_RST_TIM

 Offset=0x78, Total Reset Value: 0x0003_0202, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|19:16 |RW |isp_rst_ctl_tim2 |ISP reset time period when reset is removed but clock stopped.<br>0x1: 1*0.25us;   0x2: 2*0.25us;   0x3: 3*0.25us;   . . . . . .;<br>0xF: 15*0.25us;   other values: forbidden. |0x3|
|11:8 |RW |isp_rst_ctl_tim1 |ISP reset  time period when reset is applied but clock stopped.<br>0x1: 1*0.25us;   0x2: 2*0.25us;   0x3: 3*0.25us;   . . . . . .;<br>0xF: 15*0.25us;   other values: forbidden.|0x2|
|3:0 |RW |isp_rst_ctl_tim0 |The time period when reset is applied and clock enabled.<br>0x1: 1*0.25us;   0x2: 2*0.25us;   0x3: 3*0.25us;   . . . . . .;<br>0xFF: 255*0.25us;   other values: forbidden.     |0x2|

 <a id=ISP_DW_RST_TIM></a>ISP_DW_RST_TIM

 Offset=0x7c, Total Reset Value: 0x0002_0202, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|19:16 |RW |isp_dw_rst_ctl_tim2 |ISP dw reset time period when reset is removed but clock stopped.<br>0x1: 1*0.25us;   0x2: 2*0.25us;   0x3: 3*0.25us;   . . . . . .;<br>0xF: 15*0.25us;   other values: forbidden.|0x2|
|11:8 |RW |isp_dw_rst_ctl_tim1 |ISP dw reset time period when reset is applied but clock stopped.<br>0x1: 1*0.25us;   0x2: 2*0.25us;   0x3: 3*0.25us;   . . . . . .;<br>0xF: 15*0.25us;   other values: forbidden.|0x2|
|3:0 |RW |isp_dw_rst_ctl_tim0 |The time period when reset is applied and clock enabled.<br>0x1: 1*0.25us;   0x2: 2*0.25us;   0x3: 3*0.25us;   . . . . . .;<br>0xFF: 255*0.25us;   other values: forbidden.       |0x2|

 <a id=ISP_RST_CTL></a>ISP_RST_CTL

 Offset=0x80, Total Reset Value: 0x3000_039f, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|29 |W1C |isp_rst_done     |CSI0 module reseting done status bit. Writing '1' to clear this status bit.<br>0x1: module reseting done;   0x0: no event.|0x0|
|28 |W1C |isp_dw_rst_done    |CSI0 module reseting done status bit. Writing '1' to clear this status bit.<br>0x1: module reseting done;   0x0: no event.|0x0|
|9 |RW |m2_reset_req     |Sensor 0 reset, 0: reset               |0x1|
|8 |RW |m1_reset_req     |Sensor 1 reset, 0: reset               |0x1|
|7 |RW |m0_reset_req     |Sensor 2 reset, 0: reset               |0x1|
|6 |W1T |isp_reset_req     |ISP reseting request bit. <br>0x0: no action;<br>0x1: request to reset CSI0.   |0x0|
|5 |W1T |isp_dw_reset_req   |ISP DW reseting request bit. <br>0x0: no action;<br>0x1: request to reset CSI0.|0x0|
|4 |RW |isp_hreset_req     |vi_hresetn, ahb abridge inside vi sys. 0: reset, 1: not reset        |0x1|
|3 |RW |csi_dphy_reset_req |dphy_presetn, csi dphy apb reset. 0: reset, 1: not reset             |0x1|
|2 |RW |csi2_reset_req     |csi2_presetn, csi2 apb resetn, 0: reset, 1: not reset                |0x1|
|1 |RW |csi1_reset_req     |csi1_presetn, csi2 apb resetn, 0: reset, 1: not reset                |0x1|
|0 |RW |csi0_reset_req     |csi0_presetn, csi2 apb resetn, 0: reset, 1: not reset                |0x1|

 <a id=DPU_RST_TIM></a>DPU_RST_TIM

 Offset=0x84, Total Reset Value: 0x0002_0200, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|19:16 |RW |dpu_rst_ctl_tim2 |The time period when reset is removed but clock stopped.<br>0x1: 1*0.25us;   0x2: 2*0.25us;   0x3: 3*0.25us;   . . . . . .;<br>0xF: 15*0.25us;   other values: forbidden.|0x2|
|11:8 |RW |dpu_rst_ctl_tim1 |The time period when reset is applied but clock stopped.<br>0x1: 1*0.25us;   0x2: 2*0.25us;   0x3: 3*0.25us;   . . . . . .;<br>0xF: 15*0.25us;   other values: forbidden.|0x2|

 <a id=DPU_RST_CTL></a>DPU_RST_CTL

 Offset=0x88, Total Reset Value: 0x8000_0000, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|31 |W1C |dpu_rst_done |DPU host module reseting done status bit. Writing '1' to clear this status bit.<br>0x1: module reseting done;   0x0: no event.           |0x0|
|0 |W1T |dpu_reset_req |DPU module reset request bit. <br>0x0: no action;<br>0x1: request to reset UART 0 host module.|0x0|

 <a id=DISP_SYS_RST_TIM></a>DISP_SYS_RST_TIM

 Offset=0x8c, Total Reset Value: 0x0004_0404, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|19:16 |RW |disp_sys_rst_ctl_tim2 |The time period when reset is removed but clock stopped.<br>0x1: 1*0.25us;   0x2: 2*0.25us;   0x3: 3*0.25us;   . . . . . .;<br>0xF: 15*0.25us;   other values: forbidden.  |0x4|
|11:8 |RW |disp_sys_rst_ctl_tim1 |The time period when reset is applied but clock stopped.<br>0x1: 1*0.25us;   0x2: 2*0.25us;   0x3: 3*0.25us;   . . . . . .;<br>0xFF: 255*0.25us;   other values: forbidden.|0x4|
|3:0 |RW |disp_sys_rst_ctl_tim0 |The time period when reset is applied and clock enabled.<br>0x1: 1*0.25us;   0x2: 2*0.25us;   0x3: 3*0.25us;   . . . . . .;<br>0xFF: 255*0.25us;   other values: forbidden.|0x4|

 <a id=DISP_RST_CTL></a>DISP_RST_CTL

 Offset=0x90, Total Reset Value: 0x8000_0000, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|31 |W1C |disp_rst_done |Display module reseting done status bit. Writing '1' to clear this status bit.<br>0x1: module reseting done;   0x0: no event.                |0x0|
|0 |W1T |disp_reset_req |Display module reset request bit. <br>0x0: no action;<br>0x1: request to reset UART 0 host module.|0x0|

 <a id=V2P5D_SYS_RST_TIM></a>V2P5D_SYS_RST_TIM

 Offset=0x94, Total Reset Value: 0x0004_0404, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|19:16 |RW |v2p5d_rst_ctl_tim2 |The time period when reset is removed but clock stopped.<br>0x1: 1*0.25us;   0x2: 2*0.25us;   0x3: 3*0.25us;   . . . . . .;<br>0xF: 15*0.25us;   other values: forbidden.  |0x4|
|11:8 |RW |v2p5d_rst_ctl_tim1 |The time period when reset is applied but clock stopped.<br>0x1: 1*0.25us;   0x2: 2*0.25us;   0x3: 3*0.25us;   . . . . . .;<br>0xFF: 255*0.25us;   other values: forbidden.|0x4|
|3:0 |RW |v2p5d_rst_ctl_tim0 |The time period when reset is applied and clock enabled.<br>0x1: 1*0.25us;   0x2: 2*0.25us;   0x3: 3*0.25us;   . . . . . .;<br>0xFF: 255*0.25us;   other values: forbidden.|0x4|

 <a id=V2P5D_RST_CTL></a>V2P5D_RST_CTL

 Offset=0x98, Total Reset Value: 0x8000_0000, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|31 |W1C |v2p5d_rst_done         |gpu module reseting done status bit. Writing '1' to clear this status bit.<br>0x1: module reseting done;   0x0: no event.|0x0|
|0 |W1T |v2p5d_reset_req |Gpu module reset request bit. <br>0x0: no action;<br>0x1: request to reset UART 0 host module.                           |0x0|

 <a id=AUDIO_RST_TIM></a>AUDIO_RST_TIM

 Offset=0xa0, Total Reset Value: 0x0000_0880, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|11:8 |RW |audio_rst_ctl_tim2 |The time period when reset is removed but clock stopped.<br>0x1: 1*0.25us;   0x2: 2*0.25us;   0x3: 3*0.25us;   . . . . . .;<br>0xF: 15*0.25us;   other values: forbidden.|0x8|
|7:4 |RW |audio_rst_ctl_tim1 |The time period when reset is applied but clock stopped.<br>0x1: 1*0.25us;   0x2: 2*0.25us;   0x3: 3*0.25us;   . . . . . .;<br>0xF: 15*0.25us;   other values: forbidden.|0x8|

 <a id=AUDIO_RST_CTL></a>AUDIO_RST_CTL

 Offset=0xa4, Total Reset Value: 0x8000_0000, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|31 |W1C |audio_rst_done         |Audio reseting done status bit. Writing '1' to clear this status bit.<br>0x1: module reseting done;   0x0: no event.     |0x0|
|0 |W1T |audio_reset_req |Audio reset request bit. <br>0x0: no action;<br>0x1: request to reset AI subsystem.|0x0|

### 2.1.6 Application note

- It is not recommended to reset sub-module configuration interface regardless of unfinished bus transaction.
- It is recommend to check sub-module status before apply reset.
- It is recommend to negotiate through NOC LPI interface to ensure current bus interface is at idle state and then apply sub-module reset.

## 2.2 Clock

### 2.2.1 Overview

&#8195; &#8195; Clock management module (CMU) is designed to manage generation of sub-module and system clock、clock division、clock switch and clock gating. The clock source include external 24MHz OSC and four internal PLLs.

CPU1 and KPU module support DVFS. Their frequency should meet current voltage. When CPU1 and KPU use the same clock source, their frequency can be changed synchronously. When CPU1 and KPU use different clock source, their frequency can be changed independently.

### 2.2.2 Block diagram

[Figure 2-2-1](#Figure_2-2-1) clock block diagram

<div align=center>
<a id=Figure_2-2-1></a>
![](./pictures/others/clock-diagram.png)
</div>

### 2.2.3 Function description

#### 2.2.3.1 Clock source

&#8195; &#8195; There are five clock source : one external 24MHz OSC and four internal PLLs.

#### 2.2.3.2 Apb interface

&#8195; &#8195; CPU can configure clock module through apb interface.

#### 2.2.3.3 PLL

Clock-Generator PLL Specifications:

|  |  |
|  -           |-             |
| Divided reference frequency range          | 488KHz - 4GHz |
| Total output frequency range               | 50MHz - 4GHz |
| /1 output frequency range                  | 800MHz - 4GHz |
| Reference divider values                   | 1-64 |
| Feedback divider values                    | 1-4096 |
| Output divider values                      | 1, 2-16 (even only) |
| /1 output multiples of div. reference      | 1-4096 |
| Bandwidth adjustment div. range            | 1-4096 |
| Reset /1 output frequency range            | 20MHz - 200MHz |
| Lock time (min allowed)                    | 500 div. reference cycles <br>(actual lock time will be much smaller) |
| Ref. input jitter (long-term, P-P) (max)   | 2% div. reference cycle |
| Reference H/L pulse width (min)            | 120ps |

The output frequency Fout at CLKOUT is related to the reference frequency
Fref by:

  Fout = Fref * NF / NR / OD

PLL counters:

1. CLKR: A 6-bit bus that selects the values 1-64 for the reference divider (NR)

    NR = CLKR[5:0] + 1
2. CLKF: A 13-bit bus that selects the values 1-4096 for the multiplication factor (NF)

    NF = CLKF[12:0] + 1
3. CLKOD: A 4-bit bus that selects the values 1-16 for the post VCO divider (OD)

    OD = CLKOD[3:0] + 1
4. BWADJ: A 12-bit bus that selects the values 1-4096 for the bandwidth divider (NB')

    NB' = BWADJ[11:0] + 1

    NB = NB' / NB_ADJ

    NB_ADJ = (NB_ADJ1 < 1)? 1 : (NB_ADJ1 > 1)? 1 : NB_ADJ1
    NB_ADJ1 = 1 / sqrt((Fref/NR) / 32KHz)

PLL confuigure sequence:

- Configure PLLx_CTL.pllx_pwrdn=1，PLL output will be gated
- Configure PLL parameters PLLx_CFG0 and PLLx_CFG1
- Configure PLLx_CTL.pllx_init，hardware will wait lock automatically and open PLL clock output

Table 2-2-1 PLL default configuration

|PLL| frequency| Module requirement|
|---|----------|-------------------|
|PLL0| 1.6GHz  |   DDR 533，1066，1600，2133，3200|
|PLL1| 2.376GHz|   SensorMCLK 74.25MHz,72MHz,54MHz,37.125MHz,36MHz, 27MHz,24MHz,12MHz|
|PLL2| 2.667GHz|   DDR 2667 1333|
|PLL3| 1.6GHz  |   For cpu1 and kpu DVFS|

#### 2.2.3.4 DDR Clock

K230 support following DDR requirement:

3200Mbps/2667Mbps/1333Mbps/2133 Mbps/1600Mbps/1066Mpbs/800Mbps/533Mbps

To meet these requirement three clock source are used to generate ddrc_core_clk: pll0_oclk_div2,pll0_oclk_div3,pll2_oclk_div4.

K230 DDR support hardware fast frequency change. Max to four groups of ddr configuration can be saved prior to hardware fast frequency change.

**<font size=5>hardware fast frequency change flow:</font>**

- Configure MCTL_CLK_SWITCH.csysmode to 1 to enable hardware fast frequency change.
- Configure MCTL_CLK_SWITCH.csysfrequency_ddrc, MCTL_CLK_SWITCH.csysdiscamdrain_ddrc to select correct switch group.
- Configure DDR_CLK_CFG to control clock mux and clock divider.
- Configure MCTL_PWR_LPI_CTL.mctl_go_idle to start frequency change.

#### 2.2.3.5 CPU Clock

CPU1 clock is generated from three clock source : pll0_oclk,pll1_oclk_div2,pll3_oclk. CPU clock and bus clock can be configured as N:1 (N>=2).

For DVFS, PLL3 can be used to generate flexible frequency.

**<font size=5>frequency upgrade flow:</font>**

- Change CPU1 clock source to PLL0.
- Change PLL3 configuration to meet voltage requirement and wait PLL lock.
- Upgrade CPU1 voltage.
- Switch CPU1 clock source to PLL3.

To accelerate CPU1 DVFS frequency switch, the second step can be performed in advance.

**<font size=5>frequency downgrade flow:</font>**

- Change CPU1 clock source to PLL0.
- Change PLL3 configuration to meet voltage requirement and wait PLL lock.
- Switch CPU1 clock source to PLL3.
- Downgrade CPU1 voltage.

To accelerate CPU1 DVFS frequency switch, the second step can be performed in advance.

#### 2.2.3.6 sensor Clock

The camera sensor clock must be adequate for different resolution. MCLKn can be set as :

Table 2-2-2 MCLK configuration

|frequency      |clock source                   |clock divider|
|---------------|-------------------------------|-------------|
|74.25MHz       |Pll1_oclk_div4 (594MHz)        |8            |
|72MHz          |Pll1_oclk_div3 (792MHz)        |11           |
|54MHz          |Pll1_oclk_div4 (594MHz)        |11           |
|37.125MHz      |Pll1_oclk_div4 (594MHz)        |16           |
|36MHz          |Pll1_oclk_div3 (792MHz)        |22           |
|27MHz          |Pll1_oclk_div4 (594MHz)        |22           |

#### 2.2.3.7 AI Clock

ai_clk has two clock source : pll0_oclk_div2,pll3_oclk_div2.
For DVFS, PLL3 can be used to generate flexible frequency.

**frequency upgrade flow:**

- Change AI clock source to PLL0.
- Change PLL3 configuration to meet voltage requirement and wait PLL lock.
- Upgrade ai voltage.
- Switch ai_clk clock source to PLL3.

To accelerate ai DVFS frequency switch, the second step can be performed in advance.

**frequency downgrade flow:**

- Change ai clock source to PLL0.
- Change PLL3 configuration to meet voltage requirement and wait PLL lock.
- Switch ai clock source to PLL3.
- Downgrade ai voltage.

To accelerate ai DVFS frequency switch, the second step can be performed in advance.

#### 2.2.3.8 SPI Clock

&#8195; &#8195; K230 OSPI support DDR mode, spi0_clk must be large or equal to 4 times of spi serial clock. For QSPI, spi1_clk and spi2_clk must be large or equal to 2 times of spi serial clock.

#### 2.2.3.9 audio Clock

&#8195; &#8195; Audio I2S clock aud_dev_clk must be 64 times as sample rate. K230 support following sample rate:
8kHz/12kHz/16kHz/24kHz/32kHz/44.1KHz/48KHz/96KHz/192KHz

Table 2-2-3 audio I2S clock configuration

|sample rate  |clock frequency    |AUDIO_CLKDIV_CFG|
|-------------|-------------------|----------------|
|8kHz         |512k     |audio_clk_sum=3125<br>audio_clk_step=4|
|12kHz        |768k     |audio_clk_sum=3125<br>audio_clk_step=6|
|16kHz        |1.024M   |audio_clk_sum=3125<br>audio_clk_step=8|
|24kHz        |1.536M   |audio_clk_sum=3125<br>audio_clk_step=12|
|32kHz        |2.048M   |audio_clk_sum=3125<br>audio_clk_step=16|
|44.1KHz      |2.8224M  |audio_clk_sum=62500<br>audio_clk_step=441|
|48KHz        |3.072    |audio_clk_sum=3125<br>audio_clk_step=24|
|96KHz        |6.144    |audio_clk_sum=3125<br>audio_clk_step=48|
|192KHz       |12.288M  |audio_clk_sum=3125<br>audio_clk_step=96|

Table 2-2-4 audio PDM clock configuration

|sample rate |clock frequency    |PDM_CLKDIV_CFG|
|------------|-------------------|--------------|
|4kHz     |256k |pdm_clk_sum=3125<br>pdm_clk_step=2|
|6kHz     |384k |pdm_clk_sum=3125<br>pdm_clk_step=3|
|8kHz     |512k |pdm_clk_sum=3125<br>pdm_clk_step=4|
|12kHz     |768k |pdm_clk_sum=3125<br>pdm_clk_step=6|
|16kHz     |1.024M |pdm_clk_sum=3125<br>pdm_clk_step=8|
|22.05kHz   |1.4112M |pdm_clk_sum=125000<br>pdm_clk_step=441|
|24kHz     |1.536M |pdm_clk_sum=3125<br>pdm_clk_step=12|
|32kHz     |2.048M |pdm_clk_sum=3125<br>pdm_clk_step=16|
|44.1KHz    |2.8224M    |pdm_clk_sum=62500<br>pdm_clk_step=441|
|48KHz     |3.072 |pdm_clk_sum=3125<br>pdm_clk_step=24|
|64kHz     |4.096 |pdm_clk_sum=3125<br>pdm_clk_step=32|
|88.2kHz    |5.6448 |pdm_clk_sum=31250<br>pdm_clk_step=441|
|96KHz     |6.144 |pdm_clk_sum=3125<br>pdm_clk_step=48|
|192KHz     |12.288M    |pdm_clk_sum=3125<br>pdm_clk_step=96|
|384KHz     |24.576M |pdm_clk_sum=3125<br>pdm_clk_step=192|

Audio codec clock codec_mclk_adc and codec_mclk_dac must be 256 times as sample rate. K230 support following sample rate:
8kHz/12kHz/16kHz/24kHz/32kHz/44.1KHz/48KHz/96KHz/192KHz

Table 2-2-5 audio codec clock configuration

|sample rate |clock frequency    |CODEC_ADC_MCLKDIV_CFG/<br>CODEC_DAC_MCLKDIV_CFG|
|------------|-------------------|-----------------------------------------------|
|8kHz     |2.048M |codec_mclk_dac(adc)_sum=3125<br>codec_mclk_dac(adc)_step=16|
|12kHz     |3.072 |codec_mclk_dac(adc)_sum=3125<br>codec_mclk_dac(adc)_step=24|
|16kHz     |4.096 |codec_mclk_dac(adc)_sum=3125<br>codec_mclk_dac(adc)_step=32|
|24kHz     |6.144 |codec_mclk_dac(adc)_sum=3125<br>codec_mclk_dac(adc)_step=48|
|32kHz     |8.192 |codec_mclk_dac(adc)_sum=3125<br>codec_mclk_dac(adc)_step=64|
|44.1KHz    |11.2896 |codec_mclk_dac(adc)_sum=15625<br>codec_mclk_dac(adc)_step=441|
|48KHz     |12.288 |codec_mclk_dac(adc)_sum=3125<br>codec_mclk_dac(adc)_step=96|
|96KHz     |24.576 |codec_mclk_dac(adc)_sum=3125<br>codec_mclk_dac(adc)_step=192|
|192KHz     |49.152 |codec_mclk_dac(adc)_sum=3125<br>codec_mclk_dac(adc)_step=384|

#### 2.2.3.10 shrm clock

&#8195; &#8195; There are two source for sram_clk: pll0_oclk_div2,pll3_oclk_div2. For normal operation sram_clk and ai_clk use the same PLL as clock source. That is sram_clk source come from pll0_oclk_div2.

When ai_clk frequency increase above 800MHz, sram_clk can not come up with ai_clk. For this circumstance sram_clk clock source should use clock pll0_oclk_div2.

#### 2.2.3.11 Clock distribution

Table 2-2-6 clock mux

|clock |source |
|------|-------|
|cpu1_core_clk         |pll0_oclk,pll1_oclk_div2,pll3_oclk|
|ai_clk            |pll0_oclk_div2,pll3_oclk_div2|
|usb0_refclk         |OSC24M,usb_refclk_50m|
|usb1_refclk         |OSC24M,usb_refclk_50m|
|spi0_clk         |pll0_oclk_div2,pll2_oclk_div4|
|timer0_clk         |timer_clk0,timer0_pulse_in|
|timer1_clk         |timer_clk1,timer1_pulse_in|
|timer2_clk         |timer_clk2,timer2_pulse_in|
|timer3_clk         |timer_clk3,timer3_pulse_in|
|timer4_clk         |timer_clk4,timer4_pulse_in|
|timer5_clk         |timer_clk5,timer5_pulse_in|
|sram_clk         |pll0_oclk_div2,pll3_oclk_div2|
|ddrc_core_clk         |pll0_oclk_div2,pll0_oclk_div3,pll2_oclk_div4|
|isp_clk         |pll0_oclk_div4,pll2_oclk_div4|
|mclk0                 |pll1_oclk_div3,pll1_oclk_div4,pll0_oclk_div4|
|mclk1                 |pll1_oclk_div3,pll1_oclk_div4,pll0_oclk_div4|
|mclk2                 |pll1_oclk_div3,pll1_oclk_div4,pll0_oclk_div4|

Table2-2-7 clock frequency

|clk_name |freq | default_freq |
|---------|-----|--------------|
|OSC24M 　         |24MHz             |24MHz|
|PLL0_oclk 　 |1.6GHz             |1.6GHz|
|PLL1_oclk 　 |2.376GHz     |2.376GHz|
|PLL2_oclk 　 |2.667GHz     |2.667GHz|
|PLL3_oclk 　 |1.6GHz             |1.6GHz|
|timer0_pulse_in |50MHz             |50MHz|
|timer1_pulse_in |50MHz             |50MHz|
|timer2_pulse_in |50MHz             |50MHz|
|timer3_pulse_in |50MHz             |50MHz|
|timer4_pulse_in |50MHz             |50MHz|
|cpu1_core_clk         |1.6G             |800M|
|cpu1_pliclk         |800M             |400M|
|cpu1_aclk              |800M             |400M|
|cpu_pclk         |200M             |200M|
|cpu0_core_clk         |800M             |800M|
|cpu0_pliclk         |400M             |400M|
|cpu0_aclk              |400M             |400M|
|cpu0_pclk         |200M             |200M|
|ai_clk                 |800M             |100M|
|ai_aclk              |400M             |400M|
|ddrc_p3_aclk         |400MHz             |400MHz|
|vpu_clk         |800M             |800M|
|vpu_aclk         |400M             |400M|
|ddrc_p2_aclk         |400M             |400M|
|vpu_cfgclk         |200M             |200M|
|pmu_pclk         |24M             |24M|
|hs_hclk_high         |400M             |400M|
|hs_hclk         |200M             |200M|
|sd_aclk          |333.375MHz     |333.375MHz|
|sd_bclk         |333.375MHz     |333.375MHz|
|sd_cclk          |200M             |200M|
|qspi_aclk         |200M             |200M|
|sd_tmclk         |1M             |1M|
|usb0_hclk         |200M             |200M|
|usb_refclk_50m         |50M             |50M|
|usb0_refclk         |50M             |24M|
|usb1_hclk         |200M             |200M|
|usb1_refclk         |50M             |24M|
|spi0_clk         |800M             |800M|
|spi0_aclk         |400M             |400M|
|spi1_clk         |200M             |200M|
|spi2_clk         |200M             |200M|
|ls_pclk         |200M             |100M|
|uart0_sclk         |50M             |50M|
|uart1_sclk         |50M             |50M|
|uart2_sclk         |50M             |50M|
|uart3_sclk         |50M             |50M|
|uart4_sclk         |50M             |50M|
|i2c0_clk         |200MHz             |100M|
|i2c1_clk         |200MHz             |100M|
|i2c2_clk         |200MHz             |100M|
|i2c3_clk         |200MHz             |100M|
|i2c4_clk         |200MHz             |100M|
|adc_clk         |16M             |16M|
|gpio_dbclk         |32K             |32K|
|codec_mclk_adc         |50M             |11.43M|
|aud_dev_clk         |12.5M             |2.84M|
|sec_aclk         |594M             |594M|
|fixclk                 |49.5M             |49.5M|
|sec_pclk         |200M             |100M|
|sys_ctl_pclk         |100M             |100M|
|wdt0_pclk         |100M             |100M|
|wdt0_clk         |24M             |750K|
|wdt1_pclk         |100M             |100M|
|wdt1_clk         |24M             |750K|
|timer_pclk         |100M             |100M|
|timer0_clk         |50M             |50M|
|timer1_clk         |50M             |50M|
|timer2_clk         |50M             |50M|
|timer3_clk         |50M             |50M|
|timer4_clk         |50M             |50M|
|timer5_clk         |50M             |50M|
|mailbox_pclk         |100M             |100M|
|stc_clk         |27M             |27M|
|ts_clk                 |100K             |100K|
|ts_pclk         |100M             |100M|
|iomux_pclk         |100M             |100M|
|shrm_pclk         |200M             |100M|
|shrm_axim_clk         |400M             |400M|
|sram_clk         |800M             |800M|
|shrm_axis_clk         |400M             |400M|
|ddrc_core_clk         |800M             |533M|
|ddrc_pclk         |200M             |200M|
|ddrc_p0_aclk         |800M             |400MHz|
|ddrc_p4_aclk         |400M             |400M|
|ddr_bypasspclk         |667M             |667M|
|isp_cfg_clk         |27M             |27M|
|csi0_pixel_clk         |333.375M     |333.375M|
|csi1_pixel_clk         |333.375M     |333.375M|
|csi2_pixel_clk         |333.375M     |333.375M|
|isp_clk         |400M             |400M|
|isp_mcm_clk         |400M             |400M|
|isp_hclk         |200M             |200M|
|isp_aclk         |400M             |400M|
|ddrc_p1_aclk         |400MHz             |400M|
|ispdwe_clk         |533M             |533M|
|ispvse_clk         |533M             |533M|
|mclk0                 |74.25M             |74.25M|
|mclk1                 |74.25M             |74.25M|
|mclk2                 |74.25M             |74.25M|
|dpu_clk         |594M             |594M|
|dpu_aclk         |400M             |400M|
|dpu_pclk         |100M             |100M|
|disp_hclk         |200M             |100M|
|disp_aclk         |400M             |400M|
|dpipclk         |148.5M             |74.25M|
|disp_refclk         |24M             |24M|
|disp_cfg_clk         |27M             |27M|
|disp_clkext         |533M             |533M|
|clk_gpu         |533M             |533M|
|spi2axi_aclk         |100M             |100M|
|usb_clk480         |475.2M             |475.2M|
|usb_clk100         |100M             |100M|
|dphy_test_clk         |320M             |320M|
|hdi_clk         |400M             |200M|
|sys_ctl_gpio_dbclk |32K             |32K|
|codec_mclk_dac         |50M             |11.43M|
|pdm_clk_root         |25M             |2.84M|
|cpu1_pclk         |200M             |200M|
|tdi_pclk         |200M             |200M|

### 2.2.4 Register summary

PLL configuration register base address: refer to [boot base address](#boot_base)
Table 2-2-8 PLL configure

| Offset | Register                  | Description          |
| ------ | ------------------------- | -------------------- |
| 0x0 |[PLL0_CFG0](#PLL0_CFG0       )| pll0 configuration   |
| 0x4 |[PLL0_CFG1](#PLL0_CFG1       )| pll0 configuration   |
| 0x8 |[PLL0_CTL](#PLL0_CTL         )| pll0 configuration   |
| 0xC |[PLL0_STAT](#PLL0_STAT       )| pll0 status          |
| 0x10|[PLL1_CFG0](#PLL1_CFG0       )| pll1 configuration   |
| 0x14|[PLL1_CFG1](#PLL1_CFG1       )| pll1 configuration   |
| 0x18|[PLL1_CTL](#PLL1_CTL         )| pll1 configuration   |
| 0x1C|[PLL1_STAT](#PLL1_STAT       )| pll1 status          |
| 0x20|[PLL2_CFG0](#PLL2_CFG0       )| pll2 configuration   |
| 0x24|[PLL2_CFG1](#PLL2_CFG1       )| pll2 configuration   |
| 0x28|[PLL2_CTL](#PLL2_CTL         )| pll2 configuration   |
| 0x2C|[PLL2_STAT](#PLL2_STAT       )| pll2 status          |
| 0x30|[PLL3_CFG0](#PLL3_CFG0       )| pll3 configuration   |
| 0x34|[PLL3_CFG1](#PLL3_CFG1       )| pll3 configuration   |
| 0x38|[PLL3_CTL](#PLL3_CTL         )| pll3 configuration   |
| 0x3C|[PLL3_STAT](#PLL3_STAT       )| pll3 status          |

clock configuration register base address: refet to [CMU base addrss](#cmu_base)
Table 2-2-9 clk configure

| Offset | Register | description |
| ------ | -------- | ----------- |
| 0x0  |[CPU0_CLK_CFG](#CPU0_CLK_CFG                  )| cpu0 clk configuration  |
| 0x4  |[CPU1_CLK_CFG](#CPU1_CLK_CFG                  )| cpu1 clk cofiguration   |
| 0x8  |[ai_CLK_CFG](#ai_CLK_CFG                      )| ai clk cofiguration     |
| 0xc  |[vpu_CLK_CFG](#vpu_CLK_CFG                    )| vpu clk cofiguration   |
| 0x10 |[pmu_CLK_CFG](#pmu_CLK_CFG                    )| pmu clk cofiguration   |
| 0x18 |[hs_CLKen_CFG](#hs_CLKen_CFG                  )| high speed system clk cofiguration   |
| 0x1c |[hs_SDCLK_CFG](#hs_SDCLK_CFG                  )| SD clk cofiguration   |
| 0x20 |[hs_SPI_CFG](#hs_SPI_CFG                      )| SPI clk cofiguration   |
| 0x24 |[LS_CLKEN_CFG0](#LS_CLKEN_CFG0                )| low speed system clk cofiguration   |
| 0x28 |[LS_CLKEN_CFG1](#LS_CLKEN_CFG1                )| low speed system clk cofiguration   |
| 0x2c |[UART_I2C_CLKDIV_CFG](#UART_I2C_CLKDIV_CFG    )| low speed uart, iic clock divider configuration |
| 0x30 |[LS_CLKDIV_CFG](#LS_CLKDIV_CFG                )| low speed clk divider configuration |
| 0x34 |[AUDIO_CLKDIV_CFG](#AUDIO_CLKDIV_CFG          )| audio clk divider cofiguration   |
| 0x38 |[CODEC_ADC_MCLKDIV_CFG](#CODEC_ADC_MCLKDIV_CFG)| audio codec adc clk divider cofiguration   |
| 0x3c |[CODEC_DAC_MCLKDIV_CFG](#CODEC_DAC_MCLKDIV_CFG)| audio codec dac clk divider cofiguration   |
| 0x40 |[PDM_CLKDIV_CFG0](#PDM_CLKDIV_CFG0            )| pdm clk divider cofiguration   |
| 0x44 |[PDM_CLKDIV_CFG1](#PDM_CLKDIV_CFG1            )| pdm clk divider cofiguration   |
| 0x50 |[SYSCTL_CLKEN_CFG](#SYSCTL_CLKEN_CFG          )| sys ctrl clk cofiguration   |
| 0x54 |[TIMER_CLK_CFG](#TIMER_CLK_CFG                )| timer clk cofiguration   |
| 0x58 |[SYSCTL_CLK_DIV_CFG](#SYSCTL_CLK_DIV_CFG      )| sys ctl clk divider cofiguration   |
| 0x5c |[shrm_CLK_CFG](#shrm_CLK_CFG                  )| share memory system clk cofiguration   |
| 0x60 |[DDR_CLK_CFG](#DDR_CLK_CFG                    )| DDR system clk cofiguration   |
| 0x64 |[ISP_CLKEN_CFG](#ISP_CLKEN_CFG                )| ISP clk cofiguration   |
| 0x68 |[ISP_CLKDIV_CFG](#ISP_CLKDIV_CFG              )| ISP clk divider cofiguration   |
| 0x6c |[MCLK_CFG](#MCLK_CFG                          )| MCLK clk cofiguration   |
| 0x70 |[DPU_CLK_CFG](#DPU_CLK_CFG                    )| DPU clk cofiguration   |
| 0x74 |[VO_CLK_CFG](#VO_CLK_CFG                      )| display clk cofiguration   |
| 0x78 |[DISP_CLK_DIV](#DISP_CLK_DIV                  )| display clk divider cofiguration   |
| 0x80 |[SEC_CLK_DIV](#SEC_CLK_DIV                    )| security clk divider cofiguration   |
| 0x100|[USB_TEST_CLK_DIV](#USB_TEST_CLK_DIV          )| usb test clk divider cofiguration   |
| 0x104|[DPHY_TEST_CLK_DIV](#DPHY_TEST_CLK_DIV        )| MIPI dphy test clk divider cofiguration   |

### 2.2.5 Register description

 <a id=PLL0_CFG0></a>PLL0_CFG0

  Offset=0x0, Total Reset Value: 0x0102_018f, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|27:24 |RW |pll0_out_div |PLL 0 VCO output clock post division ratio.  It is strongly suggested not to modify this value.<br>0x0: 1/1 division;   0x1: 1/2 division;   0x2: 1/3 division;<br>0x3: 1/4 division;   . . . . . .;   0xF: 1/16 division.|0x1|
|21:16 |RW |pll0_ref_div |PLL 0 reference clock path division ratio.<br>0x0: 1/1 division;   0x1: 1/2 division;   0x2: 1/3 division;<br>0x3: 1/4 division;   . . . . . .;   0x3F: 1/64 division.                      |0x2|
|12:0 |RW |pll0_fb_div |PLL 0 feedback path clock division ratio.<br>0x0: 1/1 division;   0x1: 1/2 division;   0x2: 1/3 division;<br>0x3: 1/4 division;   . . . . . .;   0xFFF: 1/4096 division;<br>Other values: forbidden.                      |0x18f|

 <a id=PLL0_CFG1></a>PLL0_CFG1

  Offset=0x4, Total Reset Value: 0x0002_00c7, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|19 |RW |pll0_bypass |PLL 0 bypass mode enable control bit.  When bypass mode, reference clock is directly bypass to PLL output clock.<br>0x0: disable PLL bypass mode;<br>0x1: enable PLL bypass mode.          |0x0|
|18 |RW |pll0_test |PLL 0 test mode enable control bit.<br>0x0: disable PLL test mode;<br>0x1: enable PLL test mode.          |0x0|
|17 |RW |pll0_ensat |PLL 0 saturation behavior enable control bit.  Enabling saturation behavior can ensures analog circuits being biased at a optimal value.  It's strongly recommended to set this bit to '1'.<br>0x0: disable PLL saturation behavior;<br>0x1: enable PLL saturation behavior.  |0x1|
|16 |RW |pll0_fasten |PLL 0 Fast locking circuit enable control bit.  When this bit is set to '1', PLL output clock can reach lock state within far less time.  It's strongly recommended to set this bit to '0'.<br>0x0: disable PLL fast locking circuit;<br>0x1: enable PLL fast locking circuit.|0x0|
|11:0 |RW |pll0_bwadj |PLL 0 Bandwidth Adjustment parameter. The bandwdith can affect the quality of VCO output clock. The recommended value for this field is FBK_DIV/2.<br>Valid values range from 0 to 0xFFF.                                |0xc7|

<a id=PLL0_CTL></a>PLL0_CTL

  Offset=0x8, Total Reset Value: 0x0000_0034, Write_enable=yes

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|11:4 |RW |pll0_lock_tim |The time required for PLL 0 to reach lock state.  The time unit for this timer is a cycle of 32Khz clock, about 31.25 us.<br>N: N+1 time unit|0x3|
|2 |RW |pll0_clk_oe |PLL1 VCO output clock enable control bit.<br>0x0: Disable VCO output clock;<br>0x1: Enable VCO output clock;                                 |0x1|
|1 |W1T |pll0_init |PLL 0 initialization trigger bit.<br>0x0: no operation;<br>0x1: start PLL initialization sequence.             |0x0|
|0 |W1T |pll0_pwrdwn |PLL 0 go power-down mode trigger bit.<br>0x0: no operation;<br>0x1: put PLL 0 into power-down mode.            |0x0|

 <a id=PLL0_STAT></a>PLL0_STAT

  Offset=0xC, Total Reset Value: 0x0000_0021, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|5:4 |RO |pll0_fsm_stat |PLL 0 controlling FSM current status.<br>0x0: PLL FSM is in POWER_DOWN state;<br>0x1: PLL FSM is in RESET_PLL state;<br>0x3: PLL FSM is in WAIT_LOCK state;<br>0x2: PLL FSM is in PLL_READY state;|0x0|
|2 |RO |pll0_fb_slip |This is the feedback clock path frequency/phase slip status.<br>0x0: PLL working OK;<br>0x1: There are frequency or phase slip on feedback clock.                   |0x0|
|1 |RO |pll0_ref_slip |This is the reference clock path frequency/phase slip status.<br>0x0: PLL working OK;<br>0x1: There are frequency or phase slip on reference clock.                 |0x0|
|0 |RO |pll0_lock |PLL 0 current lock status.<br>0x0: PLL not in lock state;<br>0x1: PLL in lock state.    |0x0|

 <a id=PLL1_CFG0></a>PLL1_CFG0

  Offset=0x10, Total Reset Value: 0x0000_0062, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|27:24 |RW |pll1_out_div |PLL 1 VCO output clock post division ratio.  It is strongly suggested not to modify this value.<br>0x0: 1/1 division;   0x1: 1/2 division;   0x2: 1/3 division;<br>0x3: 1/4 division;   . . . . . .;   0xF: 1/16 division.|0x0|
|21:16 |RW |pll1_ref_div |PLL 1 reference clock path division ratio.<br>0x0: 1/1 division;   0x1: 1/2 division;   0x2: 1/3 division;<br<br>0x3: 1/4 division;   . . . . . .;   0x3F: 1/64 division.                   |0x0|
|12:0 |RW |pll1_fb_div |PLL 1 feedback path clock division ratio.<br>0x0: 1/1 division;   0x1: 1/2 division;   0x2: 1/3 division;<br><br>x3: 1/4 division;   . . . . . .;   0xFFF: 1/4096 division;<br>Other values: forbidden.                   |0x62|

 <a id=PLL1_CFG1></a>PLL1_CFG1

  Offset=0x14, Total Reset Value: 0x0002_0031, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|19 |RW |pll1_bypass |PLL 1 bypass mode enable control bit.  When bypass mode, reference clock is directly bypass to PLL output clock.<br>0x0: disable PLL bypass mode;<br>0x1: enable PLL bypass mode.          |0x0|
|18 |RW |pll1_test |PLL 1 test mode enable control bit.<br>0x0: disable PLL test mode;<br>0x1: enable PLL test mode.          |0x0|
|17 |RW |pll1_ensat |PLL 1 saturation behavior enable control bit.  Enabling saturation behavior can ensures analog circuits being biased at a optimal value.  It's strongly recommended to set this bit to '1'.<br>0x0: disable PLL saturation behavior;<br>0x1: enable PLL saturation behavior.  |0x1|
|16 |RW |pll1_fasten |PLL 1 Fast locking circuit enable control bit.  When this bit is set to '1', PLL output clock can reach lock state within far less time.  It's strongly recommended to set this bit to '0'.<br>0x0: disable PLL fast locking circuit;<br>0x1: enable PLL fast locking circuit.|0x0|
|11:0 |RW |pll1_bwadj |PLL 1 Bandwidth Adjustment parameter. The bandwdith can affect the quality of VCO output clock. The recommended value for this field is FBK_DIV/2.<br>Valid values range from 0 to 0xFFF.                                |0x31|

 <a id=PLL1_CTL></a>PLL1_CTL

  Offset=0x18, Total Reset Value: 0x0000_0034, Write_enable=yes

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|11:4 |RW |pll1_lock_tim |The time required for PLL 1 to reach lock state.  The time unit for this timer is a cycle of 32Khz clock, about 31.25us.<br>N: N+1 time unit|0x3|
|2 |RW |pll1_clk_oe |PLL1 VCO output clock enable control bit.<br>0x0: Disable VCO output clock;<br>0x1: Enable VCO output clock;                                |0x1|
|1 |W1T |pll1_init |PLL 1 initialization trigger bit.<br>0x0: no operation;<br>0x1: start PLL initialization sequence.            |0x0|
|0 |W1T |pll1_pwrdwn |PLL 1 go power-down mode trigger bit.<br>0x0: no operation;<br>0x1: put PLL 1 into power-down mode.           |0x0|

 <a id=PLL1_STAT></a>PLL1_STAT

  Offset=0x1C, Total Reset Value: 0x0000_0021, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|5:4 |RO |pll1_fsm_stat |PLL1 controlling FSM current status.<br>0x0: PLL FSM is in POWER_DOWN state;<br>0x1: PLL FSM is in RESET_PLL state;<br>0x3: PLL FSM is in WAIT_LOCK state;<br>0x2: PLL FSM is in PLL_READY state;|0x0|
|2 |RO |pll1_fb_slip |This is the feedback clock path frequency/phase slip status.<br>0x0: PLL working OK;<br>0x1: There are frequency or phase slip on feedback clock.                  |0x0|
|1 |RO |pll1_ref_slip |This is the reference clock path frequency/phase slip status.<br>0x0: PLL working OK;<br>0x1: There are frequency or phase slip on reference clock.                |0x0|
|0 |RO |pll1_lock |PLL 1 current lock status.<br>0x0: PLL not in lock state;<br>0x1: PLL in lock state.   |0x0|

 <a id=PLL2_CFG0></a>PLL2_CFG0

  Offset=0x20, Total Reset Value: 0x0007_0378, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|27:24 |RW |pll2_out_div |PLL 2 VCO output clock post division ratio.  It is strongly suggested not to modify this value.<br>0x0: 1/1 division;   0x1: 1/2 division;   0x2: 1/3 division;<br>0x3: 1/4 division;   . . . . . .;   0xF: 1/16 division.|0x0|
|21:16 |RW |pll2_ref_div |PLL 2 reference clock path division ratio.<br>0x0: 1/1 division;   0x1: 1/2 division;   0x2: 1/3 division;<br>0x3: 1/4 division;   . . . . . .;   0x3F: 1/64 division.                      |0x7|
|12:0 |RW |pll2_fb_div |PLL 2 feedback path clock division ratio.<br>0x0: 1/1 division;   0x1: 1/2 division;   0x2: 1/3 division;<br>0x3: 1/4 division;   . . . . . .;   0xFFF: 1/4096 division;<br>Other values: forbidden.                      |0x378|

 <a id=PLL2_CFG1></a>PLL2_CFG1

  Offset=0x24, Total Reset Value: 0x0002_01bb, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|19 |RW |pll2_bypass |PLL 2 bypass mode enable control bit.  When bypass mode, reference clock is directly bypass to PLL output clock.<br>0x0: disable PLL bypass mode;<br>0x1: enable PLL bypass mode.          |0x0|
|18 |RW |pll2_test |PLL 2 test mode enable control bit.<br>0x0: disable PLL test mode;<br>0x1: enable PLL test mode.          |0x0|
|17 |RW |pll2_ensat |PLL 2 saturation behavior enable control bit.  Enabling saturation behavior can ensures analog circuits being biased at a optimal value.  It's strongly recommended to set this bit to '1'.<br>0x0: disable PLL saturation behavior;<br>0x1: enable PLL saturation behavior.  |0x1|
|16 |RW |pll2_fasten |PLL 2 Fast locking circuit enable control bit.  When this bit is set to '1', PLL output clock can reach lock state within far less time.  It's strongly recommended to set this bit to '0'.<br>0x0: disable PLL fast locking circuit;<br>0x1: enable PLL fast locking circuit.|0x0|
|11:0 |RW |pll2_bwadj |PLL 2 Bandwidth Adjustment parameter. The bandwdith can affect the quality of VCO output clock. The recommended value for this field is FBK_DIV/2.<br>Valid values range from 0 to 0xFFF.                                |0x1bb|

 <a id=PLL2_CTL></a>PLL2_CTL

  Offset=0x28, Total Reset Value: 0x0000_0034, Write_enable=yes

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|11:4 |RW |pll2_lock_tim |The time required for PLL 2 to reach lock state.  The time unit for this timer is a cycle of 32Khz clock, about 31.25us.<br>N: N+1 time unit|0x3|
|2 |RW |pll2_clk_oe |PLL2 VCO output clock enable control bit.<br>0x0: Disable VCO output clock;<br>0x1: Enable VCO output clock;                                |0x1|
|1 |W1T |pll2_init |PLL 2 initialization trigger bit.<br>0x0: no operation;<br>0x1: start PLL initialization sequence.            |0x0|
|0 |W1T |pll2_pwrdwn |PLL 2 go power-down mode trigger bit.<br>0x0: no operation;<br>0x1: put PLL 0 into power-down mode.           |0x0|

 <a id=PLL2_STAT></a>PLL2_STAT

  Offset=0x2C, Total Reset Value: 0x0000_0021, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|5:4 |RO |pll2_fsm_stat |PLL 2 controlling FSM current status.<br>0x0: PLL FSM is in POWER_DOWN state;<br>0x1: PLL FSM is in RESET_PLL state;<br>0x3: PLL FSM is in WAIT_LOCK state;<br>0x2: PLL FSM is in PLL_READY state;|0x0|
|2 |RO |pll2_fb_slip |This is the feedback clock path frequency/phase slip status.<br>0x0: PLL working OK;<br>0x1: There are frequency or phase slip on feedback clock.                   |0x0|
|1 |RO |pll2_ref_slip |This is the reference clock path frequency/phase slip status.<br>0x0: PLL working OK;<br>0x1: There are frequency or phase slip on reference clock.                 |0x0|
|0 |RO |pll2_lock |PLL 2 current lock status.<br>0x0: PLL not in lock state;<br>0x1: PLL in lock state.    |0x0|

 <a id=PLL3_CFG0></a>PLL3_CFG0

  Offset=0x30, Total Reset Value: 0x0102_018f, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|27:24 |RW |pll3_out_div |PLL 3 VCO output clock post division ratio.  It is strongly suggested not to modify this value.<br>0x0: 1/1 division;   0x1: 1/2 division;   0x2: 1/3 division;<br>0x3: 1/4 division;   . . . . . .;   0xF: 1/16 division.|0x1|
|21:16 |RW |pll3_ref_div |PLL 3 reference clock path division ratio.<br>0x0: 1/1 division;   0x1: 1/2 division;   0x2: 1/3 division;<br>0x3: 1/4 division;   . . . . . .;   0x3F: 1/64 division.                      |0x2|
|12:0 |RW |pll3_fb_div |PLL 3 feedback path clock division ratio.<br>0x0: 1/1 division;   0x1: 1/2 division;   0x2: 1/3 division;<br>0x3: 1/4 division;   . . . . . .;   0xFFF: 1/4096 division;<br>Other values: forbidden.                      |0x18f|

 <a id=PLL3_CFG1></a>PLL3_CFG1

  Offset=0x34, Total Reset Value: 0x0002_00c7, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|19 |RW |pll3_bypass |PLL 3 bypass mode enable control bit.  When bypass mode, reference clock is directly bypass to PLL output clock.<br>0x0: disable PLL bypass mode;<br>0x1: enable PLL bypass mode.          |0x0|
|18 |RW |pll3_test |PLL 3 test mode enable control bit.<br>0x0: disable PLL test mode;<br>0x1: enable PLL test mode.          |0x0|
|17 |RW |pll3_ensat |PLL 3 saturation behavior enable control bit.  Enabling saturation behavior can ensures analog circuits being biased at a optimal value.  It's strongly recommended to set this bit to '1'.<br>0x0: disable PLL saturation behavior;<br>0x1: enable PLL saturation behavior.  |0x1|
|16 |RW |pll3_fasten |PLL 3 Fast locking circuit enable control bit.  When this bit is set to '1', PLL output clock can reach lock state within far less time.  It's strongly recommended to set this bit to '0'.<br>0x0: disable PLL fast locking circuit;<br>0x1: enable PLL fast locking circuit.|0x0|
|11:0 |RW |pll3_bwadj |PLL 3 Bandwidth Adjustment parameter. The bandwdith can affect the quality of VCO output clock. The recommended value for this field is FBK_DIV/2.<br>Valid values range from 0 to 0xFFF.                                |0xc7|

 <a id=PLL3_CTL></a>PLL3_CTL

  Offset=0x38, Total Reset Value: 0x0000_0074, Write_enable=yes

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|11:4 |RW |pll3_lock_tim |The time required for PLL 3 to reach lock state.  The time unit for this timer is a cycle of 32Khz clock, about 31.25us.<br>N: N+1 time unit|0x7|
|2 |RW |pll3_clk_oe |PLL3 VCO output clock enable control bit.<br>0x0: Disable VCO output clock;<br>0x1: Enable VCO output clock;                                |0x1|
|1 |W1T |pll3_init |PLL 3 initialization trigger bit.<br>0x0: no operation;<br>0x1: start PLL initialization sequence.            |0x0|
|0 |W1T |pll3_pwrdwn |PLL 3 go power-down mode trigger bit.<br>0x0: no operation;<br>0x1: put PLL 1 into power-down mode.           |0x0|

 <a id=PLL3_STAT></a>PLL3_STAT

  Offset=0x3C, Total Reset Value: 0x0000_0021, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|5:4 |RO |pll3_fsm_stat |PLL3 controlling FSM current status.<br>0x0: PLL FSM is in POWER_DOWN state;<br>0x1: PLL FSM is in RESET_PLL state;<br>0x3: PLL FSM is in WAIT_LOCK state;<br>0x2: PLL FSM is in PLL_READY state;|0x0|
|2 |RO |pll3_fb_slip |This is the feedback clock path frequency/phase slip status.<br>0x0: PLL working OK;<br>0x1: There are frequency or phase slip on feedback clock.                  |0x0|
|1 |RO |pll3_ref_slip |This is the reference clock path frequency/phase slip status.<br>0x0: PLL working OK;<br>0x1: There are frequency or phase slip on reference clock.                |0x0|
|0 |RO |pll3_lock |PLL 3 current lock status.<br>0x0: PLL not in lock state;<br>0x1: PLL in lock state.   |0x0|

 <a id=CPU0_CLK_CFG></a>CPU0_CLK_CFG

  Offset=0x0, Total Reset Value: 0x0000_e65f, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|31 |W1T |cpu0_core_clk_root_gdiv_upd |1: configure                          |0x0|
|17:15 |RW |cpu_pclk_div                 |Cpu0, cpu1, tdi apb clock divider. Clock source pll0_oclk_div4, N: N-1 divider, 0: bypass  |0x1|
|14 |RW |tdi_pclk_en                 |1: tdi pclk enable                    |0x1|
|13 |RW |cpu0_pclk_enable         |1: cpu0 apb clock enable              |0x1|
|12:10 |RW |cpu0_pliclk_div         |N: N+1 divider, 0: bypass             |0x1|
|9 |RW |cpu0_pliclk_enable         |1: cpu0 pliclk enable                 |0x1|
|8:6 |RW |cpu0_aclk_div                 |N: N+1 divider                        |0x1|
|4:1 |RW |cpu0_core_clk_root_div         |Cpu0 clock diverer parameter<br>0:1 /16 Pll0/2, 1:2/16 PLL0/2,  2:3/16 PLL0/2? 15: PLL0/2|0xf|
|0 |RW |cpu0_core_clk_enable         |cpu0 core clock enable                |0x1|

 <a id=CPU1_CLK_CFG></a>CPU1_CLK_CFG

  Offset=0x4, Total Reset Value: 0x0009_900d, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|31 |W1T |cpu1_core_clk_div_upd |1: configure                |0x0|
|19 |RW |cpu1_pclk_enable |1: cpu1 apb clock enalbe    |0x1|
|18:16 |RW |cpu1_pliclk_div |N: cpu1_core_clk/(N+1)      |0x1|
|15 |RW |cpu1_pliclk_enable |1: cpu1 pliclk enable       |0x1|
|14:12 |RW |cpu1_aclk_div         |N: cpu1_core_clk/(N+1)      |0x1|
|5:3 |RW |cpu1_core_clk_root_div |N: (N+1) divider.           |0x1|
|2:1 |RW |cpu1_core_clk_sel |0:select clock from pll1_oclk_div2, 1: select clock from pll3_oclk,2: select clock from pll0_oclk<br>Default: 1|0x2|
|0 |RW |cpu1_core_clk_enable |1: cpu1 core clock enable                                 |0x1|

 <a id=ai_CLK_CFG></a>ai_CLK_CFG

  Offset=0x8, Total Reset Value: 0x0000_043d, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|31 |W1T |ai_clk_div_upd |1: configure    |0x0|
|10 |RW |ai_aclk_enable |1: ai axi clock enable                        |0x1|
|5:3 |RW |ai_clk_cdiv |N: (N+1) divider.                             |0x7|
|2 |RW |ai_clk_sel |Ai core clock selection.<br>0:select clock from pll1_oclk_div2, 1: select clock from pll3_oclk_div2|0x1|
|0 |RW |ai_clk_enable |1: ai core clock enable                       |0x1|

 <a id=vpu_CLK_CFG></a>vpu_CLK_CFG

  Offset=0xc, Total Reset Value: 0x0000_0c7f, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|31 |W1T |vpu_clk_gdiv_upd |1: configure                          |0x0|
|14:11 |RW |vpu_cfgclk_root_div |VPU cfgclk divider. N: (N+1) divider. |0x1|
|10 |RW |vpu_cfgclk_enable |1:cpu cfgclk enable                   |0x1|
|9:6 |RW |vpu_aclk_root_div |N: (N+1) divider.                     |0x1|
|5 |RW |vpu_aclk_enable |1: vpu axi clock enable               |0x1|
|4:1 |RW |vpu_clk_div         |N: (N+1)/16 divid of source clock     |0xf|
|0 |RW |vpu_clk_en         |1: vpu core clock enable              |0x1|

 <a id=pmu_CLK_CFG></a>pmu_CLK_CFG

  Offset=0x10, Total Reset Value: 0x0000_0001, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|0 |RW |pmu_clk_en |1: pmu clk enable  |0x1|

 <a id=hs_CLKen_CFG></a>hs_CLKen_CFG

  Offset=0x18, Total Reset Value: 0x7f7f_ffff, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|30 |RW |ssi2_aclk_enable |Ssi2 axi clock enable. 1'b1:  clock enable, 1'b0 clock disable        |0x1|
|29 |RW |ssi1_aclk_enable |Ssi1 axi clock enable. 1'b1:  clock enable, 1'b0 clock disable        |0x1|
|28 |RW |qspi_aclk_enable |Qspi axi clock enable. 1'b1:  clock enable, 1'b0 clock disable        |0x1|
|27 |RW |ssi0_aclk_enable |OSPI axi clock enalbe. 1'b1:  clock enable, 1'b0 clock disable        |0x1|
|26 |RW |ssi2_clk_enable |ssi2 core clock enable. 1:  clock enable, 1'b0 clock disable          |0x1|
|25 |RW |ssi1_clk_enable |ssi1 core clock enable. 1'b1:  clock enable, 1'b0 clock disable       |0x1|
|24 |RW |ssi0_clk_enable |ospi core clock enable. 1'b1:  clock enable, 1'b0 clock disable       |0x1|
|23 |RW |usb_refclk_sel         |1: 50M, 0: 24M   |0x0|
|22 |RW |usb1_refclk_enable |Usb reference clock enable . 1'b1:  clock enable, 1'b0 clock disable  |0x1|
|21 |RW |usb0_refclk_enable |Usb reference clock enable .1'b1:  clock enable, 1'b0 clock disable   |0x1|
|20 |RW |sd1_tmclk_enable |Sd1 tmclk enable. 1'b1:  clock enable, 1'b0 clock disable             |0x1|
|19 |RW |sd1_cclk_enable |Sd1 card clock enable. 1'b1:  clock enable, 1'b0 clock disable        |0x1|
|18 |RW |sd1_bclk_enable |Sd1 base clock enable. 1'b1:  clock enable, 1'b0 clock disable        |0x1|
|17 |RW |sd1_aclk_enable |Sd1 axi clock enable. 1'b1:  clock enable, 1'b0 clock disable         |0x1|
|16 |RW |sd0_tmclk_enable |Sd0 tmclk enable. 1'b1:  clock enable, 1'b0 clock disable             |0x1|
|15 |RW |sd0_cclk_enable |Sd0 card clock enable. 1'b1:  clock enable, 1'b0 clock disable        |0x1|
|14 |RW |sd0_bclk_enable |Sd0 base clock enable. 1'b1:  clock enable, 1'b0 clock disable        |0x1|
|13 |RW |sd0_aclk_enable |Sd0 axi clock enable. 1'b1:  clock enable, 1'b0 clock disable         |0x1|
|12 |RW |sd_tmclk_enable |Sd0 and sd1 tmclk enable. 1'b1:  clock enable, 1'b0 clock disable     |0x1|
|11 |RW |sd_cclk_enable         |Sd0 and sd1 card clock enable. 1'b1:  clock enable, 1'b0 clock disable|0x1|
|10 |RW |sd_bclk_enable         |Sd0 and sd1 base clock enable. 1'b1:  clock enable, 1'b0 clock disable|0x1|
|9 |RW |sd_aclk_enable         |Sd0 and sd1 axi clock enable. 1'b1:  clock enable, 1'b0 clock disable |0x1|
|8 |RW |ssi2_hclk_enable |Ssi2 ahb clock enable. 1'b1:  clock enable, 1'b0 clock disable        |0x1|
|7 |RW |ssi1_hclk_enable |Ssi1 ahb clock enable. 1'b1:  clock enable, 1'b0 clock disable        |0x1|
|6 |RW |ssi0_hclk_enable |Ssi0 ahb clock enable. 1'b1:  clock enable, 1'b0 clock disable        |0x1|
|5 |RW |usb1_hclk_enable |Usb1 ahb clock enable,. 1'b1:  clock enable, 1'b0 clock disable       |0x1|
|4 |RW |usb0_hclk_enable |Usb0 ahb clock enable,.1'b1:  clock enable, 1'b0 clock disable        |0x1|
|3 |RW |sd1_hclk_enable |sd1 ahb clock enable,.1'b1:  clock enable, 1'b0 clock disable         |0x1|
|2 |RW |sd0_hclk_enable |sd0 ahb clock enable,.1'b1:  clock enable, 1'b0 clock disable         |0x1|
|1 |RW |hs_hclk_high_enable |hi_sys hclk_high enalb.e 1'b1:  clock enable, 1'b0 clock disable      |0x1|
|0 |RW |hs_hclk_enable         |hi_sys ahb clock enable. 1'b1:  clock enable, 1'b0 clock disable      |0x1|

 <a id=hs_SDCLK_CFG></a>hs_SDCLK_CFG

  Offset=0x1c, Total Reset Value: 0x000b_9248, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|31 |W1T |sd_aclk_root_cdiv_upd |1: configure     |0x0|
|19:15 |RW |sd_tmclk_div         |Sd tmclk divider. N: (N+1) divider.            |0x17|
|14:12 |RW |sd_cclk_div         |Sd card clock divider. N: (N+1) divider. Sd0、sd1 cclk is divided from this clock.      |0x1|
|11:9 |RW |sd_bclk_div         |Sd base cock divider. N: (N+1) divider.        |0x1|
|8:6 |RW |sd_aclk_root_div |Sd axi clock divider. N: (N+1) divider.        |0x1|
|5:3 |RW |hs_hclk_div         |hi_sys ahb clock divider. N: (N+1) divider.    |0x1|
|2:0 |RW |hs_hclk_high_root_div |hi_sys hs_hclk_high divider. N: (N+1) divider. |0x0|

 <a id=hs_SPI_CFG></a>hs_SPI_CFG

  Offset=0x20, Total Reset Value: 0x0003_9048, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|31 |W1T |ssi0_aclk_root_cdiv_upd |1: configure                    |0x0|
|18 |RW |ssi0_clk_sel                 |ssi0_clk divider source select.<br>0: select pll0_oclk_div2, 1: select pll2_oclk_div4|0x0|
|17:15 |RW |usb_refclk_50m_div         |usb reference clock divider. N: N+1 divide             |0x7|
|14:12 |RW |qspi_aclk_root_div         |qspi axi clock divider. N: N+1 divide                  |0x1|
|11:9 |RW |ssi0_aclk_div                 |ssi0 axi clock divider. N: N+1 divide                  |0x0|
|8:6 |RW |ssi2_clk_div                 |ssi2 core clock diveder. N: N+1 divide                 |0x1|
|5:3 |RW |ssi1_clk_div                 |ssi1 core clock diveder. N: N+1 divide                 |0x1|

 <a id=LS_CLKEN_CFG0></a>LS_CLKEN_CFG0

  Offset=0x24, Total Reset Value: 0xffff_ffff, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|31 |RW |pdm_clk_enable         |pdm clock enable. 1'b1:  clock enable, 1'b0 clock disable|0x1|
|30 |RW |codec_mclk_dac_enable |1'b1:  clock enable, 1'b0 clock disable                  |0x1|
|29 |RW |codec_mclk_adc_enable |1'b1:  clock enable, 1'b0 clock disable                  |0x1|
|28 |RW |aud_dev_clk_enable |1: audio clock enable.     |0x1|
|27 |RW |gpio_dbclk_enable |1: gpio debounce clock enable                            |0x1|
|26 |RW |adc_clk_enable         |1: adc clock enable        |0x1|
|25 |RW |i2c4_clk_enable |1: i2c4 clock enable       |0x1|
|24 |RW |i2c3_clk_enable |1: i2c3 clock enable       |0x1|
|23 |RW |i2c2_clk_enable |1: i2c2 clock enable       |0x1|
|22 |RW |i2c1_clk_enable |1: i2c1 clock enable       |0x1|
|21 |RW |i2c0_clk_enable |1: i2c0 clock enable       |0x1|
|20 |RW |uart4_clk_enable |1: uart4 clock enable      |0x1|
|19 |RW |uart3_clk_enable |1: uart3 clock enable      |0x1|
|18 |RW |uart2_clk_enable |1: uart2 clock enable      |0x1|
|17 |RW |uart1_clk_enable |1: uart1 clock enable      |0x1|
|16 |RW |uart0_clk_enable |1: uart0 clock enable      |0x1|
|15 |RW |adc_pclk_enable |1: adc apb clock enable    |0x1|
|14 |RW |codec_pclk_enable |1: codec apb clock enable                                |0x1|
|13 |RW |aud_dev_pclk_enable |1: dudio apb clock enable                                |0x1|
|12 |RW |pwm_pclk_enable |1: pwm apb clock enable    |0x1|
|11 |RW |gpio_pclk_enable |1: gpio apb clock enable                                 |0x1|
|10 |RW |i2c4_pclk_enable |1: i2c4 apb clock enable                                 |0x1|
|9 |RW |i2c3_pclk_enable |1: i2c3 apb clock enable                                 |0x1|
|8 |RW |i2c2_pclk_enable |1: i2c2 apb clock enable                                 |0x1|
|7 |RW |i2c1_pclk_enable |1: i2c1 apb clock enable                                 |0x1|
|6 |RW |i2c0_pclk_enable |1: i2c0 apb clock enable                                 |0x1|
|5 |RW |uart4_pclk_enable |1: uart4 apb clock enable                                |0x1|
|4 |RW |uart3_pclk_enable |1: uart3 apb clock enable                                |0x1|
|3 |RW |uart2_pclk_enable |1: uart2 apb clock enable                                |0x1|
|2 |RW |uart1_pclk_enable |1: uart1 apb clock enable                                |0x1|
|1 |RW |uart0_pclk_enable |1: uart0 apb clock enable                                |0x1|
|0 |RW |ls_pclk_enable         |1: all low sys apb clock enable                          |0x1|

 <a id=LS_CLKEN_CFG1></a>LS_CLKEN_CFG1

  Offset=0x28, Total Reset Value: 0x0000_00ff, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|7 |RW |jamlink3_pclk_enable |jamlink3 apb clock enable. 1'b1:  clock enable, 1'b0 clock disable|0x1|
|6 |RW |jamlink2_pclk_enable |jamlink2 apb clock enable. 1'b1:  clock enable, 1'b0 clock disable|0x1|
|5 |RW |jamlink1_pclk_enable |jamlink1 apb clock enable. 1'b1:  clock enable, 1'b0 clock disable|0x1|
|4 |RW |jamlink0_pclk_enable |jamlink0 apb clock enable. 1'b1:  clock enable, 1'b0 clock disable|0x1|
|3 |RW |jamlink3_CO_enable |jamlink3 CO enable. 1'b1:  clock enable, 1'b0 clock disable       |0x1|
|2 |RW |jamlink2_CO_enable |jamlink2 CO enable. 1'b1:  clock enable, 1'b0 clock disable       |0x1|
|1 |RW |jamlink1_CO_enable |jamlink1 CO enable. 1'b1:  clock enable, 1'b0 clock disable       |0x1|
|0 |RW |jamlink0_CO_enable |jamlink0 CO enable. 1'b1:  clock enable, 1'b0 clock disable       |0x1|

 <a id=UART_I2C_CLKDIV_CFG></a>UART_I2C_CLKDIV_CFG

  Offset=0x2c, Total Reset Value: 0x1b6d_9249, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|31 |W1T |i2c0_clk_cdiv_upd |1: configure                           |0x0|
|29:27 |RW |i2c4_clk_div         |i2c4 core clock divider. N: N+1 divide |0x3|
|26:24 |RW |i2c3_clk_div         |i2c3 core clock divider. N: N+1 divide |0x3|
|23:21 |RW |i2c2_clk_div         |i2c2 core clock divider. N: N+1 divide |0x3|
|20:18 |RW |i2c1_clk_div         |i2c1 core clock divider. N: N+1 divide |0x3|
|17:15 |RW |i2c0_clk_div         |i2c0 core clock divider. N: N+1 divide |0x3|
|14:12 |RW |uart4_sclk_div         |uart4 core clock divider. N: N+1 divide|0x1|
|11:9 |RW |uart3_sclk_div         |uart3 core clock divider. N: N+1 divide|0x1|
|8:6 |RW |uart2_sclk_div         |uart2 core clock divider. N: N+1 divide|0x1|
|5:3 |RW |uart1_sclk_div         |uart1 core clock divider. N: N+1 divide|0x1|
|2:0 |RW |uart0_sclk_div         |uart0 core clock divider. N: N+1 divide|0x1|

 <a id=LS_CLKDIV_CFG></a>LS_CLKDIV_CFG

  Offset=0x30, Total Reset Value: 0x01dd_a0c3, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|31 |W1T |jamlink_CO_cdiv_upd |1: configure                             |0x0|
|30:23 |RW |jamlink_CO_div         |jamlink clock divider. N: 2(N+1) divide  |0x3|
|22:13 |RW |gpio_dbclk_div         |gpio debounce clock divider.N: N+1 divide|0x2ed|
|12:3 |RW |adc_clk_div         |adc clock divider.N: N+1 divide          |0x18|
|2:0 |RW |ls_pclk_div         |lo_sys apb clock divider. N: N+1 divide  |0x3|

 <a id=AUDIO_CLKDIV_CFG></a>AUDIO_CLKDIV_CFG

  Offset=0x34, Total Reset Value: 0x01b9_f424, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|31 |W1T |aud_dev_clk_fdiv_upd |1: configure     |0x0|
|30:16 |RW |audio_clk_step         |audio clock stup. Forexample, audio_clk: 256*44.1K, source clock: 400M, 400M/(256*44.1K) can be simplied to : 15625/441. sum is set to : 15625, step is set to 441|0x1b9|
|15:0 |RW |audio_clk_sum         |audio clock sum  |0xf424|

 <a id=CODEC_ADC_MCLKDIV_CFG></a>CODEC_ADC_MCLKDIV_CFG

  Offset=0x38, Total Reset Value: 0x006e_7d09, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|31 |W1T |codec_mclk_adc_fdiv_upd |1: configure     |0x0|
|26:14 |RW |codec_mclk_adc_step         |codec clock stup. Forexample, audio_clk: 256*44.1K, source clock: 400M, 400M/(256*44.1K) can be simplied to : 15625/441. sum is set to : 15625, step is set to 441|0x1b9|
|13:0 |RW |codec_mclk_adc_sum         |codec clock sum  |0x3d09|

 <a id=CODEC_DAC_MCLKDIV_CFG></a>CODEC_DAC_MCLKDIV_CFG

  Offset=0x3c, Total Reset Value: 0x006e_7d09, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|31 |W1T |codec_mclk_dac_fdiv_upd |1: configure     |0x0|
|26:14 |RW |codec_mclk_dac_step         |codec clock stup. Forexample, audio_clk: 256*44.1K, source clock: 400M, 400M/(256*44.1K) can be simplied to : 15625/441. sum is set to : 15625, step is set to 441|0x1b9|
|13:0 |RW |codec_mclk_dac_sum         |codec clock sum  |0x3d09|

 <a id=PDM_CLKDIV_CFG0></a>PDM_CLKDIV_CFG0

  Offset=0x40, Total Reset Value: 0x0000_f424, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|16:0 |RW |pdm_clk_sum |Pdm clock sum|0xf424|

 <a id=PDM_CLKDIV_CFG1></a>PDM_CLKDIV_CFG1

  Offset=0x44, Total Reset Value: 0x0000_01b9, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|31 |W1T |pdm_clk_fdiv_upd |1: configure  |0x0|
|15:0 |RW |pdm_clk_step         |Pdm clock step|0x1b9|

 <a id=SYSCTL_CLKEN_CFG></a>SYSCTL_CLKEN_CFG

  Offset=0x50, Total Reset Value: 0x003f_fffe, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|21 |RW |hdi_clk_enable      |hdi clock enable. 1'b1:  clock enable, 1'b0 clock disable         |0x1|
|20 |RW |iomux_pclk_enable |iomux apb clock enable. 1'b1:  clock enable, 1'b0 clock disable   |0x1|
|19 |RW |stc_clk_en         |time stamp clock enable . 1'b1:  clock enable, 1'b0 clock disable |0x1|
|18 |RW |timer5_clk_enable |Timer 5 core clock enable. 1'b1:  clock enable, 1'b0 clock disable|0x1|
|17 |RW |timer4_clk_enable |Timer 4 core clock enable. 1'b1:  clock enable, 1'b0 clock disable|0x1|
|16 |RW |timer3_clk_enable |Timer 3 core clock enable. 1'b1:  clock enable, 1'b0 clock disable|0x1|
|15 |RW |timer2_clk_enable |Timer 2 core clock enable. 1'b1:  clock enable, 1'b0 clock disable|0x1|
|14 |RW |timer1_clk_enable |Timer 1 core clock enable. 1'b1:  clock enable, 1'b0 clock disable|0x1|
|13 |RW |timer0_clk_enable |Timer 0 core clock enable. 1'b1:  clock enable, 1'b0 clock disable|0x1|
|12 |RW |timer5_clk_sel         |1'b1: select pulse in, 0: select pll div                          |0x1|
|11 |RW |timer4_clk_sel         |1'b1: select pulse in, 0: select pll div                          |0x1|
|10 |RW |timer3_clk_sel         |1'b1: select pulse in, 0: select pll div                          |0x1|
|9 |RW |timer2_clk_sel         |1'b1: select pulse in, 0: select pll div                          |0x1|
|8 |RW |timer1_clk_sel         |1'b1: select pulse in, 0: select pll div                          |0x1|
|7 |RW |timer0_clk_sel         |1'b1: select pulse in, 0: select pll div                          |0x1|
|6 |RW |wdt1_clk_enable |wdt1 clock enable. 1'b1:  clock enable, 1'b0 clock disable        |0x1|
|5 |RW |wdt0_clk_enable |wdt0 clock enable. 1'b1:  clock enable, 1'b0 clock disable        |0x1|
|4 |RW |mailbox_pclk_enable |mailbox apb clock enable.           |0x1|
|3 |RW |timer_pclk_enable |timer apb clock enable              |0x1|
|2 |RW |wdt1_pclk_enable |wdt1 apb clock enable               |0x1|
|1 |RW |wdt0_pclk_enable |wdt0 apb clock enable               |0x1|

 <a id=TIMER_CLK_CFG></a>TIMER_CLK_CFG

  Offset=0x54, Total Reset Value: 0x0003_ffff, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|31 |W1T |timer_clk0_cdiv_upd |1: configure                             |0x0|
|17:15 |RW |timer_clk5_div         |Timer 5 core clock divider. N: N+1 divide|0x7|
|14:12 |RW |timer_clk4_div         |Timer 4 core clock divider. N: N+1 divide|0x7|
|11:9 |RW |timer_clk3_div         |Timer 3 core clock divider. N: N+1 divide|0x7|
|8:6 |RW |timer_clk2_div         |Timer 2 core clock divider. N: N+1 divide|0x7|
|5:3 |RW |timer_clk1_div         |Timer 1 core clock divider. N: N+1 divide|0x7|
|2:0 |RW |timer_clk0_div         |Timer 0 core clock divider. N: N+1 divide|0x7|

 <a id=SYSCTL_CLK_DIV_CFG></a>SYSCTL_CLK_DIV_CFG

  Offset=0x58, Total Reset Value: 0x1efa_bef9, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|31 |W1T |sys_ctl_pclk_cdiv_upd |1: configure              |0x0|
|30:28 |RW |hdi_clk_div         |hdi core clock            |0x1|
|27:20 |RW |ts_clk_div         |temp sensor clock divider.|0xef|
|19:15 |RW |stc_clk_div         |time stamp clock divider. |0x15|
|14:9 |RW |wdt1_clk_div         |wdt1 clock divider.       |0x1f|
|8:3 |RW |wdt0_clk_div         |wdt0 clock divider.       |0x1f|

 <a id=shrm_CLK_CFG></a>shrm_CLK_CFG

  Offset=0x5c, Total Reset Value: 0x000c_7ffd, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|31 |W1T |shrm_pclk_root_div_upd     |1: configure                  |0x0|
|20:18 |RW |shrm_pclk_root_div     |apb clock divider.            |0x3|
|14 |RW |sram_clk_sel             |0: select pll0, 1: select pll3|0x1|
|13 |RW |shrm_axim_bridge_clk_en    |3 axi master bridge           |0x1|
|12 |RW |shrm_axim_clk_en     |shrm axi master clock enable  |0x1|
|11 |RW |shrm_axis_clk_en     |shrm axi slave clock enable   |0x1|
|10 |RW |sram_aclk_enable     |shrm sram clock               |0x1|
|9 |RW |nonai2d_aclk_enable     |nonai2d axi clock enable      |0x1|
|8 |RW |nonai2d_pclk_enable     |nonai 2d apb clock enable     |0x1|
|7 |RW |decompress_aclk_enable     |Decompress axi clock enable   |0x1|
|6 |RW |decompress_pclk_enable     |Decompress apb clock enable   |0x1|
|5 |RW |gsdma_aclk_enable     |Gsdma axi clock enable        |0x1|
|4 |RW |gsdma_pclk_enable     |Gsdma apb clock enable        |0x1|
|3 |RW |peri_dma_aclk_enable     |Pdma axi clock enable         |0x1|
|2 |RW |peri_dma_pclk_enable     |Pdma apb clock enable         |0x1|
|0 |RW |shrm_pclk_enable     |apb clock enable              |0x1|

 <a id=DDR_CLK_CFG></a>DDR_CLK_CFG

  Offset=0x60, Total Reset Value: 0x0000_43fd, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|31 |W1T |ddrc_core_clk_cdiv_upd |1: configure            |0x0|
|17:14 |RW |ddrc_pclk_div         |ddrc apb clock divider. N:N+1 divider |0x1|
|13:10 |RW |ddrc_core_clk_div |ddrc core clock divider. N:N+1 divider |0x0|
|9 |RW |ddrc_pclk_enable |ddrc apb clock enable   |0x1|
|8 |RW |ddr_bypasspclk_enable |clock used to bypass ddr phy pll |0x1|
|7 |RW |ddrc_axi4clk_enable |ddrc port4 clock enable |0x1|
|6 |RW |ddrc_axi3clk_enable |ddrc port3 clock enable |0x1|
|5 |RW |ddrc_axi2clk_enable |ddrc port2 clock enable |0x1|
|4 |RW |ddrc_axi1clk_enable |ddrc port1 clock enable |0x1|
|3 |RW |ddrc_axi0clk_enable |ddrc port0 clock enable |0x1|
|2 |RW |ddrc_clk_enable |ddrc core clock enable  |0x1|
|1:0 |RW |ddrc_clk_sel         |2'b0:select pll0 div2, 2'b1: select pll0 div3,2鈎2,2鈎3: select pll2_div4 |0x1|

 <a id=ISP_CLKEN_CFG></a>ISP_CLKEN_CFG

  Offset=0x64, Total Reset Value: 0x000f_ffff, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|19 |RW |isp_dw_aclk_enable |isp dewarp axi clock enable|0x1|
|18 |RW |isp_dw_hclk_enable |isp dewarp ahb clock enable|0x1|
|17 |RW |isp_mcm_clk_enable |isp mcm clock enable       |0x1|
|16 |RW |ispvse_clk_enable |isp scalar clock enable    |0x1|
|15 |RW |ispdwe_clk_enable |isp dewarp clock enable    |0x1|
|14 |RW |isp_aclk_enable |isp axi clock enable       |0x1|
|13 |RW |isp_hclk_enable |isp ahb clock enable       |0x1|
|12 |RW |isp_clk_enable         |isp core clock enable      |0x1|
|11 |RW |isp_csi2_pclk_enable |csi2 apb clock enable      |0x1|
|10 |RW |isp_csi1_pclk_enable |csi1 apb clock enable      |0x1|
|9 |RW |isp_csi0_pclk_enable |csi0 apb clock enable      |0x1|
|8 |RW |csi2_pixelclk_enable |csi2 pixelclk enable       |0x1|
|7 |RW |csi1_pixelclk_enable |csi1 pixelclk enable       |0x1|
|6 |RW |csi0_pixelclk_enable |csi0 pixelclk enable       |0x1|
|5 |RW |isp_dphy_pclk_enable |isp dphy apb clock enable  |0x1|
|4 |RW |isp_cfg2_clk_enable |csi2 phy cfgclk enable     |0x1|
|3 |RW |isp_cfg1_clk_enable |csi1 phy cfgclk enable     |0x1|
|2 |RW |isp_cfg0_clk_enable |csi0 phy cfgclk enable     |0x1|
|1 |RW |isp_pclk_enable |isp abp clock enable       |0x1|
|0 |RW |csiphy_cfgclk_enable |csi phy cfgclk enable      |0x1|

 <a id=ISP_CLKDIV_CFG></a>ISP_CLKDIV_CFG

  Offset=0x68, Total Reset Value: 0x0082_0835, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|31 |W1T |isp_cfg_clk_cdiv_upd |1: configure                           |0x0|
|29 |RW |isp_clk_sel         |0:with mcm, 1: without mcm             |0x0|
|28:26 |RW |isp_clk_div         |isp clock divider. N: N+1 divide       |0x0|
|25:23 |RW |isp_pclk_div         |isp abp clock divider. N: N+1 divide   |0x1|
|22:17 |RW |csi2_pixel_clk_div |csi2 pixel clock divider. N: N+1 divide|0x1|
|16:11 |RW |csi1_pixel_clk_div |csi1 pixel clock divider. N: N+1 divide|0x1|
|10:5 |RW |csi0_pixel_clk_div |csi0 pixel clock divider. N: N+1 divide|0x1|
|4:0 |RW |isp_cfg_clk_div |isp cfgclk divider. N: N+1 divide      |0x15|

 <a id=MCLK_CFG></a>MCLK_CFG

  Offset=0x6c, Total Reset Value: 0x003a_74ef, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|31 |W1T |mclk0_cdiv_upd |1: configure           |0x0|
|23:19 |RW |mclk2_div |mclk2 clock divider. N: N+1 divider                  |0x7|
|18:17 |RW |mclk2_sel |0: pll1_oclk_div3,1: pll1_oclk_div4,2: pll0_oclk_div4|0x1|
|16:12 |RW |mclk1_div |mclk1 clock divider. N: N+1 divider                  |0x7|
|11:10 |RW |mclk1_sel |0: pll1_oclk_div3,1: pll1_oclk_div4,2: pll0_oclk_div4|0x1|
|9:5 |RW |mclk0_div |mclk0 clock divider. N: N+1 divider                  |0x7|
|4:3 |RW |mclk0_sel |0: pll1_oclk_div3,1: pll1_oclk_div4,2: pll0_oclk_div4|0x1|
|2 |RW |mclk2_enable |mclk2_enable           |0x1|
|1 |RW |mclk1_enable |mclk1_enable           |0x1|
|0 |RW |mclk0_enable |mclk0_enable           |0x1|

 <a id=DPU_CLK_CFG></a>DPU_CLK_CFG

  Offset=0x70, Total Reset Value: 0x0000_01ff, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|31 |W1T |dpu_clk_div_upd |1: configure            |0x0|
|9:7 |RW |dpu_pclk_div         |dpu apb clock divider. N: N+1 divide                  |0x3|
|6:3 |RW |dpu_clk_div         | dpu core clock divider. <br>0~15 : 1/16 ~16/16 divide|0xf|
|2 |RW |dpu_pclk_enable |dpu apb clock enable    |0x1|
|1 |RW |dpu_aclk_enable |dpu axi clock enable    |0x1|
|0 |RW |dpu_clk_enable         |dpu core clock enable                                 |0x1|

 <a id=VO_CLK_CFG></a>VO_CLK_CFG

  Offset=0x74, Total Reset Value: 0x0000_1fff, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|12 |RW |aclk_gpu_en         |gpu axi clock enable            |0x1|
|11 |RW |aclk_vo_en         |display vo ahb clock enable     |0x1|
|10 |RW |hclk_gpu_en         |display gpu ahb clock enable    |0x1|
|9 |RW |pclk_dsi_phy_en |display dsi phy apb clock enable|0x1|
|8 |RW |pclk_dsi_enable |display dsi apb clock enable    |0x1|
|7 |RW |pclk_vo_enable         |display vo apb clock enable     |0x1|
|6 |RW |clk_gpu_enable         |display gpu clock enable        |0x1|
|5 |RW |disp_clkext_enable |display clkext clock enable     |0x1|
|4 |RW |disp_cfgclk_enable |display cfgclk clock enable     |0x1|
|3 |RW |disp_refclk_enable |display refclk clock enable     |0x1|
|2 |RW |dpipclk_enable         |display dpipclk clock enable    |0x1|
|1 |RW |disp_aclk_enable |display axi clock enable        |0x1|
|0 |RW |disp_hclk_enable |display ahb clock enable        |0x1|

 <a id=DISP_CLK_DIV></a>DISP_CLK_DIV

  Offset=0x78, Total Reset Value: 0x0000_a83b, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|31 |W1T |disp_hclk_root_cdiv_upd |1: configure                    |0x0|
|23:20 |RW |disp_clk_gpu_div         |gpu clock divider. N: N+1 divide|0x0|
|19:16 |RW |disp_clkext_div         |clkext divider. N: N+1 divide   |0x0|
|15:11 |RW |disp_cfgclk_div         |cfgclk divider. N: N+1 divide   |0x15|
|10:3 |RW |dpipclk_div                 |dpipclk divider. N: N+1 divide  |0x7|
|2:0 |RW |disp_hclk_root_div         |ahb clock divider. N: N+1 divide|0x3|

 <a id=SEC_CLK_DIV></a>SEC_CLK_DIV

  Offset=0x80, Total Reset Value: 0x0000_02f3, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|31 |W1T |sec_pclk_div_upd |1: configure                        |0x0|
|13:11 |RW |sec_aclk_div         |sec axi clock divider. N: N+1 divide|0x0|
|10:6 |RW |sec_fixclk_div         |fixclk divider. N: N+1 divide       |0xb|
|5 |RW |sec_fixclk_enable |fixclk enable                       |0x1|
|4 |RW |sec_aclk_enable |axi clock enable                    |0x1|
|3:1 |RW |sec_pclk_div         |apb divider. N: N+1 divide          |0x1|
|0 |RW |sec_pclk_enable |apb clock enable                    |0x1|

 <a id=USB_TEST_CLK_DIV></a>USB_TEST_CLK_DIV

  Offset=0x100, Total Reset Value: 0x0000_0039, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|31 |W1T |usb_clk480_cdiv_upd |1: configure                |0x0|
|6:4 |RW |usb_clk100_div         |test mode 100m clock enable |0x3|
|3:1 |RW |usb_clk480_div         |test mode 480m clock divider|0x4|
|0 |RW |usb_test_clk_enable |test clock enable           |0x1|

 <a id=DPHY_TEST_CLK_DIV></a>DPHY_TEST_CLK_DIV

  Offset=0x104, Total Reset Value: 0x0000_0009, Write_enable=no

|Bits |Access   |Name     |Descriptions   |Reset |
|-----|---------|---------|---------------|------|
|31 |W1T |dphy_test_clk_cdiv_upd |1: configure     |0x0|
|4:1 |RW |dphy_test_clk_div |isp dphy dft mode clock divider. N: N+1 divider|0x4|
|0 |RW |dphy_test_clk_enable |isp dphy dft mode clock enable                 |0x1|

### 2.2.6 Application note

- It is not recommended to close sub-module bus interface clock regardless of unfinished bus transaction.
- It is recommend to check sub-module status before close sub-module configuration clock.
- It is recommend to negotiate through NOC LPI interface to ensure current bus interface is at idle state and then close sub-module configuration clock.
- Three divided-frequency of i2c clock is not supported.
- Cpu1_core_clk，ai_clk，ddrc_core_clk，vpu_clk support odd divider clock, other clock only support even divider clock.

## 2.3 Power Management and Low-Power Mode

### 2.3.1 overview

Power control module (PWR) is used for power control of SOC and sub-module.
There are five power mode : Power on, sleep0, sleep1, standby, powerdown.
Power on: The normal function mode.
Sleep0 : all power domain except for PD_Normal power domain are powered off. PLLs remain power on.
Sleep1 : all power domain except for PD_Normal power domain are powered off. PLLs are powered off.
standby: PD_Normal is alse power off. All power domain except PMU are powered off
Power down: the whole soc are power off
There are three kinds of wakeup source : GPIO, PMU and timer
The power domain are divided as :

Table 2-3-1 power domain

|power domain|module|power mode|
|------------|------|----------|
|PD_PMU        |pmu subsystem      |always on               |
|PD_AI         |ai subsystem       |power gating       |
|PD_Display    |display subsystem<br>2.5D engine       |power gating       |
|PD_VPU        |video subsystem   |power gating       |
|PD_3D         |3D structure subsystem       |power gating       |
|PD_CPU1       |cpu1 subsystem     |power gating       |
|PD_DDR        |DDR subsystem      |PMIC               |
|PD_Normal     |other module       |PMIC               |

### 2.3.2 block diagram

[Figure 2-3-1](#Figure_2-3-1) power control diagram

<div align=center>
<a id=Figure_2-3-1></a>

![](./pictures/others/pmu.png)

</div>

### 2.3.3 function description

pwr_reg : CPU can control power control module through apb interface.
pwr_ctl_core: power gating unit is used to control soc and sub-module power gating.
xxx_PWR_LPI_CTL.xxx_pwr_mode is used to select power mode. The default value is 0. When xxx_pwr_mode=0 power will be gated. When xxx_pwr_mode=1 power will remain on while clock is gated.
Before module enters low power mode, bus operation should be finished. This can be obtained through NOC LPI handshake.  NOC LPI low power handshake can be triggered by xxx_PWR_LPI_CTL.xxx_pwr_off_req automatically or by xxx_PWR_LPI_CTL.xxx_lpi_go_idle explicitly.
SOC low power mode can be trigger automatically when all sub-modules enter low power mode or by SOC_SLEEP_CTL.core_sleep_req explicitly. SOC_SLEEP_CTL.auto_slp_en is used to control automatic low power mode. When SOC_SLEEP_CTL.auto_slp_en = 1, SOC will enter low power mode when all modules enter low power mode.
SOC_SLEEP_CTL.core_sleep_mode is used to control whether to power down PLL during SLEEP mode. The default value is 0 which means PLL will be powerd off.

#### 2.3.3.1 sub-module power control <a id=sub-module-power-control></a>

sub-modle low power flow:

- Configure xxx_PWR_LPI_CTL.xxx_pwr_mode to select power off mode or clock off mode. The default mode is power off.
- Configure xxx_PWR_LPI_CTL.xxx_lpi_go_idle to start NOC LPI handshake. This step is optional because it will be trigger by next step.
- Configure xxx_PWR_LPI_CTL.xxx_pwr_off_req to start low power sequence.
- Module power status can be obtained through xxx_LPI_STAT.

#### 2.3.3.2 CPU power control

Because the particularity of CPUs, low power sequence is little different with normal operation.

CPUx_PWR_CTL.cpux_auto_pwr_en is used to select power control mode : automatic and non-automatic mode.

**Automatic power off mode**
When CPUx_PWR_CTL.cpux_auto_pwr_en = 1, automatical power off mode is used.

- CPU enter WFI state.
- WFI counter start to work.
- Power off sequence start when WFI counter is full.

When CPUx_PWR_CTL.cpux_auto_pwr_en = 0, non-automatical power off mode is used. The power off sequence is the same as [2.3.3.1 sub-module power control](#sub-module-power-control)

#### 2.3.3.3 DDR power control

K230 DDR has 6 AXI low power interface, one for ddrc core and another for 5 ddrc axi ports. These 6 AXI low power interface can be controlled independly. When DDR is needed to enter low power state, NOC LPI should be processed at first.

**power sequence**
The following power sequence must be met:

- power on : Supply normal domain power at first, and then DDR power.
- power off: Remove DDR power at first, an then normal domain power.

MCTL_PWR_LPI_CTL. mctl_hw_pwr_mode is used to select DDR power mode. When MCTL_PWR_LPI_CTL. mctl_hw_pwr_mode equals 1 , hardware mode is selected. Otherwise software mode is selected.

**enter low power mode using hardware mode**
    - Set MCTL_PWR_LPI_CTL.mctl_go_idle to 1. Then DDR will enter self-refresh mode through hardware operation automatically. This step is optional. This step can be triggered by next step.
    - Set MCTL_PWR_LPI_CTL.mctl_pwr_off_req to 1 to start low power sequence.
    - CPU check DDR status until self-refresh state is obtained. Change Pstate of DDR to LP3.
    - CPU set PwrOkIn to 0.
    - Hardware will process NOC, clock, reset automatically.
    - CPU control PMIC to cutoff VDD and VAA of DDR.

**exit low power mode using hardware mode**
    - Supply VDD and VAA.
    - Hareware will process NOC, clock, reset automatically.
    - CPU check MCTL_LPI_STAT. mctl_lpi_work untill its value equals 1.
    - CPU start to configure DDRC. When configuration of DDRC is finished, configure MCTL_PWR_LPI_CTL.mctl_ddrc_init_done to 1.
    - Software begin to configure DDR PHY. When configuration of DDR PHY is finished, set MCTL_LPI_STAT.mctl_dfi_init_done to 1.

**enter low power mode using software mode**
    - Power remove
      - Write ‘0’ to PCTRL_n.port_en. Blocks AXI ports from taking anymore transactions
      - Poll PSTAT.rd_port_busy_n = 0, Poll PSTAT.wr_port_busy_n = 0. Waits unit all AXI ports are idle.
      - Write ‘0’ to SBRCTL.scrub_en. Disables SBR, only required if SBR instantiated.
      - Poll SBRSTAT.scrub_busy = 0. Indicates that there are no outstanding SBR read commands, only required if SBR instantiated.
      - Program DFILPCF0.dfi_lp_en_sr = 0.Poll DFISTAT.dfi_lp_ack = 0.
      - Wait until STAT.operating_mode[1:0]!=11. indicating that the DDR controller is not in self-refresh mode.
      - Write ‘1’ to PWRCTL.selfref_sw. Causes system to move to Self Refresh state. For LPDDR4, PWRCTL stay_in_selfref must be set to ‘0’ to enter Self Refresh Power dow.
      - Poll STAT.selfref_type= 2’b10. Poll STAT.selfref_state = 2'b10 (LPDDR4 only). Waits until Self Refresh state is entered. If DDR4 retry is enabled by CRCPARCTL1.crc_parity_retry_enable and software intervention is enabled by CRCPARCTL1.alert_wait_for_sw. Also monitor CRCPARSTAT.dfi_alert_err_int and CRCPARSTAT .dfi_alert_err_fatl_intduring the polling STAT.selfref_type. If one or more of them are asserted before the polling is done, complete the retry procedure prior to the subsequent steps. For LPDDR4, wait until Self Refresh Power Down state is entered.
      - Program DFIMISC.dfi_frequency as required. 0x1f for PHY Deep Sleep/Retention.
      - Set DFIMISC.dfi_init_start to ‘1’.
      - The PHY de-asserts dfi_init_complete. The controller polls DFISTAT.dfi_init_complete=0.
      - Set DFIMISC.dfi_init_start to '0'.
      - The PHY asserts dfi_init_complete. The controller polls DFISTAT.dfi_init_complete=1.
      - Place IOs in retention mode.
    - Set MCTL_PWR_LPI_CTL.mctl_pwr_off_req to 1 to start low power sequence.
    - Remove power VDD and VAA.

**exit low power mode using software mode**
    - Supply VDD and VAA.
    - Hareware will process NOC, clock, reset automatically.
    - CPU check MCTL_LPI_STAT. mctl_lpi_work untill its value equals 1.
      - Program INIT0.skip_dram_init = 2’b11. Skips the DRAM init routine and starts up in self-refresh mode.
      - Programs PWRCTL.selfref_sw = 1’b1 Keeps the controller in self-refresh mode.
      - Program DFIMISC.dfi_init_complete_en to 1’b0. PHY initialization needs to be rerun so set to ’0’ until initialization complete.
    - Hardware detect ddrc_init_complete equals 1, deassert DDRC reset.
    - Run PHY initialization/training as required, including removing the IOs from retention mode, including steps below.
    - Program DFIMISC.dfi_frequency as required.
    - Set DFIMISC.dfi_init_start to ‘1’.
    - The PHY asserts dfi_init_complete. The controller polls DFISTAT.dfi_init_complete=1.
    - Set DFIMISC.dfi_init_start to ‘0’.
    - Program DFIMISC.dfi_init_complete_en to 1’b1. Indicates to controller that PHY has completed re-training/initialization
    - Program PWRCTL.selfref_sw = 1’b0 . Trigger self-refresh exit.
    - Poll STAT.selfref_type = 2’b00. Wait until self-refresh state is exited.
    - Poll STAT.operating_mode for Normal Mode entry.
    - Restore value DFILPCF0.dfi_lp_en_sr prior to self-refresh entry.
    - Write PCTRL.port_en = 1. AXI ports are no longer blocked from taking transactions.
    - Write ’1’ to SBRCTL.scrub_en Enable SBR if desired, instantiated only required if SBR instantiated.

**Power on flow**
    - Power supply on
    - Clock and reset are provided by hardware automatically.
    - CPU chech status of MCTL_LPI_STAT.ddrc_init until its value equals 1.
    - CPU start to configure DDRC. When configuration of DDRC is finished, configure MCTL_PWR_LPI_CTL.mctl_ddrc_init_done to 1.
    - Software begin to configure DDR PHY. When configuration of DDR PHY is finished, set MCTL_LPI_STAT.mctl_dfi_init_done to 1.

#### 2.3.3.4 SOC power control

When all sub-module are powered off SOC can start to enter low power mode. SOC_SLEEP_MASK is used to mask module power status.

SOC_SLEEP_CTL.auto_slp_en is used to select SOC power mode. When SOC_SLEEP_CTL.auto_slp_en =1 automatic mode is selected. Otherwise software mode is selected.

**automatic mode**
    - Set SOC_SLEEP_CTL.auto_slp_en to 1.
    - Set xxx_PWR_LPI_CTL.xxx_pwr_off_req to 1, control each module enter low power state.
    - Perform CPU powr off flow. CPUs will enter WFI state.
    - When all module are powered off, SOC will enter sleep mode.

**software mode**
    - Set SOC_SLEEP_CTL.auto_slp_en to 1.
    - Set xxx_PWR_LPI_CTL.xxx_pwr_off_req to 1, control each module enter low power state.
    - CPU check xxx_PWR_LPI_STAT.xxx_pcu_pwroff to ensure each module are powered off.
    - Set SOC_SLEEP_CTL.core_sleep_req to 1.
    - Perform CPU powr off flow. CPUs will enter WFI state.
    - When all module are powered off, SOC will enter sleep mode.

SOC_SLEEP_CTL.core_sleep_mode is used to control whether power down PLLs. When its value equals 0 and SOC is at sleep0 mode, PLLs will be powered off. And SOC will enter sleep1 mode.

When SOC is at sleep mode, PD_Normal can be powered off through external PMIC.

There are three kinds of wakeupsource:

- PMU.
- GPIO.
- Timer.

CPU can configure which GPIO is used as wakeup source. Wakeup event can be level, pulse, rising edge, fallilng edge, double edge.

### 2.3.4 register summary

Global power control register base address : refer to [BOOT base address](#boot_base)

Table 2-3-2 global power control register summary

| Offset | Register | Description |
| - | - | - |
|   0x6c    |[SOC_SLEEP_CTL](#SOC_SLEEP_CTL)        |   soc power control                   |
|   0x78    |[SOC_WAKUP_SRC](#SOC_WAKUP_SRC)        |   soc wakeup source                   |
|   0x90    |[SYS_CTL_INT0_RAW](#SYS_CTL_INT0_RAW)  |   module powerdown raw status         |
|   0x94    |[SYS_CTL_INT0_EN](#SYS_CTL_INT0_EN)    |   module powerdown interrupt enable   |
|   0x98    |[SYS_CTL_INT0_STAT](#SYS_CTL_INT0_STAT)|   module powerdown status             |
|   0xA0    |[SYS_CTL_INT1_RAW](#SYS_CTL_INT1_RAW)  |   module powerup raw status           |
|   0xA4    |[SYS_CTL_INT1_EN](#SYS_CTL_INT1_EN)    |   module powerup interrupt enable     |
|   0xA8    |[SYS_CTL_INT1_STAT](#SYS_CTL_INT1_STAT)|   module powerup status               |
|   0xB0    |[SYS_CTL_INT2_RAW](#SYS_CTL_INT2_RAW)  |   sleep mode raw status               |
|   0xB4    |[SYS_CTL_INT2_EN](#SYS_CTL_INT2_EN)    |   sleep mode interrupt enable         |
|   0xB8    |[SYS_CTL_INT2_STAT](#SYS_CTL_INT2_STAT)|   sleep mode status                   |
|   0x118   |[SOC_SLEEP_MASK](#SOC_SLEEP_MASK)      |   module sleep mask                   |

Module power control register base address : refer to [PWR base address](#pwr_base)

Table 2-3-3 module power control register summary

| Offset | Register | Description |
| - | - | - |
|   0x00    |[CPU0_PWR_TIM](#CPU0_PWR_TIM               )  | cpu0 power control timer parameter    |
|   0x04    |[CPU0_LPI_TIM](#CPU0_LPI_TIM               )  | cpu0 NOC LPI control timer parameter  |
|   0x08    |[CPU0_PWR_LPI_CTL](#CPU0_PWR_LPI_CTL       )  | cpu0 power control                    |
|   0x0c    |[CPU0_PWR_LPI_STAT](#CPU0_PWR_LPI_STAT     )  | cpu0 power status                     |
|   0x10    |[CPU1_PWR_TIM](#CPU1_PWR_TIM               )  | cpu1 power control timer parameter    |
|   0x14    |[CPU1_LPI_TIM](#CPU1_LPI_TIM               )  | cpu1 NOC LPI control timer parameter  |
|   0x18    |[CPU1_PWR_LPI_CTL](#CPU1_PWR_LPI_CTL       )  | cpu1 power control                    |
|   0x1c    |[CPU1_PWR_LPI_STAT](#CPU1_PWR_LPI_STAT     )  | cpu1 power status                     |
|   0x20    |[ai_PWR_TIM](#ai_PWR_TIM                   )  | ai power control timer parameter      |
|   0x24    |[ai_LPI_TIM](#ai_LPI_TIM                   )  | ai NOC LPI control timer parameter    |
|   0x28    |[ai_PWR_LPI_CTL](#ai_PWR_LPI_CTL           )  | ai power control                      |
|   0x2c    |[ai_PWR_LPI_STAT](#ai_PWR_LPI_STAT         )  | ai power status                       |
|   0x30    |[disp_PWR_TIM](#disp_PWR_TIM               )  | disp power control timer parameter    |
|   0x34    |[disp_LPI_TIM](#disp_LPI_TIM               )  | disp NOC LPI control timer parameter  |
|   0x38    |[disp_GPU_TIM](#disp_GPU_TIM               )  | gpu LPI control timer parameter       |
|   0x3c    |[disp_LPI_CTL](#disp_LPI_CTL               )  | disp power control                    |
|   0x40    |[disp_LPI_STAT](#disp_LPI_STAT             )  | disp power status                     |
|   0x60    |[shrm_PWR_TIM](#shrm_PWR_TIM               )  | shrm power control timer parameter    |
|   0x64    |[shrm_LPI_TIM](#shrm_LPI_TIM               )  | shrm NOC LPI control timer parameter  |
|   0x68    |[shrm_PWR_LPI_CTL](#shrm_PWR_LPI_CTL       )  | shrm power control                    |
|   0x6c    |[shrm_PWR_LPI_STAT](#shrm_PWR_LPI_STAT     )  | shrm power status                     |
|   0x70    |[vpu_PWR_TIM](#vpu_PWR_TIM                 )  | vpu power control timer parameter     |
|   0x74    |[vpu_LPI_TIM](#vpu_LPI_TIM                 )  | vpu NOC LPI control timer parameter   |
|   0x78    |[vpu_QCH_TIM](#vpu_QCH_TIM                 )  | vpu qchannel control timer parameter  |
|   0x7c    |[vpu_PWR_LPI_CTL](#vpu_PWR_LPI_CTL         )  | vpu power control                     |
|   0x80    |[vpu_LPI_STAT](#vpu_LPI_STAT       )  | vpu power status                      |
|   0x90    |[MCTL_PWR_TIM](#MCTL_PWR_TIM             )  | MCTRL power control timer parameter   |
|   0x94    |[MCTL_NOC_LPI_TIM](#MCTL_NOC_LPI_TIM             )  | MCTRL NOC LPI control timer parameter |
|   0x98    |[MCTL_AXI_LPI_TIM](#MCTL_AXI_LPI_TIM     )  | MCTRL ACI LPI control timer parameter |
|   0x9c    |[MCTL_PWR_LPI_CTL](#MCTL_PWR_LPI_CTL     )  | MCTRLl power control                  |
|   0xa0    |[MCTL_CLOCK_SWITCH](#MCTL_CLOCK_SWITCH   )  | MCTRLl clock switch                   |
|   0xa4    |[MCTL_LPI_STAT](#MCTL_LPI_STAT           )  | MCTRLl power status                   |
|   0x100   |[dpu_PWR_TIM](#dpu_PWR_TIM                 )  | dpu power control timer parameter     |
|   0x104   |[dpu_LPI_TIM](#dpu_LPI_TIM                 )  | dpu NOC LPI control timer parameter   |
|   0x108   |[dpu_PWR_LPI_CTL](#dpu_PWR_LPI_CTL         )  | dpu power control                     |
|   0x10c   |[dpu_PWR_LPI_STAT](#dpu_PWR_LPI_STAT       )  | dpu power status                      |
|   0x110   |[hi_PWR_TIM](#hi_PWR_TIM                   )  | hi power control timer parameter      |
|   0x114   |[hi_LPI_TIM](#hi_LPI_TIM                   )  | hi NOC LPI control timer parameter    |
|   0x118   |[hi_PWR_LPI_CTL](#hi_PWR_LPI_CTL           )  | hi power control                      |
|   0x11c   |[hi_LPI_STAT](#hi_LPI_STAT                 )  | hi power status                       |
|   0x120   |[ls_PWR_TIM](#ls_PWR_TIM                   )  | ls power control timer parameter      |
|   0x124   |[ls_LPI_TIM](#ls_LPI_TIM                   )  | ls NOC LPI control timer parameter    |
|   0x128   |[ls_PWR_LPI_CTL](#ls_PWR_LPI_CTL           )  | ls power control                      |
|   0x12c   |[ls_LPI_STAT](#ls_LPI_STAT                 )  | ls power status                       |
|   0x130   |[sec_PWR_TIM](#sec_PWR_TIM                 )  | sec power control timer parameter     |
|   0x134   |[sec_LPI_TIM](#sec_LPI_TIM                 )  | sec NOC LPI control timer parameter   |
|   0x138   |[sec_PWR_LPI_CTL](#sec_PWR_LPI_CTL         )  | sec power control                     |
|   0x13c   |[sec_PWR_LPI_STAT](#sec_PWR_LPI_STAT       )  | sec power status                      |
|   0x140   |[ISP_PWR_TIM](#ISP_PWR_TIM                 )  | isp power control timer parameter     |
|   0x144   |[ISP_LPI_TIM](#ISP_LPI_TIM                 )  | isp NOC LPI control timer parameter   |
|   0x148   |[ISP_PWR_LPI_CTL](#ISP_PWR_LPI_CTL         )  | isp power control                     |
|   0x14c   |[ISP_PWR_LPI_STAT](#ISP_PWR_LPI_STAT       )  | isp power status                      |
|   0x150   |[PMU_PWR_TIM](#PMU_PWR_TIM                 )  | PMU power control timer parameter     |
|   0x154   |[PMU_LPI_TIM](#PMU_LPI_TIM                 )  | PMU NOC LPI control timer parameter   |
|   0x158   |[PMU_PWR_LPI_CTL](#PMU_PWR_LPI_CTL         )  | PMU power control                     |
|   0x15c   |[PMU_PWR_LPI_STAT](#PMU_PWR_LPI_STAT       )  | PMU power status                      |
|   0x160   |[SRAM0_REPAIR_TIM](#SRAM0_REPAIR_TIM       )  | sram repair timer                     |
|   0x164   |[SSYS_CTL_GPIO_CTL](#SSYS_CTL_GPIO_CTL     )  | gpio wakeup control                   |
|   0x170   |[SSYS_CTL_GPIO_EN0](#SSYS_CTL_GPIO_EN0     )  | gpio wakeup enable                    |
|   0x174   |[SSYS_CTL_GPIO_EN1](#SSYS_CTL_GPIO_EN1     )  | gpio wakeup enable                    |
|   0x178   |[CPU_REPAIR_TIM](#CPU_REPAIR_TIM           )  | cpu wait repaire time                 |

### 2.3.5 register description

**global power control register description:**

 <a id=SOC_SLEEP_CTL></a>SOC_SLEEP_CTL

Offset=0x6c, Total Reset Value: 0x0000_0000, Write_enable=yes

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|4| RW    | auto_slp_en         | SoC core auto sleep enable control bit.  If this field is set to '1', when all the power domains are in Power-Down mode, SoC core will automatically starts entering SLEEP mode flow.<br>0x0: disable auto sleep entering feature;<br>0x1: enable auto sleep entering feature.     | 0x0|
|1| RW    | core_sleep_mode     | 0: powerdown pll when sleep0 time out<br>1: remain PLL stable. Stay in sleep0 until wakeup int                 | 0x0|
|0| W1T   | core_sleep_req      | SoC core go sleep request bit.  Writing '1' to this field will request SOC core to enter SLEEP mode. SoC core starts sleep-entering flow when all the power domains are in Power-Down mode.<br>0x0: no operation;<br>0x1: Request SoC core to enter SLEEP mode.                    | 0x0|

 <a id=SOC_WAKUP_SRC></a>SOC_WAKUP_SRC

Offset=0x78, Total Reset Value: 0x0000_0000, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|7:4| RO    | slp1_wakup_cause    | The cause of SoC waking up from SLEEP1 mode.  There can be three source to waking up SoC in SLEEP1 mode, and they are GPIO,VAD,TIMER, and RTC event.  This field will be auto-cleared when SoC enter SLEEP1 mode next time.<br>Bit 0: if asserted, SoC is woken up by PMU generated event;<br>Bit 1: if asserted, SoC is woken up by TIMER generate event;       <br>Bit 2: if asserted, SoC is woken up by GPIO generate event;                         Bit 3: not used     | 0x0|
|3:0| RO    | slp0_wakup_cause    | The cause of SoC waking up from SLEEP0 mode.  There can be three source to waking up SoC in SLEEP0 mode, and they are GPIO,VAD,TIMER, and RTC event.  This field will be auto-cleared when SoC enter SLEEP0 mode next time.<br>Bit 0: if asserted, SoC is woken up by PMU generated event;<br>Bit 1: if asserted, SoC is woken up by TIMER generate event;       <br>Bit 2: if asserted, SoC is woken up by GPIO generate event;                         Bit 3: not used     | 0x0|

 <a id=SYS_CTL_INT0_RAW></a>SYS_CTL_INT0_RAW

Offset=0x90, Total Reset Value: 0x0000_0000, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|12| W1C   | pd_pmu_PD_raw      | PMU power domain go power-off interrupt raw status bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: no interrupt happens;<br>0x1: PD_ISP enter Power-Off state.            | 0x0|
|11| W1C   | pd_shrm_PD_raw     | shrm power domain go power-off interrupt raw status bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: no interrupt happens;<br>0x1: PD_ISP enter Power-Off state.           | 0x0|
|10| W1C   | pd_sec_PD_raw      | sec power domain go power-off interrupt raw status bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: no interrupt happens;<br>0x1: PD_ISP enter Power-Off state.            | 0x0|
|9 | W1C   | pd_ls_PD_raw       | low sys power domain go power-off interrupt raw status bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: no interrupt happens;<br>0x1: PD_MCTL enter Power-Off state.       | 0x0|
|8 | W1C   | pd_hi_PD_raw       | high sys power domain go power-off interrupt raw status bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: no interrupt happens;<br>0x1: PD_RAM1 enter Power-Off state.      | 0x0|
|7 | W1C   | pd_ddr_PD_raw      | ddr power domain go power-off interrupt raw status bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: no interrupt happens;<br>0x1: PD_RAM0 enter Power-Off state.           | 0x0|
|6 | W1C   | pd_isp_PD_raw      | isp power domain go power-off interrupt raw status bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: no interrupt happens;<br>0x1: PD_shrm enter Power-Off state.           | 0x0|
|5 | W1C   | pd_dpu_PD_raw      | dpu power domain go power-off interrupt raw status bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: no interrupt happens;<br>0x1: PD_PERI enter Power-Off state.           | 0x0|
|4 | W1C   | pd_vpu_PD_raw      | VPU power domain go power-off interrupt raw status bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: no interrupt happens;<br>0x1: PD_SEC enter Power-Off state.            | 0x0|
|3 | W1C   | pd_disp_PD_raw     | disp power domgnnen go power-off interrupt raw status bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: no interrupt happens;<br>0x1: PD_GNNE enter Power-Off state.        | 0x0|
|2 | W1C   | pd_ai_PD_raw       | AI power domain go power-off interrupt raw status bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: no interrupt happens;<br>0x1: PD_AI enter Power-Off state.              | 0x0|
|1 | W1C   | pd_cpu1_PD_raw     | CPU1 power domain go power-off interrupt raw status bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: no interrupt happens;<br>0x1: PD_CPUp enter Power-Off state.          | 0x0|
|0 | W1C   | pd_cpu0_PD_raw     | CPU0 power domain go power-off interrupt raw status bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: no interrupt happens;<br>0x1: PD_CPUm enter Power-Off state.          | 0x0|

 <a id=SYS_CTL_INT0_EN></a>SYS_CTL_INT0_EN

Offset=0x94, Total Reset Value: 0x0000_0000, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|12| RW    | pd_pmu_PD_ien     | PMU power domain go power-off interrupt enable bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: disable interrupt;   0x1: enable interrupt.                      | 0x0|
|11| RW    | pd_shrm_PD_ien    | shrm power domain go power-off interrupt enable bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: disable interrupt;   0x1: enable interrupt.                     | 0x0|
|10| RW    | pd_sec_PD_ien     | sec power domain go power-off interrupt enable bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: disable interrupt;   0x1: enable interrupt.                      | 0x0|
|9 | RW    | pd_ls_PD_ien      | low sys Controller power domain go power-off interrupt enable bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: disable interrupt;   0x1: enable interrupt.       | 0x0|
|8 | RW    | pd_hi_PD_ien      | hi sys power domain go power-off interrupt enable bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: disable interrupt;   0x1: enable interrupt.                   | 0x0|
|7 | RW    | pd_ddr_PD_ien     | ddr power domain go power-off interrupt enable bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: disable interrupt;   0x1: enable interrupt.                      | 0x0|
|6 | RW    | pd_isp_PD_ien     | isp power domain go power-off interrupt enable bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: disable interrupt;   0x1: enable interrupt.                      | 0x0|
|5 | RW    | pd_dpu_PD_ien     | Dpu power domain go power-off interrupt enable bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: disable interrupt;   0x1: enable interrupt.                      | 0x0|
|4 | RW    | pd_vpu_PD_ien     | vpu power domain go power-off interrupt enable bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: disable interrupt;   0x1: enable interrupt.                      | 0x0|
|3 | RW    | pd_disp_PD_ien    | disp power domain go power-off interrupt enable bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: disable interrupt;   0x1: enable interrupt.                     | 0x0|
|2 | RW    | pd_ai_PD_ien      | AI power domain go power-off interrupt enable bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: disable interrupt;   0x1: enable interrupt.                       | 0x0|
|1 | RW    | pd_cpu1_PD_ien    | CPU1 power domain go power-off interrupt enable bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: disable interrupt;   0x1: enable interrupt.                     | 0x0|
|0 | RW    | pd_cpu0_PD_ien    | CPU0 power domain go power-off interrupt enable bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: disable interrupt;   0x1: enable interrupt.                     | 0x0|

 <a id=SYS_CTL_INT0_STAT></a>SYS_CTL_INT0_STAT

Offset=0x98, Total Reset Value: 0x0000_0000, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|12| RO    | pd_pmu_PD_stat       | PMU power domain go power-off interrupt status bit.<br>0x0: no interrupt;   0x1: interrupt happens.        | 0x0|
|11| RO    | pd_shrm_PD_stat      | shrm power domain go power-off interrupt status bit.<br>0x0: no interrupt;   0x1: interrupt happens.       | 0x0|
|10| RO    | pd_sec_PD_stat       | sec power domain go power-off interrupt status bit.<br>0x0: no interrupt;   0x1: interrupt happens.        | 0x0|
|9 | RO    | pd_ls_PD_stat        | low sys power domain go power-off interrupt status bit.<br>0x0: no interrupt;   0x1: interrupt happens.    | 0x0|
|8 | RO    | pd_hi_PD_stat        | hi sys power domain go power-off interrupt status bit.<br>0x0: no interrupt;   0x1: interrupt happens.     | 0x0|
|7 | RO    | pd_ddr_PD_stat       | ddr power domain go power-off interrupt status bit.<br>0x0: no interrupt;   0x1: interrupt happens.        | 0x0|
|6 | RO    | pd_isp_PD_stat       | isp power domain go power-off interrupt status bit.<br>0x0: no interrupt;   0x1: interrupt happens.        | 0x0|
|5 | RO    | pd_dpu_PD_stat       | dpu power domain go power-off interrupt status bit.<br>0x0: no interrupt;   0x1: interrupt happens.        | 0x0|
|4 | RO    | pd_vpu_PD_stat       | vpu power domain go power-off interrupt status bit<br>0x0: no interrupt;   0x1: interrupt happens.         | 0x0|
|3 | RO    | pd_disp_PD_stat      | disp power domain go power-off interrupt status bit.<br>0x0: no interrupt;   0x1: interrupt happens.       | 0x0|
|2 | RO    | pd_ai_PD_stat        | AI power domain go power-off interrupt status bit.<br>0x0: no interrupt;   0x1: interrupt happens.         | 0x0|
|1 | RO    | pd_cpu1_PD_stat      | CPU1 power domain go power-off interrupt status bit.<br>0x0: no interrupt;   0x1: interrupt happens.       | 0x0|
|0 | RO    | pd_cpu0_PD_stat      | CPU0 power domain go power-off interrupt status bit.<br>0x0: no interrupt;   0x1: interrupt happens.       | 0x0|

 <a id=SYS_CTL_INT1_RAW></a>SYS_CTL_INT1_RAW

Offset=0xA0, Total Reset Value: 0x0000_0000, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|12| W1C   | pd_pmu_PU_raw       | PMU power domain go power-up interrupt raw status bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: no interrupt happens;    0x1: PD_DISP enter Power-On state.         | 0x0|
|11| W1C   | pd_shrm_PU_raw      | shrm power domain go power-up interrupt raw status bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: no interrupt happens;    0x1: PD_DISP enter Power-On state.        | 0x0|
|10| W1C   | pd_sec_PU_raw       | sec power domain go power-up interrupt raw status bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: no interrupt happens;    0x1: PD_ISP enter Power-On state.          | 0x0|
|9 | W1C   | pd_ls_PU_raw        | Low sys power domain go power-up interrupt raw status bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: no interrupt happens;    0x1: PD_MCTL enter Power-On state.     | 0x0|
|8 | W1C   | pd_hi_PU_raw        | hi sys power domain go power-up interrupt raw status bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: no interrupt happens;    0x1: PD_RAM1 enter Power-On state.      | 0x0|
|7 | W1C   | pd_ddr_PU_raw       | ddr power domain go power-up interrupt raw status bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: no interrupt happens;    0x1: PD_RAM0 enter Power-On state.         | 0x0|
|6 | W1C   | pd_isp_PU_raw       | isp power domain go power-up interrupt raw status bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: no interrupt happens;    0x1: PD_shrm enter Power-On state.         | 0x0|
|5 | W1C   | pd_dpu_PU_raw       | Dpu power domain go power-up interrupt raw status bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: no interrupt happens;    0x1: PD_PERI enter Power-On state.         | 0x0|
|4 | W1C   | pd_vpu_PU_raw       | vpu power domain go power-up interrupt raw status bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: no interrupt happens;    0x1: PD_SEC enter Power-On state.          | 0x0|
|3 | W1C   | pd_disp_PU_raw      | disp power domain go power-up interrupt raw status bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: no interrupt happens;   0x1: PD_GNNE enter Power-On state.         | 0x0|
|2 | W1C   | pd_ai_PU_raw        | AI power domain go power-up interrupt raw status bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: no interrupt happens;   0x1: PD_AI enter Power-On state.             | 0x0|
|1 | W1C   | pd_cpu1_PU_raw      | CPU1 power domain go power-up interrupt raw status bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: no interrupt happens;    0x1: PD_CPUp enter Power-On state.        | 0x0|
|0 | W1C   | pd_cpu0_PU_raw      | CPU0 power domain go power-up interrupt raw status bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: no interrupt happens;    0x1: PD_CPUm enter Power-On state.        | 0x0|

 <a id=SYS_CTL_INT1_EN></a>SYS_CTL_INT1_EN

Offset=0xA4, Total Reset Value: 0x0000_0000, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|12| RW    | pd_pmu_PU_ien      | PMU power domain go power-up interrupt enable bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: disable interrupt;   0x1: enable interrupt.          | 0x0|
|11| RW    | pd_shrm_PU_ien     | shrm power domain go power-up interrupt enable bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: disable interrupt;   0x1: enable interrupt.         | 0x0|
|10| RW    | pd_sec_PU_ien      | sec power domain go power-up interrupt enable bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: disable interrupt;   0x1: enable interrupt.          | 0x0|
|9 | RW    | pd_ls_PU_ien       | low sys power domain go power-up interrupt enable bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: disable interrupt;   0x1: enable interrupt.      | 0x0|
|8 | RW    | pd_hi_PU_ien       | hi sys power domain go power-up interrupt enable bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: disable interrupt;   0x1: enable interrupt.       | 0x0|
|7 | RW    | pd_ddr_PU_ien      | ddr power domain go power-up interrupt enable bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: disable interrupt;   0x1: enable interrupt.          | 0x0|
|6 | RW    | pd_isp_PU_ien      | isp power domain go power-up interrupt enable bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: disable interrupt;   0x1: enable interrupt.          | 0x0|
|5 | RW    | pd_dpu_PU_ien      | Dpu power domain go power-up interrupt enable bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: disable interrupt;   0x1: enable interrupt.          | 0x0|
|4 | RW    | pd_vpu_PU_ien      | vpu power domain go power-up interrupt enable bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: disable interrupt;   0x1: enable interrupt.          | 0x0|
|3 | RW    | pd_disp_PU_ien     | disp power domain go power-up interrupt enable bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: disable interrupt;   0x1: enable interrupt.         | 0x0|
|2 | RW    | pd_ai_PU_ien       | AI power domain go power-up interrupt enable bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: disable interrupt;   0x1: enable interrupt.           | 0x0|
|1 | RW    | pd_cpu1_PU_ien     | CPU1 power domain go power-up interrupt enable bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: disable interrupt;   0x1: enable interrupt.         | 0x0|
|0 | RW    | pd_cpu0_PU_ien     | CPU0 power domain go power-up interrupt enable bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: disable interrupt;   0x1: enable interrupt.         | 0x0|

 <a id=SYS_CTL_INT1_STAT></a>SYS_CTL_INT1_STAT

Offset=0xA8, Total Reset Value: 0x0000_0000, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|12| RO    | pd_pmu_PU_stat       | PMU power domain go power-up interrupt status bit.<br>0x0: no interrupt;   0x1: interrupt happens.        | 0x0|
|11| RO    | pd_shrm_PU_stat      | Shrm power domain go power-up interrupt status bit.<br>0x0: no interrupt;   0x1: interrupt happens.       | 0x0|
|10| RO    | pd_sec_PU_stat       | sec power domain go power-up interrupt status bit.<br>0x0: no interrupt;   0x1: interrupt happens.        | 0x0|
|9 | RO    | pd_ddr_PU_stat       | Ddr power domain go power-up interrupt status bit.<br>0x0: no interrupt;   0x1: interrupt happens.        | 0x0|
|8 | RO    | pd_ls_PU_stat        | low sys power domain go power-up interrupt status bit.<br>0x0: no interrupt;   0x1: interrupt happens.    | 0x0|
|7 | RO    | pd_hi_PU_stat        | Hi sys power domain go power-up interrupt status bit.<br>0x0: no interrupt;   0x1: interrupt happens.     | 0x0|
|6 | RO    | pd_isp_PU_stat       | isp power domain go power-up interrupt status bit.<br>0x0: no interrupt;   0x1: interrupt happens.        | 0x0|
|5 | RO    | pd_dpu_PU_stat       | Dpu power domain go power-up interrupt status bit.<br>0x0: no interrupt;   0x1: interrupt happens.        | 0x0|
|4 | RO    | pd_vpu_PU_stat       | vpu power domain go power-up interrupt status bit<br>0x0: no interrupt;   0x1: interrupt happens.         | 0x0|
|3 | RO    | pd_disp_PU_stat      | Disp power domain go power-up interrupt status bit.<br>0x0: no interrupt;   0x1: interrupt happens.       | 0x0|
|2 | RO    | pd_ai_PU_stat        | AI power domain go power-up interrupt status bit.<br>0x0: no interrupt;   0x1: interrupt happens.         | 0x0|
|1 | RO    | pd_cpu1_PU_stat      | CPU1 power domain go power-up interrupt status bit.<br>0x0: no interrupt;   0x1: interrupt happens.       | 0x0|
|0 | RO    | pd_cpu0_PU_stat      | CPU0 power domain go power-up interrupt status bit.<br>0x0: no interrupt;   0x1: interrupt happens.       | 0x0|

 <a id=SYS_CTL_INT2_RAW></a>SYS_CTL_INT2_RAW

Offset=0xB0, Total Reset Value: 0x0000_0000, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|4| RO    | soc_slp1_wakup_raw     | SoC core wake up from SLEEP1 mode interrupt raw status bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: no interrupt happens;   0x1: SoC core waking up from SLEEP1 mode.  | 0x0|
|3| RO    | soc_slp0_wakup_raw     | SoC core wake up from SLEEP0 mode interrupt raw status bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: no interrupt happens;   0x1: SoC core waking up from SLEEP0 mode.  | 0x0|
|1| RO    | soc_go_slp1_raw        | SoC core entering SLEEP1 mode interrupt raw status bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: no interrupt happens;    0x1: SoC core enters SLEEP1 mode.             | 0x0|
|0| RO    | soc_go_slp0_raw        | SoC core entering SLEEP0 mode interrupt raw status bit.  Writing '1' to this bit will clear the raw interrupt status bit.<br>0x0: no interrupt happens;    0x1: SoC core enters SLEEP0 mode.             | 0x0|

 <a id=SYS_CTL_INT2_EN></a>SYS_CTL_INT2_EN

Offset=0xB4, Total Reset Value: 0x0000_0000, Write_enable=yes

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|12| W1T   | clr_slp1_wakup_cause   | clear INT2_RAW[4]           | 0x0|
|11| W1T   | clr_slp0_wakup_cause   | clear INT2_RAW[3]           | 0x0|
|9 | W1T   | clr_soc_go_slp1_ack    | clear INT2_RAW[1]           | 0x0|
|8 | W1T   | clr_soc_go_slp0_ack    | clear INT2_RAW[0]           | 0x0|
|4 | RW    | soc_slp1_wakup_ien     | SoC core waking up from SLEEP1 mode interrupt enable bit.<br>0x0: disable interrupt;   0x1: enable interrupt.  | 0x0|
|3 | RW    | soc_slp0_wakup_ien     | SoC core waking up from SLEEP0 mode interrupt enable bit.<br>0x0: disable interrupt;   0x1: enable interrupt.  | 0x0|
|1 | RW    | soc_go_slp1_ien        | SoC core entering SLEEP1 mode interrupt enable bit.<br>0x0: disable interrupt;   0x1: enable interrupt.        | 0x0|
|0 | RW    | soc_go_slp0_ien        | SoC core entering SLEEP0 mode interrupt enable bit.<br>0x0: disable interrupt;   0x1: enable interrupt.        | 0x0|

 <a id=SYS_CTL_INT2_STAT></a>SYS_CTL_INT2_STAT

Offset=0xB8, Total Reset Value: 0x0000_0000, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|4| RO    | soc_slp1_wakup_stat   | SoC core waking up from SLEEP1 mode interrupt status bit.<br>0x0: no interrupt;   0x1: interrupt happens.   | 0x0|
|3| RO    | soc_slp0_wakup_stat   | SoC core waking up from SLEEP0 mode interrupt status bit<br>0x0: no interrupt;   0x1: interrupt happens.    | 0x0|
|1| RO    | soc_go_slp1_stat      | SoC core entring SLEEP1 mode interrupt status bit.<br>0x0: no interrupt;   0x1: interrupt happens.          | 0x0|
|0| RO    | soc_go_slp0_stat      | SoC core entring SLEEP0 mode interrupt status bit.<br>0x0: no interrupt;   0x1: interrupt happens.          | 0x0|

 <a id=SOC_SLEEP_MASK></a>SOC_SLEEP_MASK

Offset=0x118,  Total Reset Value: 0x0000_0000, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|12| RW    | pmu_slp_mask      | PMU sleep mask bit. If this bit is set to '1', when SoC core enter to sleep mode, it will ignore PMU state. <br>0X0: unmask<br>0x1:mask        | 0x0|
|11| RW    | shrm_slp_mask     | shrm sleep mask bit. If this bit is set to '1', when SoC core enter to sleep mode, it will ignore shrm state.  <br>0X0: unmask<br>0x1:mask     | 0x0|
|10| RW    | sec_slp_mask      | sec sleep mask bit. If this bit is set to '1', when SoC core enter to sleep mode, it will ignore sec state. <br>0X0: unmask<br>0x1:mask        | 0x0|
|9 | RW    | ls_slp_mask       | low sys sleep mask bit. If this bit is set to '1', when SoC core enter to sleep mode, it will ignore low sys state.  <br>0x0: 0X0: unmask<br>0x1:mask | 0x0|
|8 | RW    | hs_slp_mask       | hi sys sleep mask bit. If this bit is set to '1', when SoC core enter to sleep mode, it will ignore hish sys state.   <br>0X0: unmask<br>0x1:mask     | 0x0|
|7 | RW    | ddr_slp_mask      | ddr sleep mask bit. If this bit is set to '1', when SoC core enter to sleep mode, it will ignore ddr state. <br>0X0: unmask<br>0x1:mask        | 0x0|
|6 | RW    | isp_slp_mask      | Isp sleep mask bit. If this bit is set to '1', when SoC core enter to sleep mode, it will ignore ISP state.<br>0X0: unmask<br>0x1:mask         | 0x0|
|5 | RW    | dpu_slp_mask      | dpu sleep mask bit. If this bit is set to '1', when SoC core enter to sleep mode, it will ignore dpu state. <br>0X0: unmask<br>0x1:mask        | 0x0|
|4 | RW    | vpu_slp_mask      | vpu sleep mask bit. If this bit is set to '1', when SoC core enter to sleep mode, it will ignore vpu state. <br>0x0: unmask PD_sec sleep<br>0x1:mask PD_sec sleep | 0x0|
|3 | RW    | disp_slp_mask     | disp sleep mask bit. If this bit is set to '1', when SoC core enter to sleep mode, it will ignore disp state.       <br>0X0: unmask<br>0x1:mask       | 0x0|
|2 | RW    | ai_slp_mask       | AI sleep mask bit. If this bit is set to '1', when SoC core enter to sleep mode, it will ignore AI state.<br>0X0: unmask<br>0x1:mask           | 0x0|
|1 | RW    | cpu1_slp_mask     | CPU1 sleep mask bit. If this bit is set to '1', when SoC core enter to sleep mode, it will ignore CPU1 state.<br>0X0: unmask<br>0x1:mask       | 0x0|
|0 | RW    | cpu0_slp_mask     | CPU0 sleep mask bit. If this bit is set to '1', when SoC core enter to sleep mode, it will ignore CPU0 state.      <br>0X0: unmask<br>0x1:mask        | 0x0|

**<font size=5>module power control register description</font>**

 <a id=CPU0_PWR_TIM></a>CPU0_PWR_TIM

Offset=0x0, Total Reset Value: 0x4008_0c05, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|31:20| RW    | cpu0_wfi_to_tim     | cpu0 WFI signal waiting timeout value.  After cpu0 wfi signal is asserted, a down-count timer start running. when the timer expires, PD_CPUm power-down sequence is started if cpu0_PWR_CTL.cpu0_auto_pwr_en is set to 1.<br>N: N * 0.25us, 0x0: forbidden.                       | 0x400  |
|19:12| RW    | cpu0_pwr_su_tim     | PD_CPU0 power switch control setup time.  This is the time interval from chaning power switch control signal to power status reach stable.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0xFF: 255* 0.25us;   0x0: forbidden.                        | 0x80|
|11:4 | RW    | cpu0_pd_hd_tim      | PD_CPU0 power-off mode least resting time.  This is the least time that the power domain need to stay after entering power-off mode.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0xFF: 255* 0.25us;   0x0: forbidden.                              | 0xC0|
|3:0  | RW    | cpu0_iso_su_tim     | PD_CPU0 ISO cell control setup time.  This is the time interval from changing ISO cell control signal to ISO cell truly active or deactive.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0xE: 14* 0.25us;   0xF: 15 * 0.25us;   0x0: forbidden.     | 0x5|

 <a id=CPU0_LPI_TIM></a>CPU0_LPI_TIM

Offset=0x4, Total Reset Value: 0x0005_0810, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|21:16| RW    | cpu0_idle_hd_tim   | cpu0 NOC power controller in idle min time.  This is the min time that NOC power controller should stay when it's brought into idle mode.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0x3F: 63* 0.25us;   other value: forbidden.      | 0x5|
|12:8 | RW    | cpu0_idle_to_tim   | cpu0 NOC power controller idle timeout value.  This is the max allowed time from assertion of idleAck to assertion of idle.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0x1F: 31* 0.25us;   other value: forbidden.                    | 0x8|
|4:0  | RW    | cpu0_ack_to_tim    | cpu0 NOC power controller idleAck timeout value.  This is the max allowed time from assertion of idleReq to assertion of idleAck.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0x1F: 31* 0.25us;   other values: forbidden.             | 0x10|

 <a id=CPU0_PWR_LPI_CTL></a>CPU0_PWR_LPI_CTL

Offset=0x8, Total Reset Value: 0x0000_0000, Write_enable=yes

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|7| RW    | cpu0_tdt_dm_core_unavail | 1: core is not available             | 0x0|
|6| WO    | cpu0_pwr_mode            | 0: power off, 1: clock off           | 0x0|
|5| RWSC  | cpu0_lpi_exit_idle       | cpu0 NOC power controller exit IDLE trigger.  This is a wirte-only self-clearing bit.<br>0x1: request cpu0 NOC domain exiting idle state;<br>0x0: no operation.                       | 0x0|
|4| RWSC  | cpu0_lpi_go_idle         | cpu0 NOC power controller go IDLE trigger.  This is a wirte-only self-clearing bit.<br>0x1: request cpu0 NOC domain entering idle state;<br>0x0: no operation.                        | 0x0|
|3| RW    | cpu0_hold_reset          | whether to keep reset when cpu0 exit power-off mode.<br>0x1: keep applying reset when exit power-off mode;<br>0x0: remove reset when exit power-off mode.                             | 0x0|
|2| RW    | cpu0_auto_pwr_en         | cpu0 power domain power controller auto-PD enable.<br>0x1: enable power control unit auto control mode;<br>0x0: disable power control unit auto control mode;                         | 0x0|
|1| RWSC  | cpu0_pwr_up_req          | cpu0 power domain go POWER-ON trigger.  This bit will be cleared by a hardware ack signal automatically.<br>0x1: request cpu0 NOC domain entering PowerOn state;<br>0x0: no operation.| 0x0|
|0| RWSC  | cpu0_pwr_off_req         | cpu0 power domain go POWER-OFF trigger.  This bit will be cleared by a hardware ack signal automatically.<br>0x1: request cpu0 NOC domain entering idle state;<br>0x0: no operation.  | 0x0|

 <a id=CPU0_PWR_LPI_STAT></a>CPU0_PWR_LPI_STAT

Offset=0xc, Total Reset Value: 0x0000_000a, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|3| RO    | cpu0_lpi_work       | cpu0 NOC power controller work status bit.<br>0x1: NOC logics in this power domain is in mission state;<br>0x0: not in work state.     | 0x1|
|2| RO    | cpu0_lpi_idle       | cpu0 NOC power controller idle status bit.<br>0x1: NOC logics in this power domain is in idle state;<br>0x0: not in idle state.        | 0x0|
|1| RO    | cpu0_pcu_pwrup      | cpu0 power domain current POWER-UP state bit.<br>0x1: The power domain is in power-up state;<br>0x0: not in power-up state.            | 0x1|
|0| RO    | cpu0_pcu_pwroff     | cpu0 power domain current POWER-OFF state bit.<br>0x1: The power domain is in power-off state;<br>0x0: not in power-off state.         | 0x0|

 <a id=CPU1_PWR_TIM></a>CPU1_PWR_TIM

Offset=0x10, Total Reset Value: 0x4008_0c05, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|31:20| RW    | cpu1_wfi_to_tim      | cpu1 WFI signal waiting timeout value.  After cpu1 wfi signal is asserted, a down-count timer start running. when the timer expires, PD_CPUp power-down sequence is started if cpu1_PWR_CTL.cpu1_auto_pwr_en is set to 1.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0xFFE: 254* 0.25us;   0xFFF: 255 * 0.25us;   0x0: forbidden.    | 0x400  |
|19:12| RW    | cpu1_pwr_su_tim      | PD_CPU1 power switch control setup time.  This is the time interval from chaning power switch control signal to power status reach stable.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0xFF: 255* 0.25us;   0x0: forbidden. | 0x80|
|11:4 | RW    | cpu1_pd_hd_tim       | PD_CPU1 power-off mode least resting time.  This is the least time that the power domain need to stay after entering power-off mode.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0xFF: 255* 0.25us;   0x0: forbidden.       | 0xC0|
|3:0  | RW    | cpu1_iso_su_tim      | PD_CPU1 ISO cell control setup time.  This is the time interval from changing ISO cell control signal to ISO cell truly active or deactive.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0xE: 14* 0.25us;   0xF: 15 * 0.25us;   0x0: forbidden.     | 0x5|

 <a id=CPU1_LPI_TIM></a>CPU1_LPI_TIM

Offset=0x14,  Total Reset Value: 0x0005_0810, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|21:16| RW    | cpu1_idle_hd_tim     | cpu1 NOC power controller in idle min time.  This is the min time that NOC power controller should stay when it's brought into idle mode.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0x3F: 63* 0.25us;   other value: forbidden.    | 0x5|
|12:8 | RW    | cpu1_idle_to_tim     | cpu1 NOC power controller idle timeout value.  This is the max allowed time from assertion of idleAck to assertion of idle.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0x1F: 31* 0.25us;   other value: forbidden.                  | 0x8|
|4:0  | RW    | cpu1_ack_to_tim      | cpu1 NOC power controller idleAck timeout value.  This is the max allowed time from assertion of idleReq to assertion of idleAck.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0x1F: 31* 0.25us;   other values: forbidden.           | 0x10|

 <a id=CPU1_PWR_LPI_CTL></a>CPU1_PWR_LPI_CTL

Offset=0x18,  Total Reset Value: 0x0000_0000, Write_enable=yes

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|7| RW    | cpu1_tdt_dm_core_unavail | 1: core is not available                | 0x0|
|6| WO    | cpu1_pwr_mode            | 0: power off, 1: clock off              | 0x0|
|5| RWSC  | cpu1_lpi_exit_idle       | cpu1 NOC power controller exit IDLE trigger.  This is a wirte-only self-clearing bit.<br>0x1: request cpu1 NOC logic exiting idle state;<br>0x0: no operation.                           | 0x0|
|4| RWSC  | cpu1_lpi_go_idle         | cpu1 NOC power controller go IDLE trigger.  This is a wirte-only self-clearing bit.<br>0x1: request cpu1 NOC logic entering idle state;<br>0x0: no operation.                            | 0x0|
|3| RW    | cpu1_hold_reset          | whether to keep reset when cpu1 exit power-off mode.<br>0x1: keep applying reset when exit power-off mode;<br>0x0: remove reset when exit power-off mode.                                | 0x0|
|2| RW    | cpu1_auto_pwr_en         | cpu1 domain power controller auto-PD enable.<br>0x1: enable power control unit auto control mode;<br>0x0: disable power control unit auto control mode;    | 0x0|
|1| RWSC  | cpu1_pwr_up_req          | cpu1 power domain go POWER-ON strigger.  This bit will be cleared by a hardware ack signal automatically.<br>0x1: request this power domain entering PowerOn state;<br>0x0: no operation.| 0x0|
|0| RWSC  | cpu1_pwr_off_req         | cpu1 power domain go POWER-OFF trigger.  This bit will be cleared by a hardware ack signal automatically.<br>0x1: request this power domain entering idle state;<br>0x0: no operation.   | 0x0|

 <a id=CPU1_PWR_LPI_STAT></a>CPU1_PWR_LPI_STAT

Offset=0x1c, Total Reset Value: 0x0000_000a, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|3| RO    | cpu1_lpi_work      | cpu1 NOC power controller current WORK status bit.<br>0x1: NOC logics in this power domain is in mission state;<br>0x0: no operation.      | 0x1|
|2| RO    | cpu1_lpi_idle      | cpu1 NOC power controller current IDLE status bit.<br>0x1: NOC logics in this power domain is in idle state;<br>0x0: no operation.         | 0x0|
|1| RO    | cpu1_pcu_pwrup     | cpu1 power domain current POWER-UP status bit.<br>0x1: The power domain is in power-up state;<br>0x0: not in power-up state.               | 0x1|
|0| RO    | cpu1_pcu_pwroff    | cpu1 power domain current POWER-OFF status bit.<br>0x1: The power domain is in power-off state;<br>0x0: not in power-off state.            | 0x0|

 <a id=ai_PWR_TIM></a>ai_PWR_TIM

Offset=0x20, Total Reset Value: 0x0008_0c05, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|19:12| RW    | ai_pwr_su_tim      | PD_AI power switch control setup time.  This is the time interval from chaning power switch control signal to power status reach stable.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0xFF: 255* 0.25us;   0x0: forbidden.                         | 0x80|
|11:4 | RW    | ai_pd_hd_tim       | PD_AI power-off mode least resting time.  This is the least time that the power domain need to stay after entering power-off mode.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0xFF: 255* 0.25us;   0x0: forbidden.                               | 0xC0|
|3:0  | RW    | ai_iso_su_tim      | PD_AI ISO cell control setup time.  This is the time interval from changing ISO cell control signal to ISO cell truly active or deactive.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0xE: 14* 0.25us;   0xF: 15 * 0.25us;   0x0: forbidden.      | 0x5|

 <a id=ai_LPI_TIM></a>ai_LPI_TIM

Offset=0x24,  Total Reset Value: 0x0005_0810, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|21:16| RW    | ai_idle_hd_tim      | AI subsys NOC power controller in idle min time.  This is the min time that NOC power controller should stay when it's brought into idle mode.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0x3F: 63* 0.25us;   other value: forbidden.     | 0x5|
|12:8 | RW    | ai_idle_to_tim      | AI subsys NOC power controller idle timeout value.  This is the max allowed time from assertion of idleAck to assertion of idle.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0x1F: 31* 0.25us;   other value: forbidden.                   | 0x8|
|4:0  | RW    | ai_ack_to_tim       | AI subsys NOC power controller idleAck timeout value.  This is the max allowed time from assertion of idleReq to assertion of idleAck.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0x1F: 31* 0.25us;   other values: forbidden.            | 0x10|

 <a id=ai_PWR_LPI_CTL></a>ai_PWR_LPI_CTL

Offset=0x28,  Total Reset Value: 0x0000_0010, Write_enable=yes

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|5| WO    | ai_pwr_mode          | 0: power off, 1: clock off                | 0x0|
|4| RWSC  | ai_repair_grp_en     | 1: ai power domain need sram repair,      | 0x1|
|3| RWSC  | ai_lpi_exit_idle     | AI subsys NOC power controller exit IDLE trigger.  This is a wirte-only self-clearing bit.<br>0x1: request NOC logic in this domain exiting idle state;<br>0x0: no operation.                                 | 0x0|
|2| RWSC  | ai_lpi_go_idle       | AI subsys NOC power controller go IDLE trigger.  This is a wirte-only self-clearing bit.<br>0x1: request NOC logic in this domain entering idle state;<br>0x0: no operation.    | 0x0|
|1| RWSC  | ai_pwr_up_req        | AI subsystem power domain go POWER-ON trigger.  This bit will be cleared by a hardware ack signal automatically.<br>0x1: request AI subsystem power domain entering PowerOn state;<br>0x0: no operation.      | 0x0|
|0| RWSC  | ai_pwr_off_req       | AI subsystem power domain go POWER-OFF trigger.  This bit will be cleared by a hardware ack signal automatically.<br>0x1: request AI subsystem power domain entering PowerOff state;<br>0x0: no operation.    | 0x0|

 <a id=ai_PWR_LPI_STAT></a>ai_PWR_LPI_STAT

Offset=0x2c,  Total Reset Value: 0x0000_000a, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|3| RO    | ai_lpi_work        | AI subsystem NOC power controller WORK status bit.<br>0x1: NOC logics in AI subsystem power domain is in mission state;<br>0x0: not in mission state.      | 0x1|
|2| RO    | ai_lpi_idle        | AI subsystem NOC power controller IDLE status bit.<br>0x1: NOC logics in AI subsystem power domain is in idle state;<br>0x0: not in idle state.            | 0x0|
|1| RO    | ai_pcu_pwrup       | AI subsystem power domain current POWER-UP status bit.<br>0x1: AI subsystem power domain is in power-up state;<br>0x0: not in power-up state.              | 0x1|
|0| RO    | ai_pcu_pwroff      | AI subsystem power domain current POWER-OFF status bit.<br>0x1: AI subsystem power domain is in power-off state;<br>0x0: not in power-off state.           | 0x0|

 <a id=disp_PWR_TIM></a>disp_PWR_TIM

Offset=0x30,  Total Reset Value: 0x0008_0c05, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|19:12| RW    | disp_pwr_su_tim     | PD_disp power switch control setup time.  This is the time interval from chaning power switch control signal to power status reach stable.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0xFF: 255* 0.25us;   0x0: forbidden.                        | 0x80|
|11:4 | RW    | disp_pd_hd_tim      | PD_disp power-off mode least resting time.  This is the least time that the power domain need to stay after entering power-off mode.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0xFF: 255* 0.25us;   0x0: forbidden.                              | 0xC0|
|3:0  | RW    | disp_iso_su_tim     | PD_disp ISO cell control setup time.  This is the time interval from changing ISO cell control signal to ISO cell truly active or deactive.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0xE: 14* 0.25us;   0xF: 15 * 0.25us;   0x0: forbidden.     | 0x5|

 <a id=disp_LPI_TIM></a>disp_LPI_TIM

Offset=0x34,  Total Reset Value: 0x0005_0810, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|21:16| RW    | disp_idle_hd_tim    | disp subsys NOC power controller in idle min time.  This is the min time that NOC power controller should stay when it's brought into idle mode.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0x3F: 63* 0.25us;   other value: forbidden.     | 0x5|
|12:8 | RW    | disp_idle_to_tim    | disp subsys NOC power controller idle timeout value.  This is the max allowed time from assertion of idleAck to assertion of idle.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0x1F: 31* 0.25us;   other value: forbidden.                   | 0x8|
|4:0  | RW    | disp_ack_to_tim     | disp subsys NOC power controller idleAck timeout value.  This is the max allowed time from assertion of idleReq to assertion of idleAck.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0x1F: 31* 0.25us;   other values: forbidden.            | 0x10|

 <a id=disp_GPU_TIM></a>disp_GPU_TIM

Offset=0x38,  Total Reset Value: 0x0000_1010, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|15:8| RW    | disp_gpu_idle_hd_tim   | gpu axi low power interface stay in idle time         | 0x10|
|7:0 | RW    | disp_gpu_idle_su_tim   | gpu axi low power interface wait for active/ack time  | 0x10|

 <a id=disp_LPI_CTL></a>disp_LPI_CTL

Offset=0x3c,  Total Reset Value: 0x0000_0000, Write_enable=yes

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|6| WO    | disp_pwr_mode        | 0: power off, 1: clock off                    | 0x0|
|5| RWSC  | gpu_exit_idle        | 1: gpu axi exit idle request.                 | 0x0|
|4| RWSC  | gpu_go_idle          | 1: gpu axi go idle request.                   | 0x0|
|3| RWSC  | disp_lpi_exit_idle   | disp subsys NOC power controller exit IDLE trigger.  This is a wirte-only self-clearing bit.<br>0x1: request NOC logic in this domain exiting idle state;<br>0x0: no operation.     | 0x0|
|2| RWSC  | disp_lpi_go_idle     | disp subsys NOC power controller go IDLE trigger.  This is a wirte-only self-clearing bit.<br>0x1: request NOC logic in this domain entering idle state;<br>0x0: no operation.      | 0x0|
|1| RWSC  | disp_pwr_up_req      | disp subsystem power domain go POWER-ON trigger.  This bit will be cleared by a hardware ack signal automatically.<br>0x1: request disp subsystem power domain entering PowerOn state;<br>0x0: no operation.      | 0x0|
|0| RWSC  | disp_pwr_off_req     | disp subsystem power domain go POWER-OFF trigger.  This bit will be cleared by a hardware ack signal automatically.<br>0x1: request disp subsystem power domain entering PowerOff state;<br>0x0: no operation.    | 0x0|

 <a id=disp_LPI_STAT></a>disp_LPI_STAT

Offset=0x40,  Total Reset Value: 0x0000_002a, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|5| RO    | disp_axi_work       | Display gpu module axi low power interface information.<br>1: disp gpu axi work state<br>0: disp gpu axi not work statae        | 0x1|
|4| RO    | disp_axi_idle       | Display gpu module axi low power interface information.<br>1: disp gpu axi idle state<br>0: disp gpu axi not idle state         | 0x0|
|3| RO    | disp_lpi_work       | disp subsystem NOC power controller WORK status bit.<br>0x1: NOC logics in disp subsystem power domain is in mission state;<br>0x0: not in mission state.     | 0x1|
|2| RO    | disp_lpi_idle       | disp subsystem NOC power controller IDLE status bit.<br>0x1: NOC logics in disp subsystem power domain is in idle state;<br>0x0: not in idle state.           | 0x0|
|1| RO    | disp_pcu_pwrup      | disp subsystem power domain current POWER-UP status bit.<br>0x1: disp subsystem power domain is in power-up state;<br>0x0: not in power-up state.             | 0x1|
|0| RO    | disp_pcu_pwroff     | disp subsystem power domain current POWER-OFF status bit.<br>0x1: disp subsystem power domain is in power-off state;<br>0x0: not in power-off state.          | 0x0|

 <a id=shrm_PWR_TIM></a>shrm_PWR_TIM

Offset=0x60, Total Reset Value: 0x0008_0c05, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|19:12| RW    | shrm_pwr_su_tim     | Shrm power switch control setup time.  This is the time interval from chaning power switch control signal to power status reach stable.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0xFF: 255* 0.25us;   0x0: forbidden.                         | 0x80|
|11:4 | RW    | shrm_pd_hd_tim      | Shrm power-off mode least resting time.  This is the least time that the power domain need to stay after entering power-off mode.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0xFF: 255* 0.25us;   0x0: forbidden.                               | 0xC0|
|3:0  | RW    | shrm_iso_su_tim     | shrm  ISO cell control setup time.  This is the time interval from changing ISO cell control signal to ISO cell truly active or deactive.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0xE: 14* 0.25us;   0xF: 15 * 0.25us;   0x0: forbidden.     | 0x5|

 <a id=shrm_LPI_TIM></a>shrm_LPI_TIM

Offset=0x64,  Total Reset Value: 0x0005_0810, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|21:16| RW    | shrm_idle_hd_tim    | shrm subsys NOC power controller in idle min time.  This is the min time that NOC power controller should stay when it's brought into idle mode.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0x3F: 63* 0.25us;   other value: forbidden.     | 0x5|
|12:8 | RW    | shrm_idle_to_tim    | shrm subsys NOC power controller idle timeout value.  This is the max allowed time from assertion of idleAck to assertion of idle.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0x1F: 31* 0.25us;   other value: forbidden.                   | 0x8|
|4:0  | RW    | shrm_ack_to_tim     | shrm subsys NOC power controller idleAck timeout value.  This is the max allowed time from assertion of idleReq to assertion of idleAck.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0x1F: 31* 0.25us;   other values: forbidden.            | 0x10|

 <a id=shrm_PWR_LPI_CTL></a>shrm_PWR_LPI_CTL

Offset=0x68,  Total Reset Value: 0x0000_0010, Write_enable=yes

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|5| WO    | shrm_pwr_mode         | 0: power off, 1: clock off         | 0x0|
|4| RWSC  | shrm_repair_grp_en    | 1: shrm power domain need sram repair,                | 0x1|
|3| RWSC  | shrm_lpi_exit_idle    | shrm subsystem NOC power controller exit IDLE trigger.  This is a wirte-only self-clearing bit.<br>0x1: request NOC logic in this domain exiting idle state;<br>0x0: no operation.                     | 0x0|
|2| RWSC  | shrm_lpi_go_idle      | shrm subsystem NOC power controller go IDLE trigger.  This is a wirte-only self-clearing bit.<br>0x1: request NOC logic in this domain entering idle state;<br>0x0: no operation.                      | 0x0|
|1| RWSC  | shrm_pwr_up_req       | shrm subsystem power domain go POWER-ON trigger.  This bit will be cleared by a hardware ack signal automatically.<br>0x1: request this power domain entering PowerOn state;<br>0x0: no operation.     | 0x0|
|0| RWSC  | shrm_pwr_off_req      | shrm subsystem power domain go POWER-OFF trigger.  This bit will be cleared by a hardware ack signal automatically.<br>0x1: request this power domain entering PowerOff state;<br>0x0: no operation.   | 0x0|

 <a id=shrm_PWR_LPI_STAT></a>shrm_PWR_LPI_STAT

Offset=0x6c,  Total Reset Value: 0x0000_000a, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|3| RO    | shrm_lpi_work      | shrm subsystem NOC power controller WORK status bit.<br>0x1: NOC logics in this power domain is in mission state;<br>0x0: not in work status.      | 0x1|
|2| RO    | shrm_lpi_idle      | shrm subsystem NOC power controller IDLE status bit.<br>0x1: NOC logics in this power domain is in idle state;<br>0x0: not in idle status.         | 0x0|
|1| RO    | shrm_pcu_pwrup     | shrm subsystem power domain current POWER-UP status bit.<br>0x1: the power domain is in power-up state;<br>0x0: not in power-up status.            | 0x1|
|0| RO    | shrm_pcu_pwroff    | shrm subsystem power domain current POWER-OFF status bit.<br>0x1: the power domain is in power-off state;<br>0x0: not in power-off status.         | 0x0|

 <a id=vpu_PWR_TIM></a>vpu_PWR_TIM

Offset=0x70,  Total Reset Value: 0x0008_0c05, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|20   | RW    | vpu_pwakeup       | vpu pwakeup signal.         | 0x0|
|19:12| RW    | vpu_pwr_su_tim    | PD_vpu power switch control setup time.  This is the time interval from chaning power switch control signal to power status reach stable.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0xFF: 255* 0.25us;   0x0: forbidden.                          | 0x80|
|11:4 | RW    | vpu_pd_hd_tim     | PD_vpu power-off mode least resting time.  This is the least time that the power domain need to stay after entering power-off mode.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0xFF: 255* 0.25us;   0x0: forbidden.                                | 0xC0|
|3:0  | RW    | vpu_iso_su_tim    | PD_vpu ISO cell control setup time.  This is the time interval from changing ISO cell control signal to ISO cell truly active or deactive.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0xE: 14* 0.25us;   0xF: 15 * 0.25us;   0x0: forbidden.       | 0x5|

 <a id=vpu_LPI_TIM></a>vpu_LPI_TIM

Offset=0x74,  Total Reset Value: 0x0005_0810, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|21:16| RW    | vpu_idle_hd_tim    | vpu subsys NOC power controller in idle min time.  This is the min time that NOC power controller should stay when it's brought into idle mode.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0x3F: 63* 0.25us;   other value: forbidden.      | 0x5|
|12:8 | RW    | vpu_idle_to_tim    | vpu subsys NOC power controller idle timeout value.  This is the max allowed time from assertion of idleAck to assertion of idle.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0x1F: 31* 0.25us;   other value: forbidden.                    | 0x8|
|4:0  | RW    | vpu_ack_to_tim     | vpu subsys NOC power controller idleAck timeout value.  This is the max allowed time from assertion of idleReq to assertion of idleAck.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0x1F: 31* 0.25us;   other values: forbidden.             | 0x10|

 <a id=vpu_QCH_TIM></a>vpu_QCH_TIM

Offset=0x78,  Total Reset Value: 0x0000_1010, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|15:8| RW    | vpu_qch_hd_tim      | vpu qchannel stay in idle time                       | 0x10|
|7:0 | RW    | vpu_qch_su_tim      | vpu qchannel stay in QRUN, QCONTINUE, QEXIT time     | 0x10|

 <a id=vpu_PWR_LPI_CTL></a>vpu_PWR_LPI_CTL

Offset=0x7c,  Total Reset Value: 0x0000_0000, Write_enable=yes

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|6| WO    | vpu_pwr_mode          | 0: power off, 1: clock off      | 0x0|
|5| RWSC  | vpu_qch_exit_idle     | Vpu qchannel exit IDLE trigger.  This is a wirte-only self-clearing bit.<br>0x1: request NOC logic in this domain exiting idle state;<br>0x0: no operation.           | 0x0|
|4| RWSC  | vpu_qch_go_idle       | Vpu qchannel go IDLE trigger.  This is a wirte-only self-clearing bit.<br>0x1: request NOC logic in this domain entering idle state;<br>0x0: no operation.            | 0x0|
|3| RWSC  | vpu_lpi_exit_idle     | Vpu subsys NOC power controller exit IDLE trigger.  This is a wirte-only self-clearing bit.<br>0x1: request NOC logic in this domain exiting idle state;<br>0x0: no operation.                      | 0x0|
|2| RWSC  | vpu_lpi_go_idle       | Vpu subsystem NOC power controller go IDLE trigger.  This is a wirte-only self-clearing bit.<br>0x1: request NOC logic in this domain entering idle state;<br>0x0: no operation.                    | 0x0|
|1| RWSC  | vpu_pwr_up_req        | Vpu subsystem power domain go POWER-ON trigger.  This bit will be cleared by a hardware ack signal automatically.<br>0x1: request this power domain entering PowerOn state;<br>0x0: no operation.   | 0x0|
|0| RWSC  | vpu_pwr_off_req       | Vpu subsystem power domain go POWER-OFF trgger.  This bit will be cleared by a hardware ack signal automatically.<br>0x1: request this power domain entering idle state;<br>0x0: no operation.      | 0x0|

 <a id=vpu_LPI_STAT></a>vpu_LPI_STAT

Offset=0x80,  Total Reset Value: 0x0000_002a, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|5| RO    | vpu_qch_state_work    | 1: vpu qchannel work                 | 0x1|
|4| RO    | vpu_qch_state_idle    | 1: vpu qchannel idle                 | 0x0|
|3| RO    | vpu_lpi_work          | Vpu subsystem NOC power controller WORK status bit.<br>0x1: NOC logics in vpu subsys power domain is in mission state;<br>0x0: no operation.   | 0x1|
|2| RO    | vpu_lpi_idle          | Vpu subsys NOC power controller IDLE status bit.<br>0x1: NOC logics in vpu subsys power domain is in idle state;<br>0x0: no operation.         | 0x0|
|1| RO    | vpu_pcu_pwrup         | Vpu subsystem power domain current POWER-UP status bit.<br>0x1: vpupheral subsys power domain is in power-up state;<br>0x0: no operation.      | 0x1|
|0| RO    | vpu_pcu_pwroff        | Vpu subsystem power domain current POWER-OFF status bit.<br>0x1: vpu subsys power domain is in power-off state;<br>0x0: no operation.          | 0x0|

 <a id=MCTL_PWR_TIM></a>MCTL_PWR_TIM

Offset=0x90, Total Reset Value: 0x0008_0c05, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|19:12| RW    | mctl_pwr_su_tim     | PD_MCTL power switch control setup time.  This is the time interval from chaning power switch control signal to power status reach stable.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0xFF: 255* 0.25us;   0x0: forbidden.                        | 0x80|
|11:4 | RW    | mctl_pd_hd_tim      | PD_MCTL power-off mode least resting time.  This is the least time that the power domain need to stay after entering power-off mode.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0xFF: 255* 0.25us;   0x0: forbidden.                              | 0xC0|
|3:0  | RW    | mctl_iso_su_tim     | PD_MCTL ISO cell control setup time.  This is the time interval from changing ISO cell control signal to ISO cell truly active or deactive.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0xE: 14* 0.25us;   0xF: 15 * 0.25us;   0x0: forbidden.     | 0x5|

 <a id=MCTL_NOC_LPI_TIM></a>MCTL_NOC_LPI_TIM

Offset=0x94,  Total Reset Value: 0x0005_0810, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|21:16| RW    | mctl_idle_hd_tim     | Memory Controller NOC power controller in idle min time.  This is the min time that NOC power controller should stay when it's brought into idle mode.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0x3F: 63* 0.25us;   other value: forbidden.    | 0x5|
|12:8 | RW    | mctl_idle_to_tim     | Memory Controller NOC power controller idle timeout value.  This is the max allowed time from assertion of idleAck to assertion of idle.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0x1F: 31* 0.25us;   other value: forbidden.                  | 0x8|
|4:0  | RW    | mctl_ack_to_tim      | Memory Controller NOC power controller idleAck timeout value.  This is the max allowed time from assertion of idleReq to assertion of idleAck.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0x1F: 31* 0.25us;   other values: forbidden.           | 0x10|

 <a id=MCTL_AXI_LPI_TIM></a>MCTL_AXI_LPI_TIM

Offset=0x98,  Total Reset Value: 0x0000_1010, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|15:8| RW    | mctl_axi_hd_tim    | ddrc axi port or ddrc core stay in idle time            | 0x10|
|7:0 | RW    | mctl_axi_su_tim    | ddrc axi port stay in ACK, ACKN, ACTIVE state time      | 0x10|

 <a id=MCTL_PWR_LPI_CTL></a>MCTL_PWR_LPI_CTL

Offset=0x9c, Total Reset Value: 0x0021_0000, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|21| RW    | mctl_hw_pwr_mode       | 1: hardware auto trigger self refresh through ddrc low power interface<br>0: software control ddrc self refresh        | 0x1|
|20| RW    | mctl_ddrc_core_clken   | 1: use ddrc core low power interface to control ddrc core clock<br>During ddr low power process this bit should be set to 0, otherwise ddrc core clock will be gated. This doesn fullfill ddrc requrement. During ddrc bring up clock should be stable.  | 0x0|
|19| RW    | mctl_pwr_mode          | 0: power off, 1: clock off      | 0x0|
|18| RW    | mctl_dfi_init_done     | after initialize ddr phy, disable ddrc low power interface                           | 0x0|
|17| RW    | mctl_ddrc_init_done    | when power up, first initialize ddrc, after initialize dessert core reset            | 0x0|
|16| RWSC  | mctl_pwr_ok_in         | rmu set to 1 during reset phase after power up,when need to sleep, soft set this bit to 0               | 0x0|
|15| RWSC  | mctl_axi4_exit_idle    | ddrc axi port4 clock domain exit low power request     | 0x0|
|14| RWSC  | mctl_axi3_exit_idle    | ddrc axi port3 clock domain exit low power request     | 0x0|
|13| RWSC  | mctl_axi2_exit_idle    | ddrc axi port2 clock domain exit low power request     | 0x0|
|12| RWSC  | mctl_axi1_exit_idle    | ddrc axi port1 clock domain exit low power request     | 0x0|
|11| RWSC  | mctl_axi0_exit_idle    | ddrc axi port0 clock domain exit low power request     | 0x0|
|10| RWSC  | mctl_exit_idle         | ddrc core exit low power request                       | 0x0|
|9 | RWSC  | mctl_axi4_go_idle      | ddrc axi port4 clock domain low power request          | 0x0|
|8 | RWSC  | mctl_axi3_go_idle      | ddrc axi port3 clock domain low power request          | 0x0|
|7 | RWSC  | mctl_axi2_go_idle      | ddrc axi port2 clock domain low power request          | 0x0|
|6 | RWSC  | mctl_axi1_go_idle      | ddrc axi port1 clock domain low power request          | 0x0|
|5 | RWSC  | mctl_axi0_go_idle      | ddrc axi port0 clock domain low power request          | 0x0|
|4 | RWSC  | mctl_go_idle           | ddrc core low power request     | 0x0|
|3 | RWSC  | mctl_lpi_exit_idle     | Memory Controller NOC power controller exit IDLE trigger.  This is a wirte-only self-clearing bit.<br>0x1: request NOC logic in this power domain exiting idle state;<br>0x0: no operation.         | 0x0|
|2 | RWSC  | mctl_lpi_go_idle       | Memory Controller NOC power controller go IDLE trigger.  This is a wirte-only self-clearing bit.<br>0x1: request NOC logic in this power domain entering idle state;<br>0x0: no operation.          | 0x0|
|1 | RWSC  | mctl_pwr_up_req        | Memory Controller power domain go POWER-ON trigger.  This bit will be cleared by a hardware ack signal automatically.<br>0x1: request Memory Controller power domain entering PowerOn state;<br>0x0: no operation.         | 0x0|
|0 | RWSC  | mctl_pwr_off_req       | Memory Controller power domain go POWER-OFF trigger.  This bit will be cleared by a hardware ack signal automatically.<br>0x1: request Memory Controller power domain entering idle state;<br>0x0: no operation.           | 0x0|

 <a id=MCTL_CLOCK_SWITCH></a>MCTL_CLOCK_SWITCH

Offset=0xa0, Total Reset Value: 0x0000_0000, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|4  | RW    | dfi1_enabled           | dfi1_enabled          | 0x0|
|3  | RW    | csysdiscamdrain_ddrc   | csysdiscamdrain_ddrc  | 0x0|
|2:1| RW    | csysfrequency_ddrc     | csysfrequency_ddrc    | 0x0|
|0  | RW    | csysmode               | csysmode              | 0x0|

 <a id=MCTL_LPI_STAT></a>MCTL_LPI_STAT

Offset=0xa4, Total Reset Value: 0x000a_aac0, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|19  | RO    | ddrc_init          | 1: when power up, enter ddrc init state.          | 0x0|
|18  | RO    | mctl_axi4_idle     | 1: ddrc port4 idle                                | 0x0|
|17  | RO    | mctl_axi4_work     | 1: ddrc port4 work                                | 0x0|
|16  | RO    | mctl_axi3_idle     | 1: ddrc port3 idle                                | 0x0|
|15  | RO    | mctl_axi3_work     | 1: ddrc port3 work                                | 0x0|
|14  | RO    | mctl_axi2_idle     | 1: ddrc port2 idle                                | 0x0|
|13  | RO    | mctl_axi2_work     | 1: ddrc port2 work                                | 0x0|
|12  | RO    | mctl_axi1_idle     | 1: ddrc port1 idle                                | 0x0|
|11  | RO    | mctl_axi1_work     | 1: ddrc port1 work                                | 0x0|
|10  | RO    | mctl_axi0_idle     | 1: ddrc port0 idle                                | 0x0|
|9   | RO    | mctl_axi0_work     | 1: ddrc port0 work                                | 0x0|
|8   | RO    | mctl_ddrc_idle     | 1: ddrc core idle                                 | 0x0|
|7   | RO    | mctl_ddrc_work     | 1: ddrc core work                                 | 0x0|
|6   | RO    | mctl_lpi_work      | Memory Controller NOC power controller is in WORK state.<br>0x1: NOC logics in this power domain is in mission state;<br>0x0: no change. | 0x1|
|5   | RO    | mctl_lpi_idle      | Memory Controller NOC power controller is in IDLE state.<br>0x1: NOC logics in this power domain is in idle state;<br>0x0: no change.    | 0x0|
|4 :0| RO    | mctl_pwr_stat      | Memory Controller Power Control State:  0x0: Work; 0x1:DisconnectNoC;  0x2:SelfRefresh; 0x3:Retention; 0x4:ResetOn; 0x5:EnableISO; 0x6:PowerOff; 0x7:BringUpPower; 0x8:DisableISO; 0x9:ResetClkOn ;0xa:ResetRecover; 0xb:ResetRemove; 0xc:MemctlInit; 0xd:ConnectNoC.      | 0x0|

 <a id=dpu_PWR_TIM></a>dpu_PWR_TIM

Offset=0x100, Total Reset Value: 0x0008_0c05, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|19:12| RW    | dpu_pwr_su_tim      | DPU power switch control setup time.  This is the time interval from chaning power switch control signal to power status reach stable.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0xFF: 255* 0.25us;   0x0: forbidden.                        | 0x80|
|11:4 | RW    | dpu_pd_hd_tim       | DPU power-off mode least resting time.  This is the least time that the power domain need to stay after entering power-off mode.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0xFF: 255* 0.25us;   0x0: forbidden.                              | 0xC0|
|3:0  | RW    | dpu_iso_su_tim      | DPU ISO cell control setup time.  This is the time interval from changing ISO cell control signal to ISO cell truly active or deactive.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0xE: 14* 0.25us;   0xF: 15 * 0.25us;   0x0: forbidden.     | 0x5|

 <a id=dpu_LPI_TIM></a>dpu_LPI_TIM

Offset=0x104, Total Reset Value: 0x0005_0810, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|21:16| RW    | dpu_idle_hd_tim     | DPU NOC power controller in idle min time.  This is the min time that NOC power controller should stay when it's brought into idle mode.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0x3F: 63* 0.25us;   other value: forbidden.     | 0x5|
|12:8 | RW    | dpu_idle_to_tim     | DPU NOC power controller idle timeout value.  This is the max allowed time from assertion of idleAck to assertion of idle.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0x1F: 31* 0.25us;   other value: forbidden.                   | 0x8|
|4:0  | RW    | dpu_ack_to_tim      | DPU NOC power controller idleAck timeout value.  This is the max allowed time from assertion of idleReq to assertion of idleAck.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0x1F: 31* 0.25us;   other values: forbidden.            | 0x10|

 <a id=dpu_PWR_LPI_CTL></a>dpu_PWR_LPI_CTL

Offset=0x108, Total Reset Value: 0x0000_0000, Write_enable=yes

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|4| WO    | dpu_pwr_mode         | 0: power off, 1: clock off                | 0x0|
|3| RWSC  | dpu_lpi_exit_idle    | DPU NOC power controller exit IDLE trigger.  This is a wirte-only self-clearing bit.<br>0x1: request NOC logic in this power domain exiting idle state;<br>0x0: no operation.              | 0x0|
|2| RWSC  | dpu_lpi_go_idle      | DPU NOC power controller go IDLE trigger.  This is a wirte-only self-clearing bit.<br>0x1: request NOC logic in this power domain entering idle state;<br>0x0: no operation.               | 0x0|
|1| RWSC  | dpu_pwr_up_req       | DPU power domain go POWER-ON trigger.  This bit will be cleared by a hardware ack signal automatically.<br>0x1: request this power domain entering PowerOn state;<br>0x0: no operation.    | 0x0|
|0| RWSC  | dpu_pwr_off_req      | DPU power domain go POWER-OFF trigger.  This bit will be cleared by a hardware ack signal automatically.<br>0x1: request the power domain entering idle state;<br>0x0: no operation.       | 0x0|

 <a id=dpu_PWR_LPI_STAT></a>dpu_PWR_LPI_STAT

Offset=0x10c, Total Reset Value: 0x0000_000a, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|3| RO    | dpu_lpi_work       | SRAM block 0 NOC power controller is in WORK state.<br>0x1: NOC logics in this power domain is in mission state;<br>0x0: no change.      | 0x1|
|2| RO    | dpu_lpi_idle       | SRAM block 0 NOC power controller is in IDLE state.<br>0x1: NOC logics in this power domain is in idle state;<br>0x0: no change.         | 0x0|
|1| RO    | dpu_pcu_pwrup      | SRAM block 0 power domain is currently in POWER-UP state.<br>0x1: the power domain is in power-up state;<br>0x0: no change.              | 0x1|
|0| RO    | dpu_pcu_pwroff     | SRAM block 0 power domain is currently in POWER-OFF state.<br>0x1: the power domain is in power-off state;<br>0x0: no change.            | 0x0|

 <a id=hi_PWR_TIM></a>hi_PWR_TIM

Offset=0x110, Total Reset Value: 0x0008_0c05, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|19:12| RW    | hi_pwr_su_tim       | hi sys power switch control setup time.  This is the time interval from chaning power switch control signal to power status reach stable.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0xFF: 255* 0.25us;   0x0: forbidden.                        | 0x80|
|11:4 | RW    | hi_pd_hd_tim        | hi sys power-off mode least resting time.  This is the least time that the power domain need to stay after entering power-off mode.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0xFF: 255* 0.25us;   0x0: forbidden.                              | 0xC0|
|3:0  | RW    | hi_iso_su_tim       | hi sys ISO cell control setup time.  This is the time interval from changing ISO cell control signal to ISO cell truly active or deactive.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0xE: 14* 0.25us;   0xF: 15 * 0.25us;   0x0: forbidden.     | 0x5|

 <a id=hi_LPI_TIM></a>hi_LPI_TIM

Offset=0x114, Total Reset Value: 0x0005_0810, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|21:16| RW    | hi_idle_hd_tim     | hi sys NOC power controller in idle min time.  This is the min time that NOC power controller should stay when it's brought into idle mode.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0x3F: 63* 0.25us;   other value: forbidden.      | 0x5|
|12:8 | RW    | hi_idle_to_tim     | hi sys NOC power controller idle timeout value.  This is the max allowed time from assertion of idleAck to assertion of idle.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0x1F: 31* 0.25us;   other value: forbidden.                    | 0x8|
|4:0  | RW    | hi_ack_to_tim      | hi sys NOC power controller idleAck timeout value.  This is the max allowed time from assertion of idleReq to assertion of idleAck.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0x1F: 31* 0.25us;   other values: forbidden.             | 0x10|

 <a id=hi_PWR_LPI_CTL></a>hi_PWR_LPI_CTL

Offset=0x118, Total Reset Value: 0x0000_0000, Write_enable=yes

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|4| WO    | hi_pwr_mode          | 0: power off, 1: clock off                   | 0x0|
|3| RWSC  | hi_lpi_exit_idle     | hi sys NOC power controller exit IDLE trigger.  This is a wirte-only self-clearing bit.<br>0x1: request NOC logic in this power domain exiting idle state;<br>0x0: no operation.              | 0x0|
|2| RWSC  | hi_lpi_go_idle       | hi sys NOC power controller go IDLE trigger.  This is a wirte-only self-clearing bit.<br>0x1: request NOC logic in this power domain entering idle state;<br>0x0: no operation.               | 0x0|
|1| RWSC  | hi_pwr_up_req        | Hi sys  power domain go POWER-ON trigger.  This bit will be cleared by a hardware ack signal automatically.<br>0x1: request the power domain entering PowerOn state;<br>0x0: no operation.    | 0x0|
|0| RWSC  | hi_pwr_off_req       | hi sys power domain go POWER-OFF trigger.  This bit will be cleared by a hardware ack signal automatically.<br>0x1: request the power domain entering idle state;<br>0x0: no operation.       | 0x0|

 <a id=hi_LPI_STAT></a>hi_LPI_STAT

Offset=0x11c, Total Reset Value: 0x0000_000a, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|3| RO    | hi_lpi_work       | hi sys NOC power controller is in WORK state.<br>0x1: NOC logics in this power domain is in mission state;<br>0x0: no change.       | 0x1|
|2| RO    | hi_lpi_idle       | hi sys NOC power controller is in IDLE state.<br>0x1: NOC logics in this power domain is in idle state;<br>0x0: no change.          | 0x0|
|1| RO    | hi_pcu_pwrup      | hi sys power domain is currently in POWER-UP state.<br>0x1: the power domain is in power-up state;<br>0x0: no change.               | 0x1|
|0| RO    | hi_pcu_pwroff     | hi sys power domain is currently in POWER-OFF state.<br>0x1: the power domain is in power-off state;<br>0x0: no change.             | 0x0|

 <a id=ls_PWR_TIM></a>ls_PWR_TIM

Offset=0x120, Total Reset Value: 0x0008_0c05, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|19:12| RW    | ls_pwr_su_tim      | PD_ls power switch control setup time.  This is the time interval from chaning power switch control signal to power status reach stable.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0xFF: 255* 0.25us;   0x0: forbidden.                         | 0x80|
|11:4 | RW    | ls_pd_hd_tim       | PD_ls power-off mode least resting time.  This is the least time that the power domain need to stay after entering power-off mode.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0xFF: 255* 0.25us;   0x0: forbidden.                               | 0xC0|
|3:0  | RW    | ls_iso_su_tim      | PD_ls ISO cell control setup time.  This is the time interval from changing ISO cell control signal to ISO cell truly active or deactive.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0xE: 14* 0.25us;   0xF: 15 * 0.25us;   0x0: forbidden.      | 0x5|

 <a id=ls_LPI_TIM></a>ls_LPI_TIM

Offset=0x124, Total Reset Value: 0x0005_0810, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|21:16| RW    | ls_idle_hd_tim     | low sys NOC power controller in idle min time.  This is the min time that NOC power controller should stay when it's brought into idle mode.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0x3F: 63* 0.25us;   other value: forbidden.      | 0x5|
|12:8 | RW    | ls_idle_to_tim     | low sys NOC power controller idle timeout value.  This is the max allowed time from assertion of idleAck to assertion of idle.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0x1F: 31* 0.25us;   other value: forbidden.                    | 0x8|
|4:0  | RW    | ls_ack_to_tim      | low sys NOC power controller idleAck timeout value.  This is the max allowed time from assertion of idleReq to assertion of idleAck.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0x1F: 31* 0.25us;   other values: forbidden.             | 0x10|

 <a id=ls_PWR_LPI_CTL></a>ls_PWR_LPI_CTL

Offset=0x128, Total Reset Value: 0x0000_0000, Write_enable=yes

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|4| WO    | ls_pwr_mode         | 0: power off, 1: clock off               | 0x0|
|3| RWSC  | ls_lpi_exit_idle    | ls NOC power controller exit IDLE trigger.  This is a wirte-only self-clearing bit.<br>0x1: request NOC logic in this power domain exiting idle state;<br>0x0: no operation.              | 0x0|
|2| RWSC  | ls_lpi_go_idle      | ls NOC power controller go IDLE trigger.  This is a wirte-only self-clearing bit.<br>0x1: request NOC logic in this power domain entering idle state;<br>0x0: no operation.               | 0x0|
|1| RWSC  | ls_pwr_up_req       | ls power domain go POWER-ON trigger.  This bit will be cleared by a hardware ack signal automatically.<br>0x1: request the power domain entering PowerOn state;<br>0x0: no operation.     | 0x0|
|0| RWSC  | ls_pwr_off_req      | ls power domain go POWER-OFF trigger.  This bit will be cleared by a hardware ack signal automatically.<br>0x1: request the power domain entering idle state;<br>0x0: no operation.       | 0x0|

 <a id=ls_LPI_STAT></a>ls_LPI_STAT

Offset=0x12c, Total Reset Value: 0x0000_000a, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|3| RO    | ls_lpi_work        | ls NOC power controller is in WORK state.<br>0x1: NOC logics in this power domain is in mission state;<br>0x0: no change.      | 0x1|
|2| RO    | ls_lpi_idle        | ls NOC power controller is in IDLE state.<br>0x1: NOC logics in this power domain is in idle state;<br>0x0: no change.         | 0x0|
|1| RO    | ls_pcu_pwrup       | ls power domain is currently in POWER-UP state.<br>0x1: the power domain is in power-up state;<br>0x0: no change.              | 0x1|
|0| RO    | ls_pcu_pwroff      | ls power domain is currently in POWER-OFF state.<br>0x1: the power domain is in power-off state;<br>0x0: no change.            | 0x0|

 <a id=sec_PWR_TIM></a>sec_PWR_TIM

Offset=0x130, Total Reset Value: 0x0008_0c05, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|19:12| RW    | sec_pwr_su_tim     | PD_sec power switch control setup time.  This is the time interval from chaning power switch control signal to power status reach stable.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0xFF: 255* 0.25us;   0x0: forbidden.                         | 0x80|
|11:4 | RW    | sec_pd_hd_tim      | PD_sec power-off mode least resting time.  This is the least time that the power domain need to stay after entering power-off mode.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0xFF: 255* 0.25us;   0x0: forbidden.                               | 0xC0|
|3:0  | RW    | sec_iso_su_tim     | PD_sec ISO cell control setup time.  This is the time interval from changing ISO cell control signal to ISO cell truly active or deactive.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0xE: 14* 0.25us;   0xF: 15 * 0.25us;   0x0: forbidden.      | 0x5|

 <a id=sec_LPI_TIM></a>sec_LPI_TIM

Offset=0x134, Total Reset Value: 0x0005_0810, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|21:16| RW    | sec_idle_hd_tim     | sec NOC power controller in idle min time.  This is the min time that NOC power controller should stay when it's brought into idle mode.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0x3F: 63* 0.25us;   other value: forbidden.     | 0x5|
|12:8 | RW    | sec_idle_to_tim     | sec NOC power controller idle timeout value.  This is the max allowed time from assertion of idleAck to assertion of idle.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0x1F: 31* 0.25us;   other value: forbidden.                   | 0x8|
|4:0  | RW    | sec_ack_to_tim      | sec NOC power controller idleAck timeout value.  This is the max allowed time from assertion of idleReq to assertion of idleAck.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0x1F: 31* 0.25us;   other values: forbidden.            | 0x10|

 <a id=sec_PWR_LPI_CTL></a>sec_PWR_LPI_CTL

Offset=0x138,Total Reset Value: 0x0000_0000, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|4| WO    | sec_pwr_mode        | 0: power off, 1: clock off                | 0x0|
|3| RWSC  | sec_lpi_exit_idle   | sec NOC power controller exit IDLE trigger.  This is a wirte-only self-clearing bit.<br>0x1: request NOC logic in this power domain exiting idle state;<br>0x0: no operation.              | 0x0|
|2| RWSC  | sec_lpi_go_idle     | sec NOC power controller go IDLE trigger.  This is a wirte-only self-clearing bit.<br>0x1: request NOC logic in this power domain entering idle state;<br>0x0: no operation.               | 0x0|
|1| RWSC  | sec_pwr_up_req      | sec power domain go POWER-ON trigger.  This bit will be cleared by a hardware ack signal automatically.<br>0x1: request the power domain entering PowerOn state;<br>0x0: no operation.     | 0x0|
|0| RWSC  | sec_pwr_off_req     | sec power domain go POWER-OFF trigger.  This bit will be cleared by a hardware ack signal automatically.<br>0x1: request the power domain entering idle state;<br>0x0: no operation.       | 0x0|

 <a id=sec_PWR_LPI_STAT></a>sec_PWR_LPI_STAT

Offset=0x13c,Total Reset Value: 0x0000_000a, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|3| RO    | sec_lpi_work      | sec NOC power controller is in WORK state.<br>0x1: NOC logics in this power domain is in mission state;<br>0x0: no change.       | 0x1|
|2| RO    | sec_lpi_idle      | sec NOC power controller is in IDLE state.<br>0x1: NOC logics in this power domain is in idle state;<br>0x0: no change.          | 0x0|
|1| RO    | sec_pcu_pwrup     | sec power domain is currently in POWER-UP state.<br>0x1: the power domain is in power-up state;<br>0x0: no change.               | 0x1|
|0| RO    | sec_pcu_pwroff    | sec power domain is currently in POWER-OFF state.<br>0x1: the power domain is in power-off state;<br>0x0: no change.             | 0x0|

 <a id=ISP_PWR_TIM></a>ISP_PWR_TIM

Offset=0x140, Total Reset Value: 0x0008_0c05, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|19:12| RW    | isp_pwr_su_tim      | PD_ISP power switch control setup time.  This is the time interval from chaning power switch control signal to power status reach stable.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0xFF: 255* 0.25us;   0x0: forbidden.                        | 0x80|
|11:4 | RW    | isp_pd_hd_tim       | PD_ISP power-off mode least resting time.  This is the least time that the power domain need to stay after entering power-off mode.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0xFF: 255* 0.25us;   0x0: forbidden.                              | 0xC0|
|3:0  | RW    | isp_iso_su_tim      | PD_ISP ISO cell control setup time.  This is the time interval from changing ISO cell control signal to ISO cell truly active or deactive.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0xE: 14* 0.25us;   0xF: 15 * 0.25us;   0x0: forbidden.     | 0x5|

 <a id=ISP_LPI_TIM></a>ISP_LPI_TIM

Offset=0x144, Total Reset Value: 0x0005_0810, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|21:16| RW    | isp_idle_hd_tim     | ISP NOC power controller in idle min time.  This is the min time that NOC power controller should stay when it's brought into idle mode.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0x3F: 63* 0.25us;   other value: forbidden.     | 0x5|
|12:8 | RW    | isp_idle_to_tim     | ISP NOC power controller idle timeout value.  This is the max allowed time from assertion of idleAck to assertion of idle.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0x1F: 31* 0.25us;   other value: forbidden.                   | 0x8|
|4:0  | RW    | isp_ack_to_tim      | ISP NOC power controller idleAck timeout value.  This is the max allowed time from assertion of idleReq to assertion of idleAck.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0x1F: 31* 0.25us;   other values: forbidden.            | 0x10|

 <a id=ISP_PWR_LPI_CTL></a>ISP_PWR_LPI_CTL

Offset=0x148, Total Reset Value: 0x0000_0000, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|4| WO    | isp_pwr_mode          | 0: power off, 1: clock off              | 0x0|
|3| RWSC  | isp_lpi_exit_idle     | ISP NOC power controller exit IDLE trigger.  This is a wirte-only self-clearing bit.<br>0x1: request NOC logic in this power domain exiting idle state;<br>0x0: no operation.            | 0x0|
|2| RWSC  | isp_lpi_go_idle       | ISP NOC power controller go IDLE trigger.  This is a wirte-only self-clearing bit.<br>0x1: request NOC logic in this power domain entering idle state;<br>0x0: no operation.             | 0x0|
|1| RWSC  | isp_pwr_up_req        | ISP power domain go POWER-ON trigger.  This bit will be cleared by a hardware ack signal automatically.<br>0x1: request the power domain entering PowerOn state;<br>0x0: no operation.   | 0x0|
|0| RWSC  | isp_pwr_off_req       | ISP power domain go POWER-OFF trigger.  This bit will be cleared by a hardware ack signal automatically.<br>0x1: request the power domain entering idle state;<br>0x0: no operation.     | 0x0|

 <a id=ISP_PWR_LPI_STAT></a>ISP_PWR_LPI_STAT

Offset=0x14c, Total Reset Value: 0x0000_000a, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|3| RO    | isp_lpi_work      | ISP NOC power controller is in WORK state.<br>0x1: NOC logics in this power domain is in mission state;<br>0x0: no change.       | 0x1|
|2| RO    | isp_lpi_idle      | ISP NOC power controller is in IDLE state.<br>0x1: NOC logics in this power domain is in idle state;<br>0x0: no change.          | 0x0|
|1| RO    | isp_pcu_pwrup     | ISP power domain is currently in POWER-UP state.<br>0x1: the power domain is in power-up state;<br>0x0: no change.               | 0x1|
|0| RO    | isp_pcu_pwroff    | ISP power domain is currently in POWER-OFF state.<br>0x1: the power domain is in power-off state;<br>0x0: no change.             | 0x0|

 <a id=PMU_PWR_TIM></a>PMU_PWR_TIM

Offset=0x150, Total Reset Value: 0x0008_0c05, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|19:12| RW    | pmu_pwr_su_tim    | PMU power switch control setup time.  This is the time interval from chaning power switch control signal to power status reach stable.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0xFF: 255* 0.25us;   0x0: forbidden.                          | 0x80|
|11:4 | RW    | pmu_pd_hd_tim     | PMU power-off mode least resting time.  This is the least time that the power domain need to stay after entering power-off mode.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0xFF: 255* 0.25us;   0x0: forbidden.                                | 0xC0|
|3:0  | RW    | pmu_iso_su_tim    | PMU ISO cell control setup time.  This is the time interval from changing ISO cell control signal to ISO cell truly active or deactive.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0xE: 14* 0.25us;   0xF: 15 * 0.25us;   0x0: forbidden.       | 0x5|

 <a id=PMU_LPI_TIM></a>PMU_LPI_TIM

Offset=0x154, Total Reset Value: 0x0005_0810, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|21:16| RW    | pmu_idle_hd_tim    | PMU NOC power controller in idle min time.  This is the min time that NOC power controller should stay when it's brought into idle mode.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0x3F: 63* 0.25us;   other value: forbidden.      | 0x5|
|12:8 | RW    | pmu_idle_to_tim    | PMU NOC power controller idle timeout value.  This is the max allowed time from assertion of idleAck to assertion of idle.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0x1F: 31* 0.25us;   other value: forbidden.                    | 0x8|
|4:0  | RW    | pmu_ack_to_tim     | PMU NOC power controller idleAck timeout value.  This is the max allowed time from assertion of idleReq to assertion of idleAck.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0x1F: 31* 0.25us;   other values: forbidden.             | 0x10|

 <a id=PMU_PWR_LPI_CTL></a>PMU_PWR_LPI_CTL

Offset=0x158, Total Reset Value: 0x0000_0020, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|5| RW    | pmu_iso_en          | 1: pmu isolation enable.                  | 0x1|
|4| WO    | pmu_pwr_mode        | 0: power off, 1: clock off                | 0x0|
|3| RWSC  | pmu_lpi_exit_idle   | PMU NOC power controller exit IDLE trigger.  This is a wirte-only self-clearing bit.<br>0x1: request NOC logic in this power domain exiting idle state;<br>0x0: no operation.              | 0x0|
|2| RWSC  | pmu_lpi_go_idle     | PMU NOC power controller go IDLE trigger.  This is a wirte-only self-clearing bit.<br>0x1: request NOC logic in this power domain entering idle state;<br>0x0: no operation.               | 0x0|
|1| RWSC  | pmu_pwr_up_req      | PMU power domain go POWER-ON trigger.  This bit will be cleared by a hardware ack signal automatically.<br>0x1: request the power domain entering PowerOn state;<br>0x0: no operation.     | 0x0|
|0| RWSC  | pmu_pwr_off_req     | PMU power domain go POWER-OFF trigger.  This bit will be cleared by a hardware ack signal automatically.<br>0x1: request the power domain entering idle state;<br>0x0: no operation.       | 0x0|

 <a id=PMU_PWR_LPI_STAT></a>PMU_PWR_LPI_STAT

Offset=0x15c, Total Reset Value: 0x0000_000a, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|3| RO    | pmu_lpi_work       | PMU NOC power controller is in WORK state.<br>0x1: NOC logics in this power domain is in mission state;<br>0x0: no change.      | 0x1|
|2| RO    | pmu_lpi_idle       | PMU NOC power controller is in IDLE state.<br>0x1: NOC logics in this power domain is in idle state;<br>0x0: no change.         | 0x0|
|1| RO    | pmu_pcu_pwrup      | PMU power domain is currently in POWER-UP state.<br>0x1: the power domain is in power-up state;<br>0x0: no change.              | 0x1|
|0| RO    | pmu_pcu_pwroff     | PMU power domain is currently in POWER-OFF state.<br>0x1: the power domain is in power-off state;<br>0x0: no change.            | 0x0|

 <a id=REPAIR_STATUS></a>REPAIR_STATUS

Offset=0x160,   Total Reset Value: 0x0000_0007, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|2| RO    | glb_repair_done     | 1: global memory repair done           | 0x0|
|1| RO    | ai_repair_done      | AI power domain repair done.<br>0x1: the power domain repair done;<br>0x0: no change.       | 0x0|
|0| RO    | shrm_repair_done    | Shrm power domain repair done.<br>0x1: the power domain repair done;<br>0x0: no change.     | 0x0|

 <a id=SRAM0_REPAIR_TIM></a>SRAM0_REPAIR_TIM

Offset=0x164, Total Reset Value: 0x01fa_01fa, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|24   | RW    | para_use_shrm_repair_tim | 0x1: wait shrm_repair_tim;<br>0x0: wait shrm_repair_done.                  | 0x1|
|23:16| RW    | para_shrm_repair_tim     | shrm power controller wait repair time.  This is the min time that  power controller should stay before remove reset.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0xFFF: 4095* 0.25us;   other value: forbidden.| 0xFA|
|8    | RW    | para_use_ai_repair_tim   | 0x1: wait ai_repair_tim;<br>0x0: wait ai_repair_done.                      | 0x1|
|7:0  | RW    | para_ai_repair_tim       | AI power controller wait repair time.  This is the min time that  power controller should stay before remove reset.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0xFFF: 4095* 0.25us;   other value: forbidden.  | 0xFA|

 <a id=SSYS_CTL_GPIO_CTL></a>SSYS_CTL_GPIO_CTL

Offset=0x168, Total Reset Value: 0x0000_00e1, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|7| RW    | gpio_int_bothedge    | 0: single edge sensitive, depend on gpio_inttype_level and  gpio_int_polarity<br>1: both edge sensitive    | 0x1|
|6| RW    | gpio_debounce        | 0: no debounce<br>1: debounce                         | 0x1|
|5| RW    | gpio_int_polarity    | 0: falling edge or low level sensitive<br>1: rising edge or high level sensitive                           | 0x1|
|4| RW    | gpio_ls_sync         | 1: interrupt sync to pclk<br>0: interrupt dont sync to pclk | 0x0|
|3| RW    | gpio_porta_eoi       | 1: clear interrupt<br>0: No interrupt clear           | 0x0|
|2| RW    | gpio_inttype_level   | 0: interrupt is level sensitive<br>1: interrupt is edge sensitive | 0x0|
|1| RW    | gpio_intmask         | 1: interrupt int mask                                 | 0x0|
|0| RW    | gpio_inten           | 1: interrupt enable     | 0x1|

 <a id=SSYS_CTL_GPIO_EN0></a>SSYS_CTL_GPIO_EN0

Offset=0x170, Total Reset Value: 0x0000_0001, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|31:0| RW    | gpio_enL       | bit map with gpio.<br>1: enable to bring power up          | 0x1|

 <a id=SSYS_CTL_GPIO_EN1></a>SSYS_CTL_GPIO_EN1

Offset=0x174, Total Reset Value: 0x0000_0000, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|31:0| RW    | gpio_enH       | bit map with gpio.<br>1: enable to bring power up          | 0x0|

 <a id=CPU_REPAIR_TIM></a>CPU_REPAIR_TIM

Offset=0x178, Total Reset Value: 0x01fa_01fa, Write_enable=no

|Bits      | Access   | Name  | Descriptions  | Reset   |
|----------|----------|-------|---------------|---------|
|24   | RW    | para_use_cpu1_repair_tim | 0x1: wait cpu1_repair_tim;<br>0x0: wait cpu1_repair_done.                  | 0x1|
|23:16| RW    | para_cpu1_repair_tim     | CPU1 power controller wait repair time.  This is the min time that  power controller should stay before remove reset.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0xFFF: 4095* 0.25us;   other value: forbidden.| 0xFA|
|8    | RW    | para_use_cpu0_repair_tim | 0x1: wait cpu0_repair_tim;<br>0x0: wait cpu0_repair_done                   | 0x1|
|7:0  | RW    | para_cpu0_repair_tim     | CPU0 power controller wait repair time.  This is the min time that  power controller should stay before remove reset.<br>0x1: 1 *0.25us;   0x2: 2* 0.25us;   0x3: 3 *0.25us;  . . . . . .<br>0xFFF: 4095* 0.25us;   other value: forbidden.| 0xFA|

## 2.4 Interrupt System

&#8195; &#8195;K230 supports 208 interrupt sources.Table describes the mapping between interrupt bits and interrupt sources.

Table Mapping between the interrupt bits and interrupt sources

| Interrupt Bit | Interrupt Source | Interrupt Bit | Interrupt Source  |
| ------------- | ---------------- | ------------- | ----------------  |
| 0             | UART0            | 95            | MB_CPU02CPU1_0    |
| 1             | UART1            | 96            | MB_CPU02CPU1_1    |
| 2             | UART2            | 97            | SYSCTL            |
| 3             | UART3            | 98            | ISP_VI            |
| 4             | UART4            | 99            | IPI_END_FRAME0    |
| 5             | I2C0             | 100           | IPI_END_FRAME_2IF0|
| 6             | I2C1             | 101           | IPI_END_FRAME_3IF0|
| 7             | I2C2             | 102           | IPI_END_FRAME1    |
| 8             | I2C3             | 103           | IPI_END_FRAME_2IF1|
| 9             | I2C4             | 104           | IPI_END_FRAME_3IF1|
| 10            | PWM0             | 105           | IPI_END_FRAME2    |
| 11            | PWM1             | 106           | IPI_END_FRAME_2IF2|
| 12            | PWM2             | 107           | IPI_END_FRAME_3IF2|
| 13            | PWM3             | 108           | ISP0              |
| 14            | PWM4             | 109           | ISP1              |
| 15            | PWM5             | 110           | ISP2              |
| 16            | GPIO0_0          | 111           | ISP_MI0           |
| 17            | GPIO0_1          | 112           | ISP_FE0           |
| 18            | GPIO0_2          | 113           | ISP_IRQ0          |
| 19            | GPIO0_3          | 114           | ISP_DWE           |
| 20            | GPIO0_4          | 115           | ISP_FE            |
| 21            | GPIO0_5          | 116           | VIDEO             |
| 22            | GPIO0_6          | 117           | DISP_VO           |
| 23            | GPIO0_7          | 118           | DISP_DSI          |
| 24            | GPIO0_8          | 119           | DISP_XAQ2         |
| 25            | GPIO0_9          | 120           | DWC_DDRPHY        |
| 26            | GPIO0_10         | 121           | DFI_ALERT_ERR     |
| 27            | GPIO0_11         | 122           | DECOMP_CTRL       |
| 28            | GPIO0_12         | 123           | PDMA              |
| 29            | GPIO0_13         | 124           | GSDMA             |
| 30            | GPIO0_14         | 125           | NONAI_2D          |
| 31            | GPIO0_15         | 126           | SD0               |
| 32            | GPIO0_16         | 127           | SD0_WAKEUP        |
| 33            | GPIO0_17         | 128           | SD1               |
| 34            | GPIO0_18         | 129           | SD1_WAKEUP        |
| 35            | GPIO0_19         | 130           | SSI0_TXE          |
| 36            | GPIO0_20         | 131           | SSI0_TXO          |
| 37            | GPIO0_21         | 132           | SSI0_RXF          |
| 38            | GPIO0_22         | 133           | SSI0_RXO          |
| 39            | GPIO0_23         | 134           | SSI0_TXU          |
| 40            | GPIO0_24         | 135           | SSI0_RXU          |
| 41            | GPIO0_25         | 136           | SSI0_MST          |
| 42            | GPIO0_26         | 137           | SSI0_DONE         |
| 43            | GPIO0_27         | 138           | SSI0_AXIE         |
| 44            | GPIO0_28         | 139           | SSI1_TXE          |
| 45            | GPIO0_29         | 140           | SSI1_TXO          |
| 46            | GPIO0_30         | 141           | SSI1_RXF          |
| 47            | GPIO0_31         | 142           | SSI1_RXO          |
| 48            | GPIO1_0          | 143           | SSI1_TXU          |
| 49            | GPIO1_1          | 144           | SSI1_RXU          |
| 50            | GPIO1_2          | 145           | SSI1_MST          |
| 51            | GPIO1_3          | 146           | SSI1_DONE         |
| 52            | GPIO1_4          | 147           | SSI1_AXIE         |
| 53            | GPIO1_5          | 148           | SSI2_TXE          |
| 54            | GPIO1_6          | 149           | SSI2_TXO          |
| 55            | GPIO1_7          | 150           | SSI2_RXF          |
| 56            | GPIO1_8          | 151           | SSI2_RXO          |
| 57            | GPIO1_9          | 152           | SSI2_TXU          |
| 58            | GPIO1_10         | 153           | SSI2_RXU          |
| 59            | GPIO1_11         | 154           | SSI2_MST          |
| 60            | GPIO1_12         | 155           | SSI2_DONE         |
| 61            | GPIO1_13         | 156           | SSI2_AXIE         |
| 62            | GPIO1_14         | 157           | OTG0              |
| 63            | GPIO1_15         | 158           | OTG1              |
| 64            | GPIO1_16         | 159           | PMU               |
| 65            | GPIO1_17         | 160           | OBS_MAINFAULT0    |
| 66            | GPIO1_18         | 161           | OBS_MAINFAULT1    |
| 67            | GPIO1_19         | 162           | MCTL_PROBE0       |
| 68            | GPIO1_20         | 163           | MCTL_PROBE1       |
| 69            | GPIO1_21         | 164           | MCTL_PROBE2       |
| 70            | GPIO1_22         | 165           | MCTL_PROBE3       |
| 71            | GPIO1_23         | 166           | MCTL_PROBE4       |
| 72            | GPIO1_24         | 167           | SRAM_PROBE0       |
| 73            | GPIO1_25         | 168           | SRAM_PROBE1       |
| 74            | GPIO1_26         | 169           | SEC               |
| 75            | GPIO1_27         | 170           | DPU               |
| 76            | GPIO1_28         | 171           | DPU_INT_TYPE0     |
| 77            | GPIO1_29         | 172           | DPU_INT_TYPE1     |
| 78            | GPIO1_30         | 173           | GNNE              |
| 79            | GPIO1_31         | 174           | FFT               |
| 80            | AUDIO            | 175           | AI_2D             |
| 81            | JAMLINK0         | 176           | CPU0/CPU1_PAR_VIO |
| 82            | JAMLINK1         | 177           | ADC0              |
| 83            | JAMLINK2         | 178           | ADC1              |
| 84            | JAMLINK3         | 179           | ADC2              |
| 85            | TIMER0           | 180           | PDMA_CHANNEL1     |
| 86            | TIMER1           | 181           | PDMA_CHANNEL2     |
| 87            | TIMER2           | 182           | PDMA_CHANNEL3     |
| 88            | TIMER3           | 183           | PDMA_CHANNEL4     |
| 89            | TIMER4           | 184           | PDMA_CHANNEL5     |
| 90            | TIMER5           | 185           | PDMA_CHANNEL6     |
| 91            | WDT0             | 186           | PDMA_CHANNEL7     |
| 92            | WDT1             | 187           | PDMA_ALL_CHANNEL  |
| 93            | MB_CPU12CPU0_0   | 188           | ISP_VSE           |
| 94            | MB_CPU12CPU0_1   | 189~207       | Reserved          |

## 2.5 DMA Controller

### 2.5.1 PDMA

#### 2.5.1.1 Overview

&#8195; &#8195;PDMA (Peripheral Direct Memory Access) supports the data transfer between peripheral ports and DDR/SRAM.
 Key features:

- PDMA provides 8 channels to transfer different transactions, with 64-byte data buffer per channel.
- It supports up to 35 peripheral ports through channel configuration.
- Low power IDLE state of each channel can be set by shutting down corresponding clock.
- A 64-bit AXI4 master is used to transfer different channel transactions.
- The priority of each transaction is configured with each channel. Transactions with high priority gets high chance to be transferred.
- Peripheral data address can only be accessed in 4 bytes aligned with strobe signal to indicate the lower 1/2/4 byte(s) are used, and only fixed address is supported.

#### 2.5.1.2 Block Diagram

[Figure 2-5-1](#Figure_2-5-1) pdma block diagram

<a id=Figure_2-5-1></a>

![](./pictures/others/pdma.png)

#### 2.5.1.3 Function Description

- Peri_dma_tr_ch is a data transferring module. It consists of 4 sub-modules, which are peri_dma_ch_reg, peri_dma_data_fetch, peri_dma_data_sink, and peri_dma_data_buf. Besides it has synchronizers and clock gating units.
- peri_dma_data_fetch sends read requests of different channels to an arbiter. The arbiter sends out read transactions of the selected channel through AXI master to get data from the source address. The read data is directly written to the peri_dma_ch_buf module inside the channel selected by arbiter.
- peri_dma_data_sink sends out the reading data to the destination device.
- peri_dma_data_buf sends out requests to the arbiter. After getting acknowledgement, it reads out the buffered data from peri_dma_ch_buf of the selected channel, and writes them to the destination device through AXI.
- peri_dma_lli is the read from memory configuration interface module of the peripheral DMA controller.
- peri_dma_rd_arbitor is an arbitration unit to handle different channel requests from the DMA controller. 16 data transfer channels can request to fetch data at the same time. This arbiter determines which channel can get the permission of AXI master to fetch data. Software can set the request priority for the 16 data channels. Higher request priority channel gets higher probability to get the AXI master reading permission.
- peri_dma_wr_arbitor is the arbitration unit to handle different channel requests from the DMA controller. 16 data transfer channels request to store data at the same time. This arbiter determines which channel can get the permission of AXI master to store data. Software can set the request priority for the 16 data channels. Higher request priority channel gets higher probability to get the AXI master writing permission.

#### 2.5.1.4 Programming Guideline

- Query pdma_channel_enable register, see which channel is not occupied, and then write 1.
- Query register CHx_Chx of STAT_Busy status bit, to ensure that the current DMA channel is in IDLE status.
- Write access register CHx_PERI_DEV_SEL, select which peripheral interface module the current DMA transmission channel wants to use for data transmission.
- Configuration register CHx_CFG0, set the transmission mode, source device type, channel priority, effective data width of peripheral modules and other parameters.
- Write the linked list information to the memory, and write the address of the linked list memory to CHx_LLT_SADDR register.
- If the selected linked list is paused after completion, set pause to the current descriptor.
- Write register DMA_INT_MASK, configure the interrupt enable bit corresponding to the current DMA channel as' 1 '.
- Configuration CHx_CTL register's to chx_start parameter writes '1' to start the transmission of the current DMA channel.
- Wait for the data transmission of the current channel to complete. When an interrupt is detected, immediately change the CHx_CTL register's chx_start parameter writes '1'to start the next DMA channel data transmission.
- After transmission, pdma enable register's corresponding bit is cleared.

#### 2.5.1.5 register summary

| Offset Adress | Register | Description |
| - | - | - |
|0x0  | [PDMA_CH_EN](#PDMA_CH_EN) | channel enable register|
|0x4  | [PDMA_INT_MASK](#PDMA_INT_MASK) |  Interrupt bit mask register|
|0x8  | [PDMA_INT_STATUS](#PDMA_INT_STATUS) |  Interrupt status register|
|0x20 | [CH0_CTL](#CH0_CTL) | pdma control register|
|0x24 | [CH0_STATUS](#CH0_STATUS) | pdma status register|
|0x28 | [CH0_CFG](#CH0_CFG) | pdma config register|
|0x2c | [CH0_LLT_SADDR](#CH0_LLT_SADDR) | dma link list address register|
|0x30 | [CH0_CURRENT_SIZE](#CH0_CURRENT_SIZE) | transmitted length of the current channel register|
|0x34 | [CH0_CURRENT_LLT](#CH0_CURRENT_LLT) | Linked list address being processed register|
|0x38 | [CH0_CURRENT_SADDR](#CH0_CURRENT_SADDR)|source address of the current transfer register|
|0x3c | [CH0_CURRENT_DADDR](#CH0_CURRENT_DADDR)|destination address of the current transfer register|
|0x40 | [CH1_CTL](#CH1_CTL) | pdma control register|
|0x44 | [CH1_STATUS](#CH1_STATUS) | pdma status register|
|0x48 | [CH1_CFG](#CH1_CFG) | pdma config register|
|0x4c | [CH1_LLT_SADDR](#CH1_LLT_SADDR) | dma link list address register|
|0x50 | [CH1_CURRENT_SIZE](#CH1_CURRENT_SIZE) | transmitted length of the current channel register|
|0x54 | [CH1_CURRENT_LLT](#CH1_CURRENT_LLT) | Linked list address being processed register|
|0x58 | [CH1_CURRENT_SADDR](#CH1_CURRENT_SADDR)|source address of the current transfer register|
|0x5c | [CH1_CURRENT_DADDR](#CH1_CURRENT_DADDR)|destination address of the current transfer register|
|0x60 | [CH2_CTL](#CH2_CTL) | pdma control register|
|0x64 | [CH2_STATUS](#CH2_STATUS) | pdma status register|
|0x68 | [CH2_CFG](#CH2_CFG) | pdma config register|
|0x6c | [CH2_LLT_SADDR](#CH2_LLT_SADDR) | dma link list address register|
|0x70 | [CH2_CURRENT_SIZE](#CH2_CURRENT_SIZE) | transmitted length of the current channel register|
|0x74 | [CH2_CURRENT_LLT](#CH2_CURRENT_LLT) | Linked list address being processed register|
|0x78 | [CH2_CURRENT_SADDR](#CH2_CURRENT_SADDR)|source address of the current transfer register|
|0x7c | [CH2_CURRENT_DADDR](#CH2_CURRENT_DADDR)|destination address of the current transfer register|
|0x80 | [CH3_CTL](#CH3_CTL) | pdma control register|
|0x84 | [CH3_STATUS](#CH3_STATUS) | pdma status register|
|0x88 | [CH3_CFG](#CH3_CFG) | pdma config register|
|0x8c | [CH3_LLT_SADDR](#CH3_LLT_SADDR) | dma link list address register|
|0x90 | [CH3_CURRENT_SIZE](#CH3_CURRENT_SIZE) | transmitted length of the current channel register|
|0x94 | [CH3_CURRENT_LLT](#CH3_CURRENT_LLT) | Linked list address being processed register|
|0x98 | [CH3_CURRENT_SADDR](#CH3_CURRENT_SADDR)|source address of the current transfer register|
|0x9c | [CH3_CURRENT_DADDR](#CH3_CURRENT_DADDR)|destination address of the current transfer register|
|0xa0 | [CH4_CTL](#CH4_CTL) | pdma control register|
|0xa4 | [CH4_STATUS](#CH4_STATUS) | pdma status register|
|0xa8 | [CH4_CFG](#CH4_CFG) | pdma config register|
|0xac | [CH4_LLT_SADDR](#CH4_LLT_SADDR) | dma link list address register|
|0xb0 | [CH4_CURRENT_SIZE](#CH4_CURRENT_SIZE) | transmitted length of the current channel register|
|0xb4 | [CH4_CURRENT_LLT](#CH4_CURRENT_LLT) | Linked list address being processed register|
|0xb8 | [CH4_CURRENT_SADDR](#CH4_CURRENT_SADDR)|source address of the current transfer register|
|0xbc | [CH4_CURRENT_DADDR](#CH4_CURRENT_DADDR)|destination address of the current transfer register|
|0xc0 | [CH5_CTL](#CH5_CTL) | pdma control register|
|0xc4 | [CH5_STATUS](#CH5_STATUS) | pdma status register|
|0xc8 | [CH5_CFG](#CH5_CFG) | pdma config register|
|0xcc | [CH5_LLT_SADDR](#CH5_LLT_SADDR) | dma link list address register|
|0xd0 | [CH5_CURRENT_SIZE](#CH5_CURRENT_SIZE) | transmitted length of the current channel register|
|0xd4 | [CH5_CURRENT_LLT](#CH5_CURRENT_LLT) | Linked list address being processed register|
|0xd8 | [CH5_CURRENT_SADDR](#CH5_CURRENT_SADDR)|source address of the current transfer register|
|0xdc | [CH5_CURRENT_DADDR](#CH5_CURRENT_DADDR)|destination address of the current transfer register|
|0xe0 | [CH6_CTL](#CH6_CTL) | pdma control register|
|0xe4 | [CH6_STATUS](#CH6_STATUS) | pdma status register|
|0xe8 | [CH6_CFG](#CH6_CFG) | pdma config register|
|0xec | [CH6_LLT_SADDR](#CH6_LLT_SADDR) | dma link list address register|
|0xf0 | [CH6_CURRENT_SIZE](#CH6_CURRENT_SIZE) | transmitted length of the current channel register|
|0xf4 | [CH6_CURRENT_LLT](#CH6_CURRENT_LLT) | Linked list address being processed register|
|0xf8 | [CH6_CURRENT_SADDR](#CH6_CURRENT_SADDR)|source address of the current transfer register|
|0xfc | [CH6_CURRENT_DADDR](#CH6_CURRENT_DADDR)|destination address of the current transfer register|
|0x100 | [CH7_CTL](#CH7_CTL) | pdma control register|
|0x104 | [CH7_STATUS](#CH7_STATUS) | pdma status register|
|0x108 | [CH7_CFG](#CH7_CFG) | pdma config register|
|0x10c | [CH7_LLT_SADDR](#CH7_LLT_SADDR) | dma link list address register|
|0x110 | [CH7_CURRENT_SIZE](#CH7_CURRENT_SIZE) | transmitted length of the current channel register|
|0x114 | [CH7_CURRENT_LLT](#CH7_CURRENT_LLT) | Linked list address being processed register|
|0x118 | [CH7_CURRENT_SADDR](#CH7_CURRENT_SADDR)|source address of the current transfer register|
|0x11c | [CH7_CURRENT_DADDR](#CH7_CURRENT_DADDR)|destination address of the current transfer register|

#### 2.5.1.6 Register Description

**PDMA_CH_EN** <a id="PDMA_CH_EN"></a><br>
PDMA_CH_EN is a channel enable register .<br>
Offset Address : 0x0 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|7:0 |pdma_channel_enable |0x0 |RW | 0x1:Open channel 0x0: close channel |

**PDMA_INT_MASK** <a id="PDMA_INT_MASK"></a><br>
PDMA_INT_MASK is a Interrupt bit mask register.<br>
Offset Address : 0x4 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:24 |chx_dev_tout_mask |0x0 |RW | Shield pdma timeout interrupt|
|23:16 |chx_llt_pause_mask |0x0 |RW | Shield pdma transfer pause interrupt|
|15:8 |chx_llt_item_int_mask |0x0 |RW | Shield pdma node transmission completed interrupt|
|7:0    |chx_tr_done_mask |0x0 |RW | Shield pdma  transmission completed interrupt bit0|

**PDMA_INT_STATUS** <a id="PDMA_INT_STATUS"></a><br>
PDMA_INT_STATUS is a Interrupt status register.<br>
Offset Address : 0x8 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:24 |chx_dev_tout_int |0x0 |RW | pdma timeout interrupt|
|23:16 |chx_llt_pause_int |0x0 |RW | pdma transfer pause interrupt|
|15:8 |chx_llt_item_int |0x0 |RW | pdma node transmission completed interrupt|
|7:0    |chx_tr_done_int |0x0 |RW | pdma  transmission completed interrupt|

**CH0_CTL** <a id="CH0_CTL"></a><br>
CH0_CTL is a  pdma control register.<br>
Offset Address : 0x20 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|2 |ch0_resume |0x0 |WO | Control the pdma channel to resume transmission|
|1 |ch0_stop |0x0 |WO | Control the pdma channel to stop transmission|
|0    |ch0_start |0x0 |WO | Control the pdma channel to start transmission|

**CH0_STATUS** <a id="CH0_STATUS"></a><br>
CH0_STATUS is a  pdma status register.<br>
Offset Address : 0x24 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|1 |ch0_pause |0x0 |RO | Whether the pdma is paused|
|0 |ch0_busy |0x0 |RO | Whether the pdma is in the transmission state|

**CH0_CFG** <a id="CH0_CFG"></a><br>
CH0_CFG is a  pdma config register.<br>
Offset Address : 0x28 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|27:16 |ch0_dev_tout |0x0 |RW | DMA channel 0 peripheral device DataReq timeout counter initial value.  When reading from or writing to peripheral device, a timeout counter runs while channel waiting for device DataReq. If DataReq keep deasserting when this counter down counts to 0, current data transfer session will be stopped. <br>0x8: 8 cycles;<br>0x9: 9 cycles;<br>0xA: 10 cycles;<br>0xB: 11 cycles;<br>. . . . . . <br>0xFFF: 4095 timer cycles;<br>others: forbidden.|
|15:12 |ch0_priority |0x0 |RW | Transfer channel 0 priority configuration bits.  Valid value can be 1 to 15.  A greater value means higher priority.|
|11:8|ch0_dev_blen |0x0 |RW | The burst length of the transaction used to read data from or write data to peripheral devices.<br>0x0: single burst;<br>0x1: burst 2;<br>0x2: burst 3 ;<br>       . . . . . .<br>0xF: burst 16.|
|5:4 |ch0_dat_endian |0x0 |RW | This bit field is used to specify the byte order of transmitted data.<br>0x0: Default configuration, no adjustment;<br>0x1: The transmission length is 2 bytes,and endian swap;<br>0x2: The transmission length is 4 bytes,and endian swap;<br>0x3: The transmission length is 8 bytes,and endian swap;|
|2:1 |ch0_dev_hsize |0x0 |RW | The bit width of a single data word provided by or sent to peripheral device.<br>0x0: one byte;<br>0x1: two bytes;<br>0x2: four bytes.|
|0 |ch0_src_type |0x0 |RW | Transfer channel  data source side device type. <br>0x0: system memory or SRAM area with continous access address; <br>0x1: peripheral device FIFO mapped to a fixed register address.|

**CH0_LLT_SADDR** <a id="CH0_LLT_SADDR"></a><br>
CH0_LLT_SADDR is a channel link list address register <br>
Offset Address : 0x2c Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:0 |ch0_llt_saddr |0x0 |RW | This parameter is used to specify the starting entry address of the linked list block allocated to the DMA channel.|

**CH0_CURRENT_LLT** <a id="CH0_CURRENT_LLT"></a><br>
CH0_CURRENT_LLT is a Linked list address being processed register .<br>
Offset Address : 0x30 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:0 |ch0_next_linklist |0x0 |RW | The next linked list address of the current working pdma, used for debugging.|

**CH0_CURRENT_SIZE** <a id="CH0_CURRENT_SIZE"></a><br>
CH0_CURRENT_SIZE is a The transmitted length of the current channel register .<br>
Offset Address : 0x34 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:0 |ch0_current_size |0x0 |RW | The total length of data transported by pdma, used for debugging.|

**CH0_CURRENT_SADDR** <a id="CH0_CURRENT_SADDR"></a><br>
CH0_CURRENT_SADDR is a source address of the current transfer register .<br>
Offset Address : 0x38 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:0 |ch0_current_saddr |0x0 |RW | The source address of the current read request sent by the pdma, used for debugging|

**CH0_CURRENT_DADDR** <a id="CH0_CURRENT_DADDR"></a><br>
CH0_CURRENT_DADDR is a destination address of the current transfer register .<br>
Offset Address : 0x3c Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:0 |ch0_current_daddr |0x0 |RW | The target address of the current write request sent by the pdma, which is used for debugging.|

**CH1_CTL** <a id="CH1_CTL"></a><br>
CH1_CTL is a  pdma control register.<br>
Offset Address : 0x40 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|2 |ch1_resume |0x0 |WO | Control the pdma channel to resume transmission|
|1 |ch1_stop |0x0 |WO | Control the pdma channel to stop transmission|
|0    |ch1_start |0x0 |WO | Control the pdma channel to start transmission|

**CH1_STATUS** <a id="CH1_STATUS"></a><br>
CH1_STATUS is a  pdma status register.<br>
Offset Address : 0x44 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|1 |ch1_pause |0x0 |RO | Whether the pdma is paused|
|0 |ch1_busy |0x0 |RO | Whether the pdma is in the transmission state|

**CH1_CFG** <a id="CH1_CFG"></a><br>
|CH1_CFG is a  pdma config register.<br>
|Offset Address : 0x48 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|27:16 |ch1_dev_tout |0x0 |RW | DMA channel 0 peripheral device DataReq timeout counter initial value.  When reading from or writing to peripheral device, a timeout counter runs while channel waiting for device DataReq. If DataReq keep deasserting when this counter down counts to 0, current data transfer session will be stopped.<br>0x8: 8 cycles;<br>0x9: 9 cycles;<br>0xA: 10 cycles;<br>0xB: 11 cycles;<br>. . . . . .<br>0xFFF: 4095 timer cycles;<br>others: forbidden.|
|15:12 |ch1_priority |0x0 |RW | Transfer channel 0 priority configuration bits.  Valid value can be 1 to 15.  A greater value means higher priority.|
|11:8|ch1_dev_blen |0x0 |RW | The burst length of the transaction used to read data from or write data to peripheral devices.<br>0x0: single burst;<br>0x1: burst 2;<br>0x2: burst 3 ;<br>       . . . . . .<br>0xF: burst 16.|
|5:4 |ch1_dat_endian |0x0 |RW | This bit field is used to specify the byte order of transmitted data.<br>0x0: Default configuration, no adjustment;<br>0x1: The transmission length is 2 bytes,and endian swap;<br>0x2: The transmission length is 4 bytes,and endian swap;<br>0x3: The transmission length is 8 bytes,and endian swap;|
|2:1 |ch1_dev_hsize |0x0 |RW | The bit width of a single data word provided by or sent to peripheral device.<br>0x0: one byte;<br>0x1: two bytes;<br>0x2: four bytes.|
|0 |ch1_src_type |0x0 |RW | Transfer channel  data source side device type. <br>0x0: system memory or SRAM area with continous access address; <br>0x1: peripheral device FIFO mapped to a fixed register address.|

**CH1_LLT_SADDR** <a id="CH1_LLT_SADDR"></a><br>
CH1_LLT_SADDR is a channel link list address register .<br>
Offset Address : 0x4c Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:0 |ch1_llt_saddr |0x0 |RW | This parameter is used to specify the starting entry address of the linked list block allocated to the DMA channel.|

**CH1_CURRENT_LLT** <a id="CH1_CURRENT_LLT"></a><br>
CH1_CURRENT_LLT is a Linked list address being processed register .<br>
Offset Address : 0x50 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:0 |ch1_next_linklist |0x0 |RW | The next linked list address of the current working pdma, used for debugging.|

**CH1_CURRENT_SIZE** <a id="CH1_CURRENT_SIZE"></a><br>
CH1_CURRENT_SIZE is a The transmitted length of the current channel register .<br>
Offset Address : 0x54 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:0 |ch1_current_size |0x0 |RW | The total length of data transported by pdma, used for debugging.|

**CH1_CURRENT_SADDR** <a id="CH1_CURRENT_SADDR"></a><br>
CH1_CURRENT_SADDR is a source address of the current transfer register .<br>
Offset Address : 0x58 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:0 |ch1_current_saddr |0x0 |RW | The source address of the current read request sent by the pdma, used for debugging|

**CH1_CURRENT_DADDR** <a id="CH1_CURRENT_DADDR"></a><br>
CH1_CURRENT_DADDR is a destination address of the current transfer register .<br>
Offset Address : 0x5c Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:0 |ch1_current_daddr |0x0 |RW | The target address of the current write request sent by the pdma, which is used for debugging.|

**CH2_CTL** <a id="CH2_CTL"></a><br>
CH2_CTL is a  pdma control register.<br>
Offset Address : 0x60 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|2 |ch2_resume |0x0 |WO | Control the pdma channel to resume transmission|
|1 |ch2_stop |0x0 |WO | Control the pdma channel to stop transmission|
|0    |ch2_start |0x0 |WO | Control the pdma channel to start transmission|

**CH2_STATUS** <a id="CH2_STATUS"></a><br>
CH2_STATUS is a  pdma status register.<br>
Offset Address : 0x64 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|1 |ch2_pause |0x0 |RO | Whether the pdma is paused|
|0 |ch2_busy  |0x0 |RO | Whether the pdma is in the transmission state|

**CH2_CFG** <a id="CH2_CFG"></a><br>
CH2_CFG is a  pdma config register.<br>
Offset Address : 0x68 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|27:16 |ch2_dev_tout |0x0 |RW | DMA channel 0 peripheral device DataReq timeout counter initial value.  When reading from or writing to peripheral device, a timeout counter runs while channel waiting for device DataReq. If DataReq keep deasserting when this counter down counts to 0, current data transfer session will be stopped.<br>0x8: 8 cycles;<br>0x9: 9 cycles;<br>0xA: 10 cycles;<br>0xB: 11 cycles;<br>. . . . . .<br>0xFFF: 4095 timer cycles;<br>others: forbidd.|
|15:12 |ch2_priority |0x0 |RW | Transfer channel 0 priority configuration bits.  Valid value can be 1 to 15.  A greater value means higher priority.|
|11:8|ch2_dev_blen |0x0 |RW | The burst length of the transaction used to read data from or write data to peripheral devices.<br>0x0: single burst;<br>0x1: burst 2;<br>0x2: burst 3 ;<br>       . . . . . .<br>0xF: burst 16.|
|5:4 |ch2_dat_endian |0x0 |RW | This bit field is used to specify the byte order of transmitted data.<br>0x0: Default configuration, no adjustment;<br>0x1: The transmission length is 2 bytes,and endian swap;<br>0x2: The transmission length is 4 bytes,and endian swap;<br>0x3: The transmission length is 8 bytes,and endian swap;|
|2:1 |ch2_dev_hsize |0x0 |RW | The bit width of a single data word provided by or sent to peripheral device.<br>0x0: one byte;<br>0x1: two bytes;<br>0x2: four bytes.|
|0 |ch2_src_type |0x0 |RW | Transfer channel  data source side device type. <br>0x0: system memory or SRAM area with continous access address; <br>0x1: peripheral device FIFO mapped to a fixed register address.|

**CH2_LLT_SADDR** <a id="CH2_LLT_SADDR"></a><br>
CH2_LLT_SADDR is a channel link list address register .<br>
Offset Address : 0x6c Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:0 |ch2_llt_saddr |0x0 |RW | This parameter is used to specify the starting entry address of the linked list block allocated to the DMA channel.|

**CH2_CURRENT_LLT** <a id="CH2_CURRENT_LLT"></a><br>
CH2_CURRENT_LLT is a Linked list address being processed register .<br>
Offset Address : 0x70 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:0 |ch2_next_linklist |0x0 |RW | The next linked list address of the current working pdma, used for debugging.|

**CH2_CURRENT_SIZE** <a id="CH2_CURRENT_SIZE"></a><br>
CH2_CURRENT_SIZE is a The transmitted length of the current channel register .<br>
Offset Address : 0x74 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:0 |ch2_current_size |0x0 |RW | The total length of data transported by pdma, used for debugging.|

**CH2_CURRENT_SADDR** <a id="CH2_CURRENT_SADDR"></a><br>
CH2_CURRENT_SADDR is a source address of the current transfer register .<br>
Offset Address : 0x78 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:0 |ch2_current_saddr |0x0 |RW | The source address of the current read request sent by the pdma, used for debugging|

**CH2_CURRENT_DADDR** <a id="CH2_CURRENT_DADDR"></a><br>
CH2_CURRENT_DADDR is a destination address of the current transfer register .<br>
Offset Address : 0x7c Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:0 |ch2_current_daddr |0x0 |RW | The target address of the current write request sent by the pdma, which is used for debugging.|

**CH3_CTL** <a id="CH3_CTL"></a><br>
CH3_CTL is a  pdma control register.<br>
Offset Address : 0x80 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|2 |ch3_resume |0x0 |WO | Control the pdma channel to resume transmission|
|1 |ch3_stop |0x0 |WO | Control the pdma channel to stop transmission|
|0 |ch3_start |0x0 |WO | Control the pdma channel to start transmission|

**CH3_STATUS** <a id="CH3_STATUS"></a><br>
CH3_STATUS is a  pdma status register.<br>
Offset Address : 0x84 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|1 |ch3_pause |0x0 |RO | Whether the pdma is paused|
|0 |ch3_busy |0x0 |RO | Whether the pdma is in the transmission state|

**CH3_CFG** <a id="CH3_CFG"></a><br>
CH3_CFG is a  pdma config register.<br>
Offset Address : 0x84 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|27:16 |ch3_dev_tout |0x0 |RW | DMA channel 0 peripheral device DataReq timeout counter initial value.  When reading from or writing to peripheral device, a timeout counter runs while channel waiting for device DataReq. If DataReq keep deasserting when this counter down counts to 0, current data transfer session will be stopped.<br>0x8: 8 cycles;<br>0x9: 9 cycles;<br>0xA: 10 cycles;<br>0xB: 11 cycles;<br>. . . . . .<br>0xFFF: 4095 timer cycles;<br>others: forbidden.|
|15:12 |ch3_priority |0x0 |RW | Transfer channel 0 priority configuration bits.  Valid value can be 1 to 15.  A greater value means higher priority.|
|11:8|ch3_dev_blen |0x0 |RW | The burst length of the transaction used to read data from or write data to peripheral devices.<br>0x0: single burst;<br>0x1: burst 2;<br>0x2: burst 3 ;<br>       . . . . . .<br>0xF: burst 16.|
|5:4 |ch3_dat_endian |0x0 |RW | This bit field is used to specify the byte order of transmitted data.<br>0x0: Default configuration, no adjustment;<br>0x1: The transmission length is 2 bytes,and endian swap;<br>0x2: The transmission length is 4 bytes,and endian swap;<br>0x3: The transmission length is 8 bytes,and endian swap;|
|2:1 |ch3_dev_hsize |0x0 |RW | The bit width of a single data word provided by or sent to peripheral device.<br>0x0: one byte;<br>0x1: two bytes;<br>0x2: four bytes.|
|0 |ch3_src_type |0x0 |RW | Transfer channel  data source side device type. <br>0x0: system memory or SRAM area with continous access address; <br>0x1: peripheral device FIFO mapped to a fixed register address.|

**CH3_LLT_SADDR** <a id="CH3_LLT_SADDR"></a><br>
CH3_LLT_SADDR is a channel link list address register .<br>
Offset Address : 0x88 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:0 |ch3_llt_saddr |0x0 |RW | This parameter is used to specify the starting entry address of the linked list block allocated to the DMA channel.|

**CH3_CURRENT_LLT** <a id="CH3_CURRENT_LLT"></a><br>
CH3_CURRENT_LLT is a Linked list address being processed register .<br>
Offset Address : 0x8c Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:0 |ch3_next_linklist |0x0 |RW | The next linked list address of the current working pdma, used for debugging.|

**CH3_CURRENT_SIZE** <a id="CH3_CURRENT_SIZE"></a><br>
CH3_CURRENT_SIZE is a The transmitted length of the current channel register .<br>
Offset Address : 0x90 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:0 |ch3_current_size |0x0 |RW | The total length of data transported by pdma, used for debugging.|

**CH3_CURRENT_SADDR** <a id="CH3_CURRENT_SADDR"></a><br>
CH3_CURRENT_SADDR is a source address of the current transfer register .<br>
Offset Address : 0x94 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:0 |ch3_current_saddr |0x0 |RW | The source address of the current read request sent by the pdma, used for debugging|

**CH3_CURRENT_DADDR** <a id="CH3_CURRENT_DADDR"></a><br>
CH3_CURRENT_DADDR is a destination address of the current transfer register .<br>
Offset Address : 0x98 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:0 |ch3_current_daddr |0x0 |RW | The target address of the current write request sent by the pdma, which is used for debugging.|

**CH4_CTL** <a id="CH4_CTL"></a><br>
CH4_CTL is a  pdma control register.<br>
Offset Address : 0xa0 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|2 |ch4_resume |0x0 |WO | Control the pdma channel to resume transmission|
|1 |ch4_stop |0x0 |WO | Control the pdma channel to stop transmission|
|0    |ch4_start |0x0 |WO | Control the pdma channel to start transmission|

**CH4_STATUS** <a id="CH4_STATUS"></a><br>
CH4_STATUS is a  pdma status register.<br>
Offset Address : 0xa4 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|1 |ch4_pause |0x0 |RO | Whether the pdma is paused|
|0 |ch4_busy |0x0 |RO | Whether the pdma is in the transmission state|

**CH4_CFG** <a id="CH4_CFG"></a><br>
CH4_CFG is a  pdma config register.<br>
Offset Address : 0xa8 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|27:16 |ch4_dev_tout |0x0 |RW | DMA channel 0 peripheral device DataReq timeout counter initial value.  When reading from or writing to peripheral device, a timeout counter runs while channel waiting for device DataReq. If DataReq keep deasserting when this counter down counts to 0, current data transfer session will be stopped.<br>0x8: 8 cycles;<br>0x9: 9 cycles;<br>0xA: 10 cycles;<br>0xB: 11 cycles;<br>. . . . . .<br>0xFFF: 4095 timer cycles;<br>others: forbidden.|
|15:12 |ch0_priority |0x0 |RW | Transfer channel 0 priority configuration bits.  Valid value can be 1 to 15.  A greater value means higher priority.|
|11:8|ch4_dev_blen |0x0 |RW | The burst length of the transaction used to read data from or write data to peripheral devices.<br>0x0: single burst;<br>0x1: burst 2;<br>0x2: burst 3 ;<br>       . . . . . .<br>0xF: burst 16.|
|5:4 |ch4_dat_endian |0x0 |RW | This bit field is used to specify the byte order of transmitted data.<br>0x0: Default configuration, no adjustment;<br>0x1: The transmission length is 2 bytes,and endian swap;<br>0x2: The transmission length is 4 bytes,and endian swap;<br>0x3: The transmission length is 8 bytes,and endian swap;|
|2:1 |ch4_dev_hsize |0x0 |RW | The bit width of a single data word provided by or sent to peripheral device.<br>0x0: one byte;<br>0x1: two bytes;<br>0x2: four bytes.|
|0 |ch4_src_type |0x0 |RW | Transfer channel  data source side device type. <br>0x0: system memory or SRAM area with continous access address; <br>0x1: peripheral device FIFO mapped to a fixed register address.|

**CH4_LLT_SADDR** <a id="CH4_LLT_SADDR"></a><br>
CH4_LLT_SADDR is a channel link list address register .<br>
Offset Address : 0xac Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:0 |ch4_llt_saddr |0x0 |RW | This parameter is used to specify the starting entry address of the linked list block allocated to the DMA channel.|

**CH4_CURRENT_LLT** <a id="CH4_CURRENT_LLT"></a><br>
CH4_CURRENT_LLT is a Linked list address being processed register .<br>
Offset Address : 0xb0 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:0 |ch4_next_linklist |0x0 |RW | The next linked list address of the current working pdma, used for debugging.|

**CH4_CURRENT_SIZE** <a id="CH4_CURRENT_SIZE"></a><br>
CH4_CURRENT_SIZE is a The transmitted length of the current channel register .<br>
Offset Address : 0xb4 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:0 |ch4_current_size |0x0 |RW | The total length of data transported by pdma, used for debugging.|

**CH4_CURRENT_SADDR** <a id="CH4_CURRENT_SADDR"></a><br>
CH4_CURRENT_SADDR is a source address of the current transfer register .<br>
Offset Address : 0xb8 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:0 |ch4_current_saddr |0x0 |RW | The source address of the current read request sent by the pdma, used for debugging|

**CH4_CURRENT_DADDR** <a id="CH4_CURRENT_DADDR"></a><br>
CH4_CURRENT_DADDR is a destination address of the current transfer register .<br>
Offset Address : 0xbc Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:0 |ch4_current_daddr |0x0 |RW | The target address of the current write request sent by the pdma, which is used for debugging.|

**CH5_CTL** <a id="CH5_CTL"></a><br>
CH5_CTL is a  pdma control register.<br>
Offset Address : 0xc0 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|2 |ch5_resume |0x0 |WO | Control the pdma channel to resume transmission|
|1 |ch5_stop |0x0 |WO | Control the pdma channel to stop transmission|
|0    |ch5_start |0x0 |WO | Control the pdma channel to start transmission|

**CH5_STATUS** <a id="CH5_STATUS"></a><br>
CH5_STATUS is a  pdma status register.<br>
Offset Address : 0xc4 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|1 |ch5_pause |0x0 |RO | Whether the pdma is paused|
|0 |ch5_busy |0x0 |RO | Whether the pdma is in the transmission state|

**CH5_CFG** <a id="CH5_CFG"></a><br>
CH5_CFG is a  pdma config register.<br>
Offset Address : 0xc8 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|27:16 |ch5_dev_tout |0x0 |RW | DMA channel 0 peripheral device DataReq timeout counter initial value.  When reading from or writing to peripheral device, a timeout counter runs while channel waiting for device DataReq. If DataReq keep deasserting when this counter down counts to 0, current data transfer session will be stopped.<br>0x8: 8 cycles;<br>0x9: 9 cycles;<br>0xA: 10 cycles;<br>0xB: 11 cycles;<br>. . . . . .<br>0xFFF: 4095 timer cycles;<br>others: forbidden.|
|15:12 |ch5_priority |0x0 |RW | Transfer channel 0 priority configuration bits.  Valid value can be 1 to 15.  A greater value means higher priority.|
|11:8|ch5_dev_blen |0x0 |RW | The burst length of the transaction used to read data from or write data to peripheral devices.<br>0x0: single burst;<br>0x1: burst 2;<br>0x2: burst 3 ;<br>       . . . . . .<br>0xF: burst 16.|
|5:4 |ch5_dat_endian |0x0 |RW | This bit field is used to specify the byte order of transmitted data.<br>0x0: Default configuration, no adjustment;<br>0x1: The transmission length is 2 bytes,and endian swap;<br>0x2: The transmission length is 4 bytes,and endian swap;<br>0x3: The transmission length is 8 bytes,and endian swap;|
|2:1 |ch5_dev_hsize |0x0 |RW | The bit width of a single data word provided by or sent to peripheral device.<br>0x0: one byte;<br>0x1: two bytes;<br>0x2: four bytes.|
|0 |ch5_src_type |0x0 |RW | Transfer channel  data source side device type. <br>0x0: system memory or SRAM area with continous access address; <br>0x1: peripheral device FIFO mapped to a fixed register address.|

**CH5_LLT_SADDR** <a id="CH5_LLT_SADDR"></a><br>
CH5_LLT_SADDR is a channel link list address register .<br>
Offset Address : 0xcc Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:0 |ch5_llt_saddr |0x0 |RW | This parameter is used to specify the starting entry address of the linked list block allocated to the DMA channel.|

**CH5_CURRENT_LLT** <a id="CH5_CURRENT_LLT"></a><br>
CH5_CURRENT_LLT is a Linked list address being processed register .<br>
Offset Address : 0xd0 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:0 |ch5_next_linklist |0x0 |RW | The next linked list address of the current working pdma, used for debugging.|

**CH5_CURRENT_SIZE** <a id="CH5_CURRENT_SIZE"></a><br>
CH5_CURRENT_SIZE is a The transmitted length of the current channel register .<br>
Offset Address : 0xd4 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:0 |ch5_current_size |0x0 |RW | The total length of data transported by pdma, used for debugging.|

**CH5_CURRENT_SADDR** <a id="CH5_CURRENT_SADDR"></a><br>
CH5_CURRENT_SADDR is a source address of the current transfer register .<br>
Offset Address : 0xd8 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:0 |ch5_current_saddr |0x0 |RW | The source address of the current read request sent by the pdma, used for debugging|

**CH5_CURRENT_DADDR** <a id="CH5_CURRENT_DADDR"></a><br>
CH5_CURRENT_DADDR is a destination address of the current transfer register .<br>
Offset Address : 0xdc Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:0 |ch5_current_daddr |0x0 |RW | The target address of the current write request sent by the pdma, which is used for debugging.|

**CH6_CTL** <a id="CH6_CTL"></a><br>
CH6_CTL is a  pdma control register.<br>
Offset Address : 0xe0 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|2 |ch6_resume |0x0 |WO | Control the pdma channel to resume transmission|
|1 |ch6_stop |0x0 |WO | Control the pdma channel to stop transmission|
|0    |ch6_start |0x0 |WO | Control the pdma channel to start transmission|

**CH6_STATUS** <a id="CH6_STATUS"></a><br>
CH6_STATUS is a  pdma status register.<br>
Offset Address : 0xe4 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|1 |ch6_pause |0x0 |RO | Whether the pdma is paused|
|0 |ch6_busy |0x0 |RO | Whether the pdma is in the transmission state|

**CH6_CFG** <a id="CH6_CFG"></a><br>
CH6_CFG is a  pdma config register.<br>
Offset Address : 0xe8 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|27:16 |ch6_dev_tout |0x0 |RW | DMA channel 0 peripheral device DataReq timeout counter initial value.  When reading from or writing to peripheral device, a timeout counter runs while channel waiting for device DataReq. If DataReq keep deasserting when this counter down counts to 0, current data transfer session will be stopped.<br>0x8: 8 cycles;<br>0x9: 9 cycles;<br>0xA: 10 cycles;<br>0xB: 11 cycles;<br>. . . . . .<br>0xFFF: 4095 timer cycles;<br>others: forbidden.|
|15:12 |ch0_priority |0x0 |RW | Transfer channel 0 priority configuration bits.  Valid value can be 1 to 15.  A greater value means higher priority.|
|11:8|ch6_dev_blen |0x0 |RW | The burst length of the transaction used to read data from or write data to peripheral devices.<br>0x0: single burst;<br>0x1: burst 2;<br>0x2: burst 3 ;<br>       . . . . . .<br>0xF: burst 16.|
|5:4 |ch6_dat_endian |0x0 |RW | This bit field is used to specify the byte order of transmitted data.<br>0x0: Default configuration, no adjustment;<br>0x1: The transmission length is 2 bytes,and endian swap;<br>0x2: The transmission length is 4 bytes,and endian swap;<br>0x3: The transmission length is 8 bytes,and endian swap;|
|2:1 |ch6_dev_hsize |0x0 |RW | The bit width of a single data word provided by or sent to peripheral device.<br>0x0: one byte;<br>0x1: two bytes;<br>0x2: four bytes.|
|0 |ch6_src_type |0x0 |RW | Transfer channel  data source side device type. <br>0x0: system memory or SRAM area with continous access address; <br>0x1: peripheral device FIFO mapped to a fixed register address.|

**CH6_LLT_SADDR** <a id="CH6_LLT_SADDR"></a><br>
CH6_LLT_SADDR is a channel link list address register .<br>
Offset Address : 0xec Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:0 |ch6_llt_saddr |0x0 |RW | This parameter is used to specify the starting entry address of the linked list block allocated to the DMA channel.|

**CH6_CURRENT_LLT** <a id="CH6_CURRENT_LLT"></a><br>
CH6_CURRENT_LLT is a Linked list address being processed register .<br>
Offset Address : 0xf0 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:0 |ch6_next_linklist |0x0 |RW | The next linked list address of the current working pdma, used for debugging.|

**CH6_CURRENT_SIZE** <a id="CH6_CURRENT_SIZE"></a><br>
CH6_CURRENT_SIZE is a The transmitted length of the current channel register .<br>
Offset Address : 0xf4 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:0 |ch6_current_size |0x0 |RW | The total length of data transported by pdma, used for debugging.|

**CH6_CURRENT_SADDR** <a id="CH6_CURRENT_SADDR"></a><br>
CH6_CURRENT_SADDR is a source address of the current transfer register .<br>
Offset Address : 0xf8 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:0 |ch6_current_saddr |0x0 |RW | The source address of the current read request sent by the pdma, used for debugging|

**CH6_CURRENT_DADDR** <a id="CH6_CURRENT_DADDR"></a><br>
CH0_CURRENT_DADDR is a destination address of the current transfer register .<br>
Offset Address : 0xfc Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:0 |ch6_current_daddr |0x0 |RW | The target address of the current write request sent by the pdma, which is used for debugging.|

**CH7_CTL** <a id="CH7_CTL"></a><br>
CH7_CTL is a  pdma control register.<br>
Offset Address : 0x100 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|2 |ch7_resume |0x0 |WO | Control the pdma channel to resume transmission|
|1 |ch7_stop |0x0 |WO | Control the pdma channel to stop transmission|
|0    |ch7_start |0x0 |WO | Control the pdma channel to start transmission|

**CH7_STATUS** <a id="CH7_STATUS"></a><br>
CH7_STATUS is a  pdma status register.<br>
Offset Address : 0x104 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|1 |ch7_pause |0x0 |RO | Whether the pdma is paused|
|0 |ch7_busy |0x0 |RO | Whether the pdma is in the transmission state|

**CH7_CFG** <a id="CH7_CFG"></a><br>
CH7_CFG is a  pdma config register.<br>
Offset Address : 0x108 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|27:16 |ch7_dev_tout |0x0 |RW | DMA channel 0 peripheral device DataReq timeout counter initial value.  When reading from or writing to peripheral device, a timeout counter runs while channel waiting for device DataReq. If DataReq keep deasserting when this counter down counts to 0, current data transfer session will be stopped.<br>0x8: 8 cycles;<br>0x9: 9 cycles;<br>0xA: 10 cycles;<br>0xB: 11 cycles;<br>. . . . . .<br>0xFFF: 4095 timer cycles;<br>others: forbidden.|
|15:12 |ch7_priority |0x0 |RW | Transfer channel 0 priority configuration bits.  Valid value can be 1 to 15.  A greater value means higher priority.|
|11:8|ch7_dev_blen |0x0 |RW | The burst length of the transaction used to read data from or write data to peripheral devices.<br>0x0: single burst;<br>0x1: burst 2;<br>0x2: burst 3 ;<br>       . . . . . .<br>0xF: burst 16.|
|5:4 |ch7_dat_endian |0x0 |RW | This bit field is used to specify the byte order of transmitted data.<br>0x0: Default configuration, no adjustment;<br>0x1: The transmission length is 2 bytes,and endian swap;<br>0x2: The transmission length is 4 bytes,and endian swap;<br>0x3: The transmission length is 8 bytes,and endian swap;|
|2:1 |ch7_dev_hsize |0x0 |RW | The bit width of a single data word provided by or sent to peripheral device.<br>0x0: one byte;<br>0x1: two bytes;<br>0x2: four bytes.|
|0 |ch7_src_type |0x0 |RW | Transfer channel  data source side device type. <br>0x0: system memory or SRAM area with continous access address; <br>0x1: peripheral device FIFO mapped to a fixed register address.|

**CH7_LLT_SADDR** <a id="CH7_LLT_SADDR"></a><br>
CH7_LLT_SADDR is a channel link list address register .<br>
Offset Address : 0x10c Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:0 |ch7_llt_saddr |0x0 |RW | This parameter is used to specify the starting entry address of the linked list block allocated to the DMA channel.|

**CH7_CURRENT_LLT** <a id="CH7_CURRENT_LLT"></a><br>
CH7_CURRENT_LLT is a Linked list address being processed register .<br>
Offset Address : 0x110 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:0 |ch7_next_linklist |0x0 |RW | The next linked list address of the current working pdma, used for debugging.|

**CH7_CURRENT_SIZE** <a id="CH7_CURRENT_SIZE"></a><br>
CH7_CURRENT_SIZE is a The transmitted length of the current channel register .<br>
Offset Address : 0x114 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:0 |ch7_current_size |0x0 |RW | The total length of data transported by pdma, used for debugging.|

**CH7_CURRENT_SADDR** <a id="CH7_CURRENT_SADDR"></a><br>
CH7_CURRENT_SADDR is a source address of the current transfer register .<br>
Offset Address : 0x118 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:0 |ch7_current_saddr |0x0 |RW | The source address of the current read request sent by the pdma, used for debugging|

**CH7_CURRENT_DADDR** <a id="CH7_CURRENT_DADDR"></a><br>
CH7_CURRENT_DADDR is a destination address of the current transfer register .<br>
Offset Address : 0x11c Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:0 |ch7_current_daddr |0x0 |RW | The target address of the current write request sent by the pdma, which is used for debugging.|

### 2.5.2 SDMA

#### 2.5.2.1 Overview

&#8195; &#8195;SDMA (System Direct Memory Access) has the capability of high-speed data transmission without using CPU, it supports data transfer within DDR or SRAM, or between DDR and SRAM.

#### 2.5.2.2 Features

The SDMA has the following features:

- Provides four DMA channels：ch0,ch1,ch2 and ch3
- The axi data width is 64-bit
- The max axi burst length is 16
- Supports configurable axi transaction outstanding numbers: the max outstanding number of ch0,ch2,ch3 is 2, the max outstanding number of ch1 is 16
- Supports configurable data endian
- Supports data transfer with the linked list
- Supports configurable weight-based channel priority arbitration
- Supports lowpower mode：each channel supports auto clock gate
- Supports specified data transfer for decompression module using ch0 and ch1

#### 2.5.2.3 Block Diagram

[Figure 2-5-2](#Figure_2-5-2) Gsdma Block Diagram
<center>
<a id=Figure_2-5-2></a>

![](./pictures/sdma/gsdma_block.png)</center>
&#8195; &#8195;The sdma and gdma share one dma architecture, names as gsdma.the gsdma has 1 master data transfer interface and 1 slave config interface, the master interface is axi4 and the slave interface is apb2.0. Both the sdma and gdma access to the master interface through the arbiter and they share the base address of the register space.

#### 2.5.2.4 Functional Description

**channel priority arbitration**
&#8195; &#8195;since sdma and gdma are based on the gsdma architecture, they both follow the same arbitration mechanism.A weight-based channel arbitration mechanism is used here. The arbitration for reading/writing the master port are both implemented based on this method. The mechanism is described below.
The GSDMA_WEIGTH register can be divided into eight 3-bit fields, and each field corresponds to an arbitration code. These eight arbitration codes are connected in series base on a circular manner, and a shift is performed each time an arbitration action is completed. Every 8 consecutive requests for arbitration actions constitute an arbitration cycle (there may be only one channel in a certain arbitration requesting to use the AXI master port, but this situation is still regarded as a valid arbitration action), and the current status is updated every time an arbitration action is completed.
The arbitration code has 5 values: 0, 1, 2, 3, 4.
When the arbitration code is '0', the channel priority is defined as: ch0 > ch1 > ch2 > ch3>gdma;
When the arbitration code is '1', the channel priority is defined as: ch1 > ch2 > ch3 > gdma>ch0;
When the arbitration code is '2', the channel priority is defined as: ch2 > ch3 >gdma> ch0 > ch1;
When the arbitration code is '3', the channel priority is defined as: ch3 >gdma> ch0 > ch1 > ch2;
When the arbitration code is '4', the channel priority is defined as: gdma > ch0 > ch1 > ch2 > ch3.
Assuming that the value of the GSDMA_WEIGTH register is configured as 0_1_2_4_4_4_3_0, these 8 values correspond to 8 arbitration actions. From this configuration value, it can be seen that channel 4 (gdma) has the largest weight, followed by channel 0, and finally channels 1, 2, and 3.
**Linked List Transfer**
&#8195; &#8195;The SDMA linked list takes 24bytes as a node. The content of the linked list is placed in the memory space and The register CHx_LLT_SADDR is used to specify the entry address of the starting linked list. The linked list address needs to be 8bytes aligned. When next_lli_addr is 0, the linked list ends.
The structure of the SDMA linked list is as follows:

Table 2-5-2-1 sdma Linked List

| Bits | Description | Remarks |
| :--- | -------- | ---- |
|28 |SDMA mode  |0: line mode  1: 2D mode |
|29 |pause_enable  |1: dma enters the pause state after the current node is completed |
|30 |Interrupt_enable |1: generate the node interrupt after the current node is completed |
|63:32 |src_addr  |source address |
|95:64 |line_size  |data length of a row |
|111:96 |line_num  |number of lines (required for 2D mode) |
|127:112|line_space  |space between two lines(required for 2D mode)，Line_space=Stride-line_size |
|159:128|dst_addr  |destination address |
|191:160|next_lli_addr  |0: means the last node|

1) line mode:
In line mode, the total length of the current data is line_size, line_space and line_num do not need to be configured.
2) 2D mode:
2D mode can move 2D format data(such as image)to the target memory for continuous storage.

The source data is stored as follows:
<center>![](./pictures/sdma/sdma_line.png)</center>
<center>Figure 2.5.2.2 sdma line structure</center>

The destination data is stored continuously, there is no gap between lines so line_space will not be used.
3) Fixed value filling mode:
When the register chx_dat_mode is set to 1, enters the fixed value filling mode, and the value of the register chx_usr_dat is the content sent to the destination address

**Pause and stop**
&#8195; &#8195;When the pause function is set in the linked list, dma enters the pause state after the current dma transfer is completed, and a pause interrupt will be issued. When the register chx_resume is enabled, obtain the next linked list and continue the dma transmission. When the stop function is enabled during dma transmission, the current transmission is canceled, but the ongoing bus transaction will be completed. After the stop function is enabled, the software needs to wait at least 1ms before starting a new transmission.

#### 2.5.2.5 Working Mode

**linked-list work mode**
    1. Read the register DMA_CH_EN to find and enable an available idle channel.
    2. Configure the register DMA_INT_STAT to clear the interrupt status of the selected channel.
    3. Configure the linked list and write it into memory. Configure the physical address of the first linked list to register CHx_LLT_SADDR;
    4. Configuration register DMA_WEIGHT, configure channel arbitration weight, make sure that DMA_CKG.bit0=1 when configuring this register.
    5. Configuration register CHx_CFG0, configure the transmission mode, etc.
    6. Configure the register CHx_CTL to start the current DMA channel;
    7. Wait for the interrupt, according to the configuration, wait for the pull-up of the linked list node interrupt or DMA completion interrupt;
    8. After receiving the DMA interrupt, the DMA transfer ends.
    9. Clear the interrupt status and start the next transfer.
    10. After all transfers are completed, configure the register DMA_CH_EN to close the channel.

**Work with gzip**
&#8195; &#8195;When used to GZIP transmission, the ch0 is used as data prefetching channel and needs Handshaking signal dma_write_req， the ch1 is used as data write back channel and needs Handshaking signal dma_read_req
The process is as follows:

1. Configure channel 0

    - The first linked list node:
  Configure the source address as the memory address, the destination address as 0xa0000 of SRAM, and the data length as 128KB.
    - The second linked list node:
  Configure the source address as the memory address, the destination address as 0xc0000 of SRAM, and the data length as 128KB.
    - The third linked list node:
  Configure the source address as the memory address, the destination address as 0xa0000 of SRAM, and the data length as 128KB.
    - The fourth linked list node:
  Configure the source address as the memory address, the destination address as 0xc0000 of SRAM, and the data length as 128KB.
  The entire pre-compression data is configured.

2. Configure channel 1

    - The first linked list node:
  Configure the destination address as the memory address, the source address as 0x00000 of SRAM, and the data length as 128KB.
    - The second linked list node:
  Configure the destination address as the memory address, the source address as 0x20000 of SRAM, and the data length as 128KB.
    - The third linked list node:
  Configure the destination address as the memory address, the source address as 0x40000 of SRAM, and the data length as 128KB.
    - The fourth linked list node:
  Configure the destination address as the memory address, the source address as 0x60000 of SRAM, and the data length as 128KB.
    - The fifth linked list node:
  Configure the destination address as the memory address, the source address as 0x00000 of SRAM, and the data length as 128KB.
    - The sixth linked list node:
  Configure the destination address as the memory address, the source address as 0x20000 of SRAM, and the data length as 128KB.

  <center>. . . . .</center>
3. Configure the source length and destination length of the decompression module
4. Start the SDMA controller and start the decompression module.
5. SDMA detects that the decomp_ctrl_en signal is pulled high.
6. The decompression module initiates the hardware request signal dma_write_req, and SDMA channel 0 starts to transmit the first node data. When the transfer is completed, the signal dma_write_ack is pulled high.The decompression module starts to decompress after detecting that the dma_write_ack signal is high. Decompress the first 128KB data block first, and immediately start requesting the transfer of the second 128KB data block.
The decompressed data is sent to the SRAM block with address 0x0~0x7FFFF, and SDMA channel 1 is requested every time a 128KB data block is transferred, polled in this way until the decompression is completed.

#### 2.5.2.6 Register Summary

&#8195; &#8195;The base address of the SDMA Register reference chapter 1.

Table 2-5-2-2 SDMA registers

|Offset   |Register                   |Description              |
| ------- | ------------------------------------------------------- | ----------------------------------------------------- |
|0x0      |[DMA_CH_EN](#click_me_jump_SDMA_CH_EN)                   |dma enable register      |
|0xc      |[DMA_CFG](#click_me_jump_SDMA_CFG)                       |dma configure register                                 |
|0x4      |[DMA_INT_MASK](#click_me_jump_SDMA_INT_MASK)             |dma interrupt mask register                            |
|0x8      |[DMA_INT_STAT](#click_me_jump_SDMA_INT_STAT)             |dma interrupt status register                          |
|0x48     |[DMA_WEIGHT](#click_me_jump_SDMA_WEIGHT)                 |dma arbitration weight register                        |
|0x50     |[CH0_CTL](#click_me_jump_SCH0_CTL)                       |sdma channel0 control register                         |
|0x54     |[CH0_STATUS](#click_me_jump_SCH0_STATUS)                 |sdma channel0 status register                          |
|0x58     |[CH0_CFG](#click_me_jump_SCH0_CFG)                       |sdma channel0 configure register                       |
|0x5c     |[CH0_USR_DATA](#click_me_jump_SCH0_USR_DATA)             |sdma channel0 user specified data register             |
|0x60     |[CH0_LLT_SADDR](#click_me_jump_SCH0_LLT_SADDR)           |sdma channel0 linked list base address register        |
|0x64     |[CH0_CURRENT_LLT](#click_me_jump_SCH0_CURRENT_LLT)       |sdma channel0 current linked list address register     |
|0x80     |[CH1_CTL](#click_me_jump_SCH1_CTL)                       |sdma channel1 control register                         |
|0x84     |[CH1_STATUS](#click_me_jump_SCH1_STATUS)                 |sdma channel1 status register                          |
|0x88     |[CH1_CFG](#click_me_jump_SCH1_CFG)                       |sdma channel1 configure register                       |
|0x8c     |[CH1_USR_DATA](#click_me_jump_SCH1_USR_DATA)             |sdma channel1 user specified data register             |
|0x90     |[CH1_LLT_SADDR](#click_me_jump_SCH1_LLT_SADDR)           |sdma channel1 linked list base address register        |
|0x94     |[CH1_CURRENT_LLT](#click_me_jump_SCH1_CURRENT_LLT)       |sdma channel1 current linked list address register     |
|0xb0     |[CH2_CTL](#click_me_jump_SCH2_CTL)                       |sdma channel2 control register                         |
|0xb4     |[CH2_STATUS](#click_me_jump_SCH2_STATUS)                 |sdma channel2 status register                          |
|0xb8     |[CH2_CFG](#click_me_jump_SCH2_CFG)                       |sdma channel2 configure register                       |
|0xbc     |[CH2_USR_DATA](#click_me_jump_SCH2_USR_DATA)             |sdma channel2 user specified data register             |
|0xc0     |[CH2_LLT_SADDR](#click_me_jump_SCH2_LLT_SADDR)           |sdma channel2 linked list base address register        |
|0xc4     |[CH2_CURRENT_LLT](#click_me_jump_SCH2_CURRENT_LLT)       |sdma channel2 current linked list address register     |
|0xe0     |[CH3_CTL](#click_me_jump_SCH3_CTL)                       |sdma channel3 control register                         |
|0xe4     |[CH3_STATUS](#click_me_jump_SCH3_STATUS)                 |sdma channel3 status register                          |
|0xe8     |[CH3_CFG](#click_me_jump_SCH3_CFG)                       |sdma channel3 configure register                       |
|0xec     |[CH3_USR_DATA](#click_me_jump_SCH3_USR_DATA)             |sdma channel3 user specified data register             |
|0xf0     |[CH3_LLT_SADDR](#click_me_jump_SCH3_LLT_SADDR)           |sdma channel3 linked list base address register        |
|0xf4     |[CH3_CURRENT_LLT](#click_me_jump_SCH3_CURRENT_LLT)       |sdma channel3 current linked list address register     |

#### 2.5.2.7 Register Description

 **DMA_CH_EN**
<a id="click_me_jump_SDMA_CH_EN"></a>
 DMA_CH_EN       is a dma enable register
 Offset Address:0x0 ,     Total Reset Value:0x0000_0000

| Bits | Access   | Name | Description | Reset |
| ---- | -------- | ---- | ----------- | ----- |
|4 |RW     |gdma_enable               |gdma channel enable<br>0x1: enable channel<br>0x0: close the channel    |0x0            |
|3:0 |RW     |chx_channel_enable        |sdma channel enable<br>bit0: channel 0<br>bit1: channel 1<br>bit2: channel 2<br>bit3: channel 3<br>0x1: enable channel<br>0x0: close the channel    |0x0            |

 **DMA_CFG**
<a id="click_me_jump_SDMA_CFG"></a>
DMA_CFG is a dma configure register
Offset Address:0xc,Total Reset Value:0x0000_07ff

| Bits | Access   | Name | Description | Reset |
| ---- | -------- | ---- | ----------- | ----- |
|12 |RW     |gdma_burst_len4_en        |0b1: gdma burst length is 4<br>0b0: gdma burst length is 8    |0x0            |
|10:8 |RW     |gdma_max_outstanding      |Maximum outstanding transactions<br>0x0: maximum is 1<br>0x1: maximum is 2<br>0x2: maximum is 3<br>...<br>0x7: maximum is 8    |0x7            |
|7:0 |RW     |ckg_bypass                |bit0: 1 indicates gsdma read/write arbitration clock automatic gate bypass<br>bit1: 1 indicates gdma control module clock automatic gate bypass<br>bit2: 1 indicates sdma channel 0 automatic gate bypass<br>bit3: 1 indicates sdma channel 1 automatic gate bypass<br>bit4: 1 indicates sdma channel 2 automatic gate bypass<br>bit5: 1 indicates sdma channel 3 automatic gate bypass<br>bit6: 1 indicates gdma read channel automatic gate bypass<br>bit7: 1 indicates gdma write channel automatic gate bypass    |       0xff    |

 **DMA_INT_MASK**
<a id="click_me_jump_SDMA_INT_MASK"></a>
 DMA_INT_MASK is a dma interrupt mask register
Offset Address:0x4.Total Reset Value:0x0000_0000

| Bits | Access   | Name | Description | Reset |
| ---- | -------- | ---- | ----------- | ----- |
|18 |RW     |gdma_tr_done_mask         |1: Mask the gdma transmission complete interrupt    |0x0            |
|17 |RW     |gdma_lli_item_int_mask    |1: Mask the gdma linked list node interrupt    |0x0            |
|16 |RW     |gdma_lli_pause_mask       |1: Mask the gdma pause interrupt    |0x0            |
|11:8 |RW     |chx_llt_pause_mask        |Mask the sdma pause interrupt<br>bit8: channel 0<br>bit9: channel 1<br>bit10: channel 2<br>bit11: channel 3    |0x0            |
|7:4 |RW     |chx_llt_item_int_mask     |Mask the sdma linked list node interrupt<br>bit4: channel 0<br>bit5: channel 1<br>bit6: channel 2<br>bit7: channel 3    |0x0            |
|3:0 |RW     |chx_tr_done_mask          |Mask the sdma transmission complete interrupt<br>bit0: channel 0<br>bit1: channel 1<br>bit2: channel 2<br>bit3: channel 3    |0x0            |

 **DMA_INT_STAT**
<a id="click_me_jump_SDMA_INT_STAT"></a>
DMA_INT_STAT is a dma interrupt status register
Offset Address:0x8,Total Reset Value:0x0000_0000

| Bits | Access   | Name | Description | Reset |
| ---- | -------- | ---- | ----------- | ----- |
|18 |W1C     |gdma_tr_done_int          |gdma transmission completed interrupt flag, write 1 to clear    |0x0            |
|17 |W1C     |gdma_lli_item_int         |gdma linked list node interrupt flag, write 1 to clear    |0x0            |
|16 |W1C     |gdma_lli_pause_int        |gdma pause interrupt flag, write 1 to clear    |0x0            |
|11:8 |W1C     |chx_llt_pause_int         |sdma pause interrupt flag, write 1 to clear<br>bit8: channel 0<br>bit9: channel 1<br>bit10: channel 2<br>bit11: channel 3    |0x0            |
|7:4 |W1C     |chx_llt_item_int          |sdma linked list node interrupt flag, write 1 to clear<br>bit4: channel 0<br>bit5: channel 1<br>bit6: channel 2<br>bit7: channel 3    |0x0            |
|3:0 |W1C     |chx_tr_done_int           |sdma transmission completed interrupt flag, write 1 to clear<br>bit0: channel 0<br>bit1: channel 1<br>bit2: channel 2<br>bit3: channel 3    |0x0            |

 **DMA_WEIGHT**
<a id="click_me_jump_SDMA_WEIGHT"></a>
DMA_WEIGHT is a dma arbitration weight register
Offset Address:0x48,Total Reset Value:0x0000_0000

| Bits | Access   | Name | Description | Reset |
| ---- | -------- | ---- | ----------- | ----- |
|23:0 |RW     |gsdma_weight              |Used to control the access priority weight of the DMA channels.<br>This register is divided into 8 fields, each field is 3-bit, and each 3-bit field can be used to set an arbitration code. This arbitration code is used to determine the priority of the DMA channel when requesting to use the master AXI port.<br>The arbitration code has 5 valid values: 0, 1, 2, 3, 4<br>0: ch0 > ch1 > ch2 > ch3   > gdma ;<br>1: ch1 > ch2 > ch3 > gdma  > ch0;<br>2: ch2 > ch3 > gdma  > ch0 > ch1;<br>3: ch3 > gdma > ch0 > ch1 > ch2;<br>4: gdma > ch0 > ch1 > ch2 > ch3  ;    |0x0            |

 **CH0_CTL**
<a id="click_me_jump_SCH0_CTL"></a>
CH0_CTL is a sdma channel0 control register
Offset Address:0x50,Total Reset Value:0x0000_0000

| Bits | Access   | Name | Description | Reset |
| ---- | -------- | ---- | ----------- | ----- |
|2 |WO1     |ch0_resume                |sdma channel0 resume after pause    |0x0            |
|1 |WO1     |ch0_stop                  |sdma channel0 stop working    |0x0            |
|0 |WO1     |ch0_start                 |sdma channel0 start    |0x0            |

 **CH0_STATUS**
<a id="click_me_jump_SCH0_STATUS"></a>
CH0_STATUS is a sdma channel0 status register
Offset Address:0x54，Total Reset Value:0x0000_0000

| Bits | Access   | Name | Description | Reset |
| ---- | -------- | ---- | ----------- | ----- |
|1 |RO     |ch0_pause                 |sdma channel0 pause flag    |0x0            |
|0 |RO     |ch0_busy                  |sdma channel0 working  flag    |0x0            |

 **CH0_CFG**
<a id="click_me_jump_SCH0_CFG"></a>
CH0_CFG is a sdma channel0 configure register
Offset Address:0x58，Total Reset Value:0x0000_0000

| Bits | Access   | Name | Description | Reset |
| ---- | -------- | ---- | ----------- | ----- |
|23:20 |RW     |ch0_max_rd_outstanding    |the max axi read transaction outstanding numbers<br>0: max outstanding 1<br>1: max outstanding 2    |0x0            |
|19:16 |RW     |ch0_max_wr_outstanding    |the max axi write transaction outstanding numbers<br>0: max outstanding 1<br>1: max outstanding 2    |0x0            |
|10 |RW     |decomp_ctrl_en            |decompression enable flag    |0x0            |
|9 |RW     |ch0_dst_fixed             |Destination address fixed flag<br>0: Destination address increments continuously<br>1: The destination address is fixed    |0x0            |
|8 |RW     |ch0_src_fixed             |Source address fixed flag<br>0: Source address increments continuously<br>1: The source address is fixed    |0x0            |
|5:4 |RW     |ch0_dat_endian            |This field is used to specify the byte order of the transmitted data<br>0: default configuration, do nothing<br>1: 2-byte, the transmission length is 2byte, and the endian conversion is performed<br>2: 4-byte, the transmission length is 4byte, and the endian conversion is performed<br>3: 8-byte, the transmission length is 8byte, and the endian conversion is performed    |0x0            |
|2:1 |RW     |ch0_usr_dat_siz           |This field is used to specify the effective byte quantity of the data in the CHx_USR_DATA register.<br>0: 1-byte, the lowest 8-bit is valid;<br>1: 2-byte, the lowest 16-bit is valid;<br>2: 4-byte, the entire CHx_USR_DATA is valid    |0x0            |
|0 |RW     |ch0_dat_mode              |This field is used to specify the data mode during DMA transfer.<br>0: normal mode, read data from the source and transfer to the destination;<br>1: Fixed value mode, transfer the data in the register CHx_USR_DATA to the destination.    |0x0            |

 **CH0_USR_DATA**
<a id="click_me_jump_SCH0_USR_DATA"></a>
CH0_USR_DATA is a sdma channel0 user specified data register
Offset Address:0x5c,Total Reset Value:0x0000_0000

| Bits | Access   | Name | Description | Reset |
| ---- | -------- | ---- | ----------- | ----- |
|31:0 |RW     |ch0_usr_data              |When the chx_dat_mode field in the CHx_CFG register is set to '1',<br>The data in this register will be repeatedly transferred to the destination    |0x0            |

 **CH0_LLT_SADDR**
<a id="click_me_jump_SCH0_LLT_SADDR"></a>
CH0_LLT_SADDR is a sdma channel0 linked list base address register
Offset Address:0x60,Total Reset Value:0x0000_0000

| Bits | Access   | Name | Description | Reset |
| ---- | -------- | ---- | ----------- | ----- |
|31:0 |RW     |ch0_llt_saddr             |This register is used to specify the entry address of the DMA linked list block    |0x0            |

 **CH0_CURRENT_LLT**
<a id="click_me_jump_SCH0_CURRENT_LLT"></a>
CH0_CURRENT_LLT is a sdma channel0 current linked list address register
Offset Address:0x64,Total Reset Value:0x0000_0000

| Bits | Access   | Name | Description | Reset |
| ---- | -------- | ---- | ----------- | ----- |
|31:0 |RO     |ch0_current_linklist      |Linked list address of current transaction    |0x0            |

 **CH1_CTL**
<a id="click_me_jump_SCH1_CTL"></a>
CH1_CTL is a sdma channel1 control register
Offset Address:0x80,Total Reset Value:0x0000_0000

| Bits | Access   | Name | Description | Reset |
| ---- | -------- | ---- | ----------- | ----- |
|2 |WO1     |ch1_resume                |sdma channel1 resume after pause    |0x0            |
|1 |WO1     |ch1_stop                  |sdma channel1 stop working    |0x0            |
|0 |WO1     |ch1_start                 |sdma channel1 start    |0x0            |

 **CH1_STATUS**
<a id="click_me_jump_SCH1_STATUS"></a>
CH1_STATUS is a sdma channel1 status register
Offset Address:0x84,Total Reset Value:0x0000_0000

| Bits | Access   | Name | Description | Reset |
| ---- | -------- | ---- | ----------- | ----- |
|1 |RO     |ch1_pause                 |sdma channel1 pause flag    |0x0            |
|0 |RO     |ch1_busy                  |sdma channel1 working flag    |0x0            |

 **CH1_CFG**
<a id="click_me_jump_SCH1_CFG"></a>
CH1_CFG is a sdma channel1 configure register
Offset Address:0x88,Total Reset Value:0x0000_0000

| Bits | Access   | Name | Description | Reset |
| ---- | -------- | ---- | ----------- | ----- |
|23:20 |RW     |ch1_max_rd_outstanding    |the max axi read transaction outstanding numbers<br>0: max outstanding 1<br>1: max outstanding 2<br>2: max outstanding 3<br>...<br>15: max outstanding 16    |0x0            |
|19:16 |RW     |ch1_max_wr_outstanding    |the max axi write transaction outstanding numbers<br>0: max outstanding 1<br>1: max outstanding 2<br>2: max outstanding 3<br>...<br>15: max outstanding 16    |0x0            |
|9 |RW     |ch1_dst_fixed             |Destination address fixed flag<br>0: Destination address increments continuously<br>1: The destination address is fixed    |0x0            |
|8 |RW     |ch1_src_fixed             |Source address fixed flag<br>0: Source address increments continuously<br>1: The source address is fixed    |0x0            |
|5:4 |RW     |ch1_dat_endian            |This field is used to specify the byte order of the transmitted data<br>0: default configuration, do nothing<br>1: 2-byte, the transmission length is 2byte, and the endian conversion is performed<br>2: 4-byte, the transmission length is 4byte, and the endian conversion is performed<br>3: 8-byte, the transmission length is 8byte, and the endian conversion is performed    |0x0            |
|2:1 |RW     |ch1_usr_dat_siz           |This field is used to specify the effective byte quantity of the data in the CHx_USR_DATA register.<br>0: 1-byte, the lowest 8-bit is valid;<br>1: 2-byte, the lowest 16-bit is valid;<br>2: 4-byte, the entire CHx_USR_DATA is valid    |0x0            |
|0 |RW     |ch1_dat_mode              |This field is used to specify the data mode during DMA transfer.<br>0: normal mode, read data from the source and transfer to the destination;<br>1: Fixed value mode, transfer the data in the register CHx_USR_DATA to the destination.    |0x0            |

 **CH1_USR_DATA**
<a id="click_me_jump_SCH1_USR_DATA"></a>
CH1_USR_DATA is a sdma channel1 user specified data register
Offset Address:0x8c,Total Reset Value:0x0000_0000

| Bits | Access   | Name | Description | Reset |
| ---- | -------- | ---- | ----------- | ----- |
|31:0 |RW     |ch1_usr_data              |When the chx_dat_mode field in the CHx_CFG register is set to '1',<br>The data in this register will be repeatedly transferred to the destination    |0x0            |

 **CH1_LLT_SADDR**
<a id="click_me_jump_SCH1_LLT_SADDR"></a>
CH1_LLT_SADDR is a sdma channel1 linked list base address register
Offset Address:0x90,Total Reset Value:0x0000_0000

| Bits | Access   | Name | Description | Reset |
| ---- | -------- | ---- | ----------- | ----- |
|31:0 |RW     |ch1_llt_saddr             |This register is used to specify the entry address of the DMA linked list block    |0x0            |

 **CH1_CURRENT_LLT**
<a id="click_me_jump_SCH1_CURRENT_LLT"></a>
CH1_CURRENT_LLT is a sdma channel1 current linked list address register
Offset Address:0x94,Total Reset Value:0x0000_0000

| Bits | Access   | Name | Description | Reset |
| ---- | -------- | ---- | ----------- | ----- |
|31:0 |RO     |ch1_current_linklist      |Linked list address of current transaction    |0x0            |

 **CH2_CTL**
<a id="click_me_jump_SCH2_CTL"></a>
CH2_CTL is a sdma channel2 control register
Offset Address:0xb0,Total Reset Value:0x0000_0000

| Bits | Access   | Name | Description | Reset |
| ---- | -------- | ---- | ----------- | ----- |
|2 |WO1     |ch2_resume                |sdma channel2 resume after pause    |0x0            |
|1 |WO1     |ch2_stop                  |sdma channel2 stop working    |0x0            |
|0 |WO1     |ch2_start                 |sdma channel2 start    |0x0            |

 **CH2_STATUS**
<a id="click_me_jump_SCH2_STATUS"></a>
CH2_STATUS is a sdma channel2 status register
Offset Address:0xb4,Total Reset Value:0x0000_0000

| Bits | Access   | Name | Description | Reset |
| ---- | -------- | ---- | ----------- | ----- |
|1 |RO     |ch2_pause                 |sdma channel2 pause flag    |0x0            |
|0 |RO     |ch2_busy                  |sdma channel2 working flag    |0x0            |

 **CH2_CFG**
<a id="click_me_jump_SCH2_CFG"></a>
CH2_CFG is a sdma channel2 configure register
Offset Address:0xb8,Total Reset Value:0x0000_0000

| Bits | Access   | Name | Description | Reset |
| ---- | -------- | ---- | ----------- | ----- |
|23:20 |RW     |ch2_max_rd_outstanding    |the max axi read transaction outstanding numbers<br>0: max outstanding 1<br>1: max outstanding 2    |0x0            |
|19:16 |RW     |ch2_max_wr_outstanding    |the max axi write transaction outstanding numbers<br>0: max outstanding 1<br>1: max outstanding 2    |0x0            |
|9 |RW     |ch2_dst_fixed             |Destination address fixed flag<br>0: Destination address increments continuously<br>1: The destination address is fixed    |0x0            |
|8 |RW     |ch2_src_fixed             |Source address fixed flag<br>0: Source address increments continuously<br>1: The source address is fixed    |0x0            |
|5:4 |RW     |ch2_dat_endian            |This field is used to specify the byte order of the transmitted data<br>0: default configuration, do nothing<br>1: 2-byte, the transmission length is 2byte, and the endian conversion is performed<br>2: 4-byte, the transmission length is 4byte, and the endian conversion is performed<br>3: 8-byte, the transmission length is 8byte, and the endian conversion is performed    |0x0            |
|2:1 |RW     |ch2_usr_dat_siz           |This field is used to specify the effective byte quantity of the data in the CHx_USR_DATA register.<br>0: 1-byte, the lowest 8-bit is valid;<br>1: 2-byte, the lowest 16-bit is valid;<br>2: 4-byte, the entire CHx_USR_DATA is valid    |0x0            |
|0 |RW     |ch2_dat_mode              |This field is used to specify the data mode during DMA transfer.<br>0: normal mode, read data from the source and transfer to the destination;<br>1: Fixed value mode, transfer the data in the register CHx_USR_DATA to the destination.    |0x0            |

 **CH2_USR_DATA**
<a id="click_me_jump_SCH2_USR_DATA"></a>
CH2_USR_DATA is a sdma channel2 user specified data register
Offset Address:0xbc,Total Reset Value:0x0000_0000

| Bits | Access   | Name | Description | Reset |
| ---- | -------- | ---- | ----------- | ----- |
|31:0 |RW     |ch2_usr_data              |When the chx_dat_mode field in the CHx_CFG register is set to '1',<br>The data in this register will be repeatedly transferred to the destination    |0x0            |

 **CH2_LLT_SADDR**
<a id="click_me_jump_SCH2_LLT_SADDR"></a>
CH2_LLT_SADDR is a sdma channel2 linked list base address register
Offset Address:0xc0,Total Reset Value:0x0000_0000

| Bits | Access   | Name | Description | Reset |
| ---- | -------- | ---- | ----------- | ----- |
|31:0 |RW     |ch2_llt_saddr             |This register is used to specify the entry address of the DMA linked list block    |0x0            |

 **CH2_CURRENT_LLT**
<a id="click_me_jump_SCH2_CURRENT_LLT"></a>
CH2_CURRENT_LLT is a sdma channel2 current linked list address register
Offset Address:0xc4,Total Reset Value:0x0000_0000

| Bits | Access   | Name | Description | Reset |
| ---- | -------- | ---- | ----------- | ----- |
|31:0 |RO     |ch2_current_linklist      |Linked list address of current transaction    |0x0            |

 **CH3_CTL**
<a id="click_me_jump_SCH3_CTL"></a>
CH3_CTL is a sdma channel3 control register
Offset Address:0xe0,Total Reset Value:0x0000_0000

| Bits | Access   | Name | Description | Reset |
| ---- | -------- | ---- | ----------- | ----- |
|2 |WO1     |ch3_resume                |sdma channel3 resume after pause    |0x0            |
|1 |WO1     |ch3_stop                  |sdma channel3 stop working    |0x0            |
|0 |WO1     |ch3_start                 |sdma channel3 start    |0x0            |

 **CH3_STATUS**
<a id="click_me_jump_SCH3_STATUS"></a>
CH3_STATUS is a sdma channel3 status register
Offset Address:0xe4,Total Reset Value:0x0000_0000

| Bits | Access   | Name | Description | Reset |
| ---- | -------- | ---- | ----------- | ----- |
|1 |RO     |ch3_pause                 |sdma channel3 pause flag    |0x0            |
|0 |RO     |ch3_busy                  |sdma channel3 working flag    |0x0            |

 **CH3_CFG**
<a id="click_me_jump_SCH3_CFG "></a>
CH3_CFG is a sdma channel3 configure register
Offset Address:0xe8,Total Reset Value:0x0000_0000

| Bits | Access   | Name | Description | Reset |
| ---- | -------- | ---- | ----------- | ----- |
|23:20 |RW     |ch3_max_rd_outstanding    |the max axi read transaction outstanding numbers<br>0: max outstanding 1<br>1: max outstanding 2    |0x0            |
|19:16 |RW     |ch3_max_wr_outstanding    |the max axi write transaction outstanding numbers<br>0: max outstanding 1<br>1: max outstanding 2    |0x0            |
|9 |RW     |ch3_dst_fixed             |Destination address fixed flag<br>0: Destination address increments continuously<br>1: The destination address is fixed    |0x0            |
|8 |RW     |ch3_src_fixed             |Source address fixed flag<br>0: Source address increments continuously<br>1: The source address is fixed    |0x0            |
|5:4 |RW     |ch3_dat_endian            |This field is used to specify the byte order of the transmitted data<br>0: default configuration, do nothing<br>1: 2-byte, the transmission length is 2byte, and the endian conversion is performed<br>2: 4-byte, the transmission length is 4byte, and the endian conversion is performed<br>3: 8-byte, the transmission length is 8byte, and the endian conversion is performed    |0x0            |
|2:1 |RW     |ch3_usr_dat_siz           |This field is used to specify the effective byte quantity of the data in the CHx_USR_DATA register.<br>0: 1-byte, the lowest 8-bit is valid;<br>1: 2-byte, the lowest 16-bit is valid;<br>2: 4-byte, the entire CHx_USR_DATA is valid    |0x0            |
|0 |RW     |ch3_dat_mode              |This field is used to specify the data mode during DMA transfer.<br>0: normal mode, read data from the source and transfer to the destination;<br>1: Fixed value mode, transfer the data in the register CHx_USR_DATA to the destination.    |0x0            |

 **CH3_USR_DATA**
<a id="click_me_jump_SCH3_USR_DATA"></a>
CH3_USR_DATA is a sdma channel3 user specified data register
Offset Address:0xec,Total Reset Value:0x0000_0000

| Bits | Access   | Name | Description | Reset |
| ---- | -------- | ---- | ----------- | ----- |
|31:0 |RW     |ch3_usr_data              |When the chx_dat_mode field in the CHx_CFG register is set to '1',<br>The data in this register will be repeatedly transferred to the destination    |0x0            |

 **CH3_LLT_SADDR**
<a id="click_me_jump_SCH3_LLT_SADDR"></a>
CH3_LLT_SADDR is a sdma channel3 linked list base address register
Offset Address:0xf0,Total Reset Value:0x0000_0000

| Bits | Access   | Name | Description | Reset |
| ---- | -------- | ---- | ----------- | ----- |
|31:0 |RW     |ch3_llt_saddr             |This register is used to specify the entry address of the DMA linked list block    |0x0            |

 **CH3_CURRENT_LLT**
<a id="click_me_jump_SCH3_CURRENT_LLT"></a>
CH3_CURRENT_LLT is a sdma channel3 current linked list address register
Offset Address:0xf4,Total Reset Value:0x0000_0000

| Bits | Access   | Name | Description | Reset |
| ---- | -------- | ---- | ----------- | ----- |
|31:0 |RO     |ch3_current_linklist      |Linked list address of current transaction    |0x0            |

## 2.6 Timer

### 2.6.1 overview

&#8195; &#8195; K230 provides 9 timers (six general timer and three stc timer). Six general-purpose timers can be used as system clock of  operating system and used to count external sinal input. Stc0 timer can be used for video-input/video-output and audio synchronization. STC2 timer is used for cpu0 and STC3 timer is used for cpu1.

### 2.6.2 features

&#8195; &#8195; **general-puspose timers featue list:**

- APB interface supports APB3
- Up to six programmable timers
- Configurable timer width: 8 to 32 bits
- Support for two operation modes: free-running and user-defined count
- Support for independent clocking of timers
- Configurable polarity for each individual interrupt
- Configurable option for a single or combined interrupt output flag
- Configurable option to have read/write coherency registers for each timer
- connfigurable option to include timer toggle output, which toggles whenever timer counter reloads
- Configurable option to enable programmable pulse-width modulation of timer toggle outputs
- Configurable option to include pulse width modulation of timer toggle output with 0% and 100% duty cycle.
- can be used to count external input signal with frequency less than 1MHz and ducy cycle from 0~100%

&#8195; &#8195; **stc timer feature list:**

- 64 bit timer width
- 3 configurable timescale : 27MHz, 1MHz, 90KHz
- configurable enable、load、clear control register
- apb 3.0 interface
- One timer can be used for video-input/video-output and audio synchronization.
- One timer is used for cpu0 and one timer is used for cpu1.
- timer used for video/audio synchronization provides two sets of timer value, one is old value and the other is latest value.

### 2.6.3 function description

&#8195; &#8195; General Timers count down from a programmed value and generate an interrupt when the count reaches zero.

&#8195; &#8195; Each general timer has an independent clock input, timer_N_clk (where N is in the range 1 to 6). You can configure the width of a timer from 8 to 32 bits using the TIMER_WIDTH_N parameter (Width of Timer N), where N is in the range 1 to 6, the number of instantiated timers.

&#8195; &#8195; The initial value for each timer – that is, the value from which it counts down is loaded into the timer using the appropriate load count register (TimerNLoadCount). Two events can cause a timer to load the initial count from its TimerNLoadCount register :

- Timer is enabled after being reset or disabled
- Timer counts down to 0
All interrupt status registers and end-of-interrupt registers can be accessed at any time.

#### 2.6.3.1 general timer usage flow

1. Initialize the timer through the TimerNControlReg register (where N is in the range 1 to 8):

    a. Disable the timer by writing a “0” to the timer enable bit (bit 0); accordingly, the timer_en output signal is de-asserted.

    b. Program the timer mode—user-defined or free-running—by writing a “0” or “1,” respectively, to the timer mode bit (bit 1).

    c. Set the interrupt mask as either masked or not masked by writing a “1” or “0,” respectively, to the timer interrupt mask bit (bit 2).
2. Load the timer counter value into the TimerNLoadCount register (where N is in the range 1 to 8).

3. Enable the timer by writing a “1” to bit 0 of TimerNControlReg.

#### 2.6.3.2 general timers configuration

**choosing the number of timers**
 &#8195; &#8195; Suppose N represent the Number of Timers (where N is from 1 to 6):

- TimerNLoadCount – TimerN load count register
- TimerNLoadCount2 (optional) – TimerN load count register for programming width of HIGH period
of timer_N_toggle output
- TimerNCurrentValue – TimerN current value register
- TimerNControlReg – TimerN control register
- TimerNEOI – TimerN end-of-interrupt register
- TimerNIntStatus – TimerN interrupt status register

&#8195; &#8195; Thus there are five individual registers for each of the timers in soc design. All other registers control their respective functions for all active timers, rather than for individual timers.

**Enabling and Disabling a Timer**
&#8195; &#8195; You use bit 0 of the TimerNControlReg, where N is in the range 1 to 8, to either enable or disable a timer.

**Enabling a Timer**
&#8195; &#8195; If you want to enable a timer, you write a “1” to bit 0 of its TimerNControlReg register.

**Disabling a Timer**
&#8195; &#8195; To disable a timer, write a “0” to bit 0 of its TimerNControlReg register.

&#8195; &#8195; When a timer is enabled and running, its counter decrements on each rising edge of its clock signal, timer_N_clk. When a timer transitions from disabled to enabled, the current value of its TimerNLoadCount register is loaded into the timer counter on the next rising edge of timer_N_clk.

&#8195; &#8195; When the timer enable bit is de-asserted and the timer stops running, the timer counter and any associated registers in the timer clock domain, such as the toggle register, are asynchronously reset.

&#8195; &#8195; When the timer enable bit is asserted, then a rising edge on the timer_en signal is used to load the initial value into the timer counter. A “0” is always read back when the timer is not enabled; otherwise, the current value of the timer (TimerNCurrentValue register) is read back.

**Configuring the Width of a Timer**
&#8195; &#8195; You configure the width of a timer through the TIMER_WIDTH_N parameter; each timer can be from 8 bits to 32 bits.

**Loading a Timer Countdown Value**
&#8195; &#8195; When a timer counter is enabled after being reset or disabled, the count value is loaded from the TimerNLoadCount register; this occurs in both free-running and user-defined count modes.

&#8195; &#8195; When a timer counts down to 0, it loads one of two values, depending on the timer operating mode:

- User-defined count mode – Timer loads the current value of the TimerNLoadCount register. Use this mode if you want a fixed, timed interrupt. Designate this mode by writing a “1” to bit 1 of
TimerNControlReg.

- Free-running mode – Timer loads the maximum value, which is dependent on the timer width; that
is, the TimerNLoadCount register is comprised of 2TIMER_WIDTH_N – 1 bits, all of which are loaded
with 1s. The timer counter wrapping to its maximum value allows time to reprogram or disable the
timer before another interrupt occurs. Use this mode if you want a single timed interrupt. Designate this mode by writing a “0” to bit 1 of TimerNControlReg.

**Working with Interrupts**
&#8195; &#8195; The TimerNIntStatus and TimerNEOI registers handle interrupts in order to ensure safe operation of the interrupt clearing.

**Clearing Interrupts**
&#8195; &#8195; Provided the timer is enabled, its interrupt remains asserted until it is cleared by reading one of two end-of-interrupt registers (TimerNEOI or TimersEOI, the individual and global end-of-interrupt registers, respectively). When the timer is disabled, the timer interrupt is cleared. You can clear an individual timer interrupt by reading its TimerNEOI register. You can clear all active timer interrupts at once by reading the global TimersEOI register or by disabling the timer.

&#8195; &#8195; If an end-of-interrupt register is read during the time when the internal interrupt signal is high, the timer interrupt is set. This occurs because setting timer interrupts takes precedence over clearing them.

**Checking Interrupt Status**
&#8195; &#8195; You can query the interrupt status of an individual timer without clearing its interrupt by reading the TimerNIntStatus register. You can query the interrupt status of all timers without clearing the interrupts by reading the global TimersIntStatus register.

**Masking Interrupts**
&#8195; &#8195; Each individual timer interrupt can be masked using its TimerNControlReg register. To mask an interrupt, you write a “1” to bit 2 of TimerNControlReg. If all individual timer interrupts are masked, then the combined interrupt is also masked.

**Setting Interrupt Polarity**
&#8195; &#8195; The polarity of the generated timer interrupts can be configured to be either active-high or active-low using the TIM_INTRPT_PLRITY parameter (Interrupt Polarity). In addition to an interrupt output signal for each timer, there is also a single, global interrupt flag, timer_intr_flag, that is asserted if any timer asserts its interrupt. This global interrupt flag shares the same polarity characteristic with the other generated interrupts; thus, multiple interrupt service schemes can be supported.

**Timer Pause Mode**
&#8195; &#8195; The operation of a timer can be paused by asserting the respective timer_N_pause input signal, which is synchronized to the timer_N_clk domain.

#### 2.6.3.3 stc timer usage flow

1. configure STCn_INIT_VALUE, this is the start point of stc timer. If this register is not configured, default value 0 will be used.
2. Configure stc timer timescale. STCn_CFG.stcn_mode is used to configure timescale. 0: 27MHz, 1: 1MHz, 2: 90KHz.
3. Load initial value. Configure STCn_CFG.stcn_load to 1 to load initial value. Otherwise default value 0 will be loaded.
4. For audio module, configure STCn_CFG.aud0_cap_en or aud1_cap_en to 1 to enable audio capture signal.
5. Enable stc timer.  Configure STCn_CFG.stcn_en to 1. Stc timer will run from start point.
6. For video/audio sync timer, wait for hardware capture signal. Stc timer will be sent to cpu0 and cpu1 automatically, dont need hardware capture signal.

#### 2.6.3.4 stc timer confuiguration

**initial value**
STCn_INIT_VALUE_HIGH is the high 32bit of initial value. STCn_INIT_VALUE_LOW is the low 32bit of initial value.

**mode**
Configure STCn_CFG.stcn_mode to correct value according timescale needed.

**load value**
Configure STCn_CFG.stcn_load to 1.

**clear timer**
Configure STCn_CFG.clear to 1 to clear timer to 0.

**enable timer**
Configure STCn_CFG.stcn_en to 1 to start timer working.

**audio capture enable**
configure STCn_CFG.aud0_cap_en or aud1_cap_en to 1 to enable audio capture signal.

**get timer result**
**Timer for video input**
There are 3 group timer for video input : STC_VI_CAP_x_y_Value_z .

x means goup number with range from 0 to 2.

y means latest or old value. 0 represent the latest value. 1 represent the old value.

z means high or low 32 bit. HIGH is the high 32 bit value. LOW is the low 32 bit value.

**timer for video output**
video output timer : STC_VO_CAP_x_Value_z

x means latest or old value. 0 represent the latest value. 1 represent the old value.

z means high or low 32 bit. HIGH is the high 32 bit value. LOW is the low 32 bit value.

**timer for audio**
STC_AUDx_CAP_y_Value_z: stc timer for audio

x means audio channel which can be used for audio in or audio out. 0: audio channel 0,  1: audio channel 1

y means latest or old value. 0 represent the latest value. 1 represent the old value.

z means high or low 32 bit. HIGH is the high 32 bit value. LOW is the low 32 bit value.

### 2.6.4 register summary

&#8195; &#8195; Some registers are common between different general timers and some are different.

General timer register base address : refer to [Timer base address](#timer_base)

**<font>Table2-6-1 general timer register summary</font>**

  | Offset | Register | Description |
  | - | - | - |
  |0x00 +(N-1)*0x14     |[TimerNLoadCount](#TimerNLoadCount)(for N = 1; N <= NUM_TIMERS)       |Value to be loaded into Timer N Reset value: 0x0|
  |0x04 +(N-1)*0x14     |[TimerNCurrentValue](#TimerNCurrentValue)(for N = 1; N <= NUM_TIMERS) |Current value of Timer N Reset value: (TIM_NEWMODE ==1) ? '2 power ((TIMER_WIDTH_1)-1)' : 0|
  |0x08 +(N-1)*0x14     |[TimerNControlReg](#TimerNControlReg)(for N = 1; N <= NUM_TIMERS)     |Control Register for Timer N. This register controls enabling, operating mode (free-running or defined-count),...|
  |0x0C +(N-1)*0x14     |[TimerNEOI](#TimerNEOI)(for N = 1; N <= NUM_TIMERS)                    |Clears the interrupt from Timer N Reset value: 0x0|
  |0x10 +(N-1)*0x14     |[TimerNIntStatus](#TimerNIntStatus)(for N = 1; N <= NUM_TIMERS)       |Contains the interrupt status for Timer N Reset value: 0x0 |
  |0xa0                 |[TimersIntStatus](#TimersIntStatus)     |Contains the interrupt status of all timers in the component.Reset value: 0x0|
  |0xa4                 |[TimersEOI](#TimersEOI)                 |Returns all zeroes (0) and clears all active interrupts. Reset value: 0x0|
  |0xa8                 |[TimersRawIntStatus](#TimersRawIntStatus)                             |Contains the unmasked interrupt status of all timers in the component. Reset value: 0x0|
  |0xac                 |[TIMERS_COMP_VERSION](#TIMERS_COMP_VERSION)                           |Current revision number of the DW_apb_timers component.Reset value: TIM_VERSION_ID|
  |0xb0 +(N-1)*0x04     |[TimerNLoadCount2](#TimerNLoadCount2)(for N = 1; N <= NUM_TIMERS)     |Value to be loaded into Timer N when toggle output changes from 0 to 1 Reset value: 0x0|

STC timer register base address : refer to [STC base address](#stc_base)

**<font>Table 2-6-2 stc timer register summary</font>**

| Offset | Register | Description |
| - | - | - |
| 0X0  |[STC0_CFG](#STC0_CFG     ) |STC0 configuration                             |
| 0X4  |[STC0_INIT_VALUE_HIGH](#STC0_INIT_VALUE_HIGH           ) |STC0 initial value high 32bit                  |
| 0X8  |[STC0_INIT_VALUE_LOW](#STC0_INIT_VALUE_LOW             ) |STC0 initial value low 32bit                   |
| 0X20 |[STC2_CFG](#STC2_CFG     ) |STC2 configuration                             |
| 0X24 |[STC2_INIT_VALUE_HIGH](#STC2_INIT_VALUE_HIGH           ) |STC2 initial value high 32bit                  |
| 0X28 |[STC2_INIT_VALUE_LOW](#STC2_INIT_VALUE_LOW             ) |STC2 initial value low 32bit                   |
| 0X30 |[STC3_CFG](#STC3_CFG     ) |STC3 configuration                             |
| 0X34 |[STC3_INIT_VALUE_HIGH](#STC3_INIT_VALUE_HIGH           ) |STC3 initial value high 32bit                  |
| 0X38 |[STC3_INIT_VALUE_LOW](#STC3_INIT_VALUE_LOW             ) |STC3 initial value low 32bit                   |
| 0X40 |[STC_VI_CAP_0_0_Value_High](#STC_VI_CAP_0_0_Value_High ) |video in0 timer latest value high 32 bit       |
| 0X44 |[STC_VI_CAP_0_0_Value_low](#STC_VI_CAP_0_0_Value_low   ) |video in0 timer latest value low 32 bit        |
| 0X48 |[STC_VI_CAP_0_1_Value_High](#STC_VI_CAP_0_1_Value_High ) |video in0 timer old value high 32 bit          |
| 0X4c |[STC_VI_CAP_0_1_Value_low](#STC_VI_CAP_0_1_Value_low   ) |video in0 timer old value low 32 bit           |
| 0X50 |[STC_VI_CAP_1_0_Value_High](#STC_VI_CAP_1_0_Value_High ) |video in1 timer latest value high 32 bit       |
| 0X54 |[STC_VI_CAP_1_0_Value_low](#STC_VI_CAP_1_0_Value_low   ) |video in1 timer latest value low 32 bit        |
| 0X58 |[STC_VI_CAP_1_1_Value_High](#STC_VI_CAP_1_1_Value_High ) |video in1 timer old value high 32 bit          |
| 0X5c |[STC_VI_CAP_1_1_Value_low](#STC_VI_CAP_1_1_Value_low   ) |video in1 timer old value low 32 bit           |
| 0X60 |[STC_VI_CAP_2_0_Value_High](#STC_VI_CAP_2_0_Value_High ) |video in2 timer latest value high 32 bit       |
| 0X64 |[STC_VI_CAP_2_0_Value_low](#STC_VI_CAP_2_0_Value_low   ) |video in2 timer latest value low 32 bit        |
| 0X68 |[STC_VI_CAP_2_1_Value_High](#STC_VI_CAP_2_1_Value_High ) |video in2 timer old value high 32 bit          |
| 0X6c |[STC_VI_CAP_2_1_Value_low](#STC_VI_CAP_2_1_Value_low   ) |video in2 timer old value low 32 bit           |
| 0X70 |[STC_VO_CAP_0_Value_High](#STC_VO_CAP_0_Value_High     ) |video out timer latest value high 32 bit       |
| 0X74 |[STC_VO_CAP_0_Value_low](#STC_VO_CAP_0_Value_low       ) |video out timer latest value low 32 bit        |
| 0X78 |[STC_VO_CAP_1_Value_High](#STC_VO_CAP_1_Value_High     ) |video out timer old value high 32 bit          |
| 0X7c |[STC_VO_CAP_1_Value_low](#STC_VO_CAP_1_Value_low       ) |video out timer old value low 32 bit           |
| 0X80 |[STC_AUD0_CAP_0_Value_High](#STC_AUD0_CAP_0_Value_High ) |audio channel 0 timer latest value high 32 bit |
| 0X84 |[STC_AUD0_CAP_0_Value_low](#STC_AUD0_CAP_0_Value_low   ) |audio channel 0 timer latest value low 32 bit  |
| 0X88 |[STC_AUD0_CAP_1_Value_High](#STC_AUD0_CAP_1_Value_High ) |audio channel 0 timer old value high 32 bit    |
| 0X8c |[STC_AUD0_CAP_1_Value_low](#STC_AUD0_CAP_1_Value_low   ) |audio channel 0 timer old value low 32 bit     |
| 0X90 |[STC_AUD1_CAP_0_Value_High](#STC_AUD1_CAP_0_Value_High ) |audio channel 1 timer latest value high 32 bit |
| 0X94 |[STC_AUD1_CAP_0_Value_low](#STC_AUD1_CAP_0_Value_low   ) |audio channel 1 timer latest value low 32 bit  |
| 0X98 |[STC_AUD1_CAP_1_Value_High](#STC_AUD1_CAP_1_Value_High ) |audio channel 1 timer old value high 32 bit    |
| 0X9c |[STC_AUD1_CAP_1_Value_low](#STC_AUD1_CAP_1_Value_low   ) |audio channel 1 timer old value low 32 bit     |

### 2.6.5 register description

**TimerNLoadCount** <a id=TimerNLoadCount></a>
TimerNLoadCount is used to set value to be loaded into Timer N.

Offset Address: 0x00 + (N-1)*0x14 Total Reset Value: 0x0000_0000

|Bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|31:y | R   |  RSVD_TimerNLoadCount | TimerNLoadCount 31toTIMER_WIDTH_N Reserved field <br>Exists: Always<br>Range Variable[y]: TIMER_WIDTH_N| 0  |
|x:0  | R/W |   TimerNLoadCount     | Value to be loaded into Timer N. This is the value from which counting commences. Any value written to this register is loaded into the associated timer. <br>Exists: Always<br>Range Variable[x]: TIMER_WIDTH_N - 1 | 0 |

**TimerNCurrentValue** <a id=TimerNCurrentValue></a>
TimerNCurrentValue is the current value of Timer N.

Offset Address: 0x04 + (N-1)*0x14 Total Reset Value: 0xFFFF_FFFF

|Bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|31:y|R|  RSVD_TimerNCurrentValue |   TimerNCurrentValue 31toTIMER_WIDTH_N Reserved field <br>Exists: Always <br>Volatile: true <br>Range Variable[y]: TIMER_WIDTH_N | {31-y+1{1'b1}}} |
|x:0|R|  TimerNCurrentValue      |   Current Value of Timer N. When TIM_NEWMODE=0, This register is supported only when timer_N_clk is synchronous to pclk. Reading this register when using independent clocks results in an undefined value. When TIM_NEWMODE=1, no restrictions apply.<br>Exists: Always <br>Volatile: true <br>Range Variable[x]: TIMER_WIDTH_N - 1 | {x+1{1'b1}} |

**TimerNControlReg**  <a id=TimerNControlReg></a>
Control Register for Timer N. This register controls enabling, operating mode (freerunning or defined-count), and interrupt mask of Timer N. You can program each Timer1ControlReg to enable or disable a specific timer and to control its mode of operation.

Offset Address: 0x08 + (N-1)*0x14 Total Reset Value: 0x0000_0000

|Bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
| 31:4 | R |  RSVD_TimerNControlReg  |  TimerNControlReg 31to5 Reserved field<br>Exists: Always | 0 |
| 3    | RW| TIMER_PWM               |  Pulse Width Modulation of timer_N_toggle output. This field is only present when TIM_NEWMODE is enabled<br>Values:<br> - 0x1 (ENABLED): PWM for timer_N_toggle o/p is enabled<br>- 0x0 (DISABLE): PWM for timer_N_toggle o/p is disabled<br>Exists: TIM_NEWMODE==1 |0 |
| 2    | RW| TIMER_INTERRUPT_MASK    | Timer interrupt mask for Timer N.<br>Values:<br>- 0x1 (MASKED): Timer N interrupt is masked<br> -- 0x0 (UNMASKED): Timer N interrupt is unmasked<br>Exists: Always | 0 |
| 1    | RW| TIMER_MODE              | Timer mode for Timer N. <br>## <a id=>**Note**: You must set the Timer1LoadCount register to all 1s before enabling the timer in free-running mode.<br>Values: <br>- 0x1 (USER_DEFINED): User-Defined mode of operation <br>- 0x0 (FREE_RUNNING): Free Running mode of operation<br> Exists: Always |  0 |
| 0    | RW| TIMER_ENABLE            | Timer enable bit for Timer N.<br>Values:<br>- 0x1 (ENABLED): Timer N is enabled <br>- 0x0 (DISABLE): Timer N is disabled<br>Exists: Always | 0 |

**TimerNEOI** <a id=TimerNEOI></a>Timer N End-of-Interrupt Register.

Offset Address: 0x0C + (N-1)*0x14 Total Reset Value: 0x0000_0000

|Bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
| 31:1 | R |  RSVD_TimerNEOI | TimerNEOI 31to1 Reserved field<br>Exists: Always | 0 |
| 0    | R | TimerNEOI       |  Reading from this register returns all zeroes (0) and clears the interrupt from Timer N.<br>Exists: Always | 0 |

**TimerNIntStatus** <a id=TimerNIntStatus></a>
Timer N Interrupt Status Register which contains the interrupt status for Timer N.

Offset Address: 0x10 + (N-1)*0x14 Total Reset Value: 0x0000_0000

|Bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
| 31:1 | R  |  RSVD_TimerNIntStatus | TimerNIntStatus 31to1 Reserved field<br>Exists: Always<br>Volatile: true | 0 |
|0     | R  |  TimerNIntStatus      | Contains the interrupt status for Timer N.<br>Values:<br>- 0x1 (ACTIVE): Timer N Interrupt is active<br>- 0x0 (INACTIVE): Timer N Interrupt is inactive<br>Exists: Always<br>Volatile: true | 0 |

**TimersIntStatus** <a id=TimersIntStauts></a>
Timers Interrupt Status Register which contains the interrupt status of all timers in the component.

Offset Address: 0xA0 Total Reset Value: 0x0000_0000

|Bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
| 31:1 | R | RSVD_TimerNIntStatus | TimerNIntStatus 31to1 Reserved field<br>Exists: Always<br>Volatile: true | 0 |
| 0    | R | TimerNIntStatus      | Contains the interrupt status for Timer N.<br>Values:<br>- 0x1 (ACTIVE): Timer N Interrupt is active<br>- 0x0 (INACTIVE): Timer N Interrupt is inactive<br>Exists: Always<br>Volatile: true | 0 |

**TimersIntStatus** <a id=TimersIntStatus></a>
Timers Interrupt Status Register which contains the interrupt status of all timers in the component.

Offset Address: 0xA0 Total Reset Value: 0x0000_0000

|Bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
| 31:y | R | RSVD_TimersIntStatus | TimersIntStatus 31toNUM_TIMERS Reserved field<br>Exists: Always<br>Volatile: true<br>Range Variable[y]: NUM_TIMERS | 0 |
| x:0  | R | TimersIntStatus | Contains the interrupt status of all timers in the component. If a bit of this register is 0, then the corresponding timerinterrupt is not active and the corresponding interrupt could be on either the timer_intr bus or the timer_intr_n bus, depending on the interrupt polarity you have chosen. Similarly, if a bit of this register is 1, then the corresponding interrupt bit has been set in the relevant interrupt bus. In both cases, the status reported is the status after the interrupt mask has been applied. Reading from this register does not clear any active interrupts.<br>Values:<br>- 0x1 (ACTIVE): Timer_intr(_n) is active<br>- 0x0 (INACTIVE): Timer_intr(_n) is inactive<bnr>Exists: Always<br>Volatile: true<br>Range Variable[x]: NUM_TIMERS - 1 | 0 |

**TimerEOI** <a id=TimersEOI></a>
Timers End-of-Interrupt Register. Returns all zeroes (0) and clears all active interrupts.

Offset Address: 0xA4 Total Reset Value: 0x0000_0000

|Bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
| 31:y | R | RSVD_TIMERSEOI | TimersEOI 31toNUM_TIMERS Reserved field<br>Exists: Always<br>Range Variable[y]: NUM_TIMERS | 0 |
| x:0  | R | TIMERSEOI | Reading this register returns all zeroes (0) and clears all active interrupts.<br>Exists: Always <br>Range Variable[x]: NUM_TIMERS - 1 | 0 |

**TimersRawIntStatus** <a id=TimersRawIntStatus></a>
Timers Raw Interrupt Status Register. Contains the unmasked interrupt status of all timers in the component.

Offset Address: 0xA8 Total Reset Value: 0x0000_0000

|Bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
| 31:y | R |  RSVD_TIMERSRAWINTSTAT | TimersRawIntStatus 31toNUM_TIMERS Reserved field<br>Exists: Always<br>Volatile: true<br>Range Variable[y]: NUM_TIMERS | 0 |
| x:0  | R |  TIMERSRAWINTSTAT      |  The register contains the unmasked interrupt status of all timers in the component.<br>Values:<br>- 0x1 (ACTIVE): Raw Timer_intr(_n) is active<br>- 0x0 (INACTIVE): Raw Timer_intr(_n) is inactive<br> Exists: Always<br> Volatile: true <br>Range Variable[x]: NUM_TIMERS - 1 | 0 |

**TIMERS_COMP_VERSION** <a id=TIMERS_COMP_VERSION></a>
Timers Component Version. Current revision number of the DW_apb_timers component.

Offset Address: 0xAC Total Reset Value: 0x3231_312A

|Bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
| 31:0 | R |  TIMERSCOMPVERSION | Current revision number of the DW_apb_timers component <br>Exists: Always | 0 |

**TimerNLoadCount2** <a id=TimerNLoadCount2></a>
Timer N Load Count2 Register. Value to be loaded into Timer N when toggle output changes from 0 to 1

Offset Address: 0xB0 + (N-1)*0x04 Total Reset Value: 0x0

|Bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
| 31:y | R | RSVD_TIMERNLOADCOUNT2 | TimerNLoadCount2 31toTIMER_WIDTH_N Reserved field<br>Exists: Always<br>Range Variable[y]: TIMER_WIDTH_1 | 0 |
| x:0  | RW| TIMERNLOADCOUNT2      |  Value to be loaded into Timer N when timer_N_toggle output changes from 0 to 1. This value determines the width of the HIGH period of the timer_N_toggle output. <br>Exists: Always<br>Range Variable[x]: TIMER_WIDTH_1 - 1 | 0 |

**STC0_CFG** <a id=STC0_CFG></a>
 Offset=0x0, Total Reset Value: 0x0000_0000, Write_enable=no

 |Bits |Access   |Name     |Descriptions   |Reset |
 |-----|---------|---------|---------------|------|
|6 |RW |aud1_cap_en |1: enable pdma int for aud1 cap|0x0|
|5 |RW |aud0_cap_en |1: enable pdma int for aud0 cap|0x0|
|4:3 |RW |stc0_mode |0: 27M, 1: 1M, 2: 90K          |0x0|
|2 |W1T |stc0_clear |1: clear counter               |0x0|
|1 |W1T |stc0_load |1: load new value              |0x0|
|0 |RW |stc0_en |1: stc enable                  |0x0|

**STC0_INIT_VALUE_HIGH** <a id=STC0_INIT_VALUE_HIGH></a>
 Offset=0x4,Total Reset Value: 0x0000_0000, Write_enable=no

 |Bits |Access   |Name     |Descriptions   |Reset |
 |-----|---------|---------|---------------|------|
|31:0 |RW |stc0_init_value_high |time stame initial value, when load =1, this value is loaded to time stamp high 32bit|0x0|

 **STC0_INIT_VALUE_LOW** <a id=STC0_INIT_VALUE_LOW></a>
 Offset=0x8,Total Reset Value: 0x0000_0000, Write_enable=no

 |Bits |Access   |Name     |Descriptions   |Reset |
 |-----|---------|---------|---------------|------|
|31:0 |RW |stc0_init_value_low |time stame initial value, when load =1, this value is loaded to time stamp low 32bit|0x0|

 **STC1_CFG** <a id=STC1_CFG></a>
 Offset=0x10, Total Reset Value: 0x0000_0000, Write_enable=no

 |Bits |Access   |Name     |Descriptions   |Reset |
 |-----|---------|---------|---------------|------|
|4:3 |RW |stc1_mode |0: 27M, 1: 1M, 2: 90K|0x0|
|2 |W1T |stc1_clear |1: clear counter     |0x0|
|1 |W1T |stc1_load |1: load new value    |0x0|
|0 |RW |stc1_en  |1: stc enable        |0x0|

**STC1_INIT_VALUE_HIGH** <a id=STC1_INIT_VALUE_HIGH></a>
 Offset=0x14,Total Reset Value: 0x0000_0000, Write_enable=no

 |Bits |Access   |Name     |Descriptions   |Reset |
 |-----|---------|---------|---------------|------|
|31:0 |RW |stc1_init_value_high |time stame initial value, when load =1, this value is loaded to time stamp high 32bit|0x0|

**STC1_INIT_VALUE_LOW** <a id=STC1_INIT_VALUE_LOW></a>
 Offset=0x18,Total Reset Value: 0x0000_0000, Write_enable=no

 |Bits |Access   |Name     |Descriptions   |Reset |
 |-----|---------|---------|---------------|------|
|31:0 |RW |stc1_init_value_low |time stame initial value, when load =1, this value is loaded to time stamp low 32bit|0x0|

**STC2_CFG** <a id=STC2_CFG></a>
 Offset=0x20, Total Reset Value: 0x0000_0000, Write_enable=no

 |Bits |Access   |Name     |Descriptions   |Reset |
 |-----|---------|---------|---------------|------|
|4:3 |RW |stc2_mode |0: 27M, 1: 1M, 2: 90K|0x0|
|2 |W1T |stc2_clear |1: clear counter     |0x0|
|1 |W1T |stc2_load |1: load new value    |0x0|
|0 |RW |stc2_en |1: stc enable        |0x0|

**STC2_INIT_VALUE_HIGH** <a id=STC2_INIT_VALUE_HIGH></a>
 Offset=0x24,Total Reset Value: 0x0000_0000, Write_enable=no

 |Bits |Access   |Name     |Descriptions   |Reset |
 |-----|---------|---------|---------------|------|
|31:0 |RW |stc2_init_value_high |time stame initial value, when load =1, this value is loaded to time stamp high 32bit|0x0|

**STC2_INIT_VALUE_LOW** <a id=STC2_INIT_VALUE_LOW></a>
 Offset=0x28,Total Reset Value: 0x0000_0000, Write_enable=no

 |Bits |Access   |Name     |Descriptions   |Reset |
 |-----|---------|---------|---------------|------|
|31:0 |RW |stc2_init_value_low |time stame initial value, when load =1, this value is loaded to time stamp low 32bit|0x0|

**STC3_CFG** <a id=STC3_CFG></a>
 Offset=0x30, Total Reset Value: 0x0000_0000, Write_enable=no

 |Bits |Access   |Name     |Descriptions   |Reset |
 |-----|---------|---------|---------------|------|
|4:3 |RW |stc3_mode |0: 27M, 1: 1M, 2: 90K|0x0|
|2 |W1T |stc3_clear |1: clear counter     |0x0|
|1 |W1T |stc3_load |1: load new value    |0x0|
|0 |RW |stc3_en |1: stc enable        |0x0|

**STC3_INIT_VALUE_HIGH** <a id=STC3_INIT_VALUE_HIGH></a>
 Offset=0x34,Total Reset Value: 0x0000_0000, Write_enable=no

 |Bits |Access   |Name     |Descriptions   |Reset |
 |-----|---------|---------|---------------|------|
|31:0 |RW |stc3_init_value_high |time stame initial value, when load =1, this value is loaded to time stamp high 32bit|0x0|

**STC3_INIT_VALUE_LOW** <a id=STC3_INIT_VALUE_LOW></a>
 Offset=0x38,Total Reset Value: 0x0000_0000, Write_enable=no

 |Bits |Access   |Name     |Descriptions   |Reset |
 |-----|---------|---------|---------------|------|
|31:0 |RW |stc3_init_value_low |time stame initial value, when load =1, this value is loaded to time stamp low 32bit|0x0|

**STC_VI_CAP_0_0_Value_High** <a id=STC_VI_CAP_0_0_Value_High></a>
 Offset=0x40,Total Reset Value: 0x0000_0000, Write_enable=no

 |Bits |Access   |Name     |Descriptions   |Reset |
 |-----|---------|---------|---------------|------|
|31:0 |RWSC |vi_cap_0_0_value_high |csi0 new time stamp high 32bit|0x0|

**STC_VI_CAP_0_0_Value_low** <a id=STC_VI_CAP_0_0_Value_low></a>
 Offset=0x44,Total Reset Value: 0x0000_0000, Write_enable=no

 |Bits |Access   |Name     |Descriptions   |Reset |
 |-----|---------|---------|---------------|------|
|31:0 |RWSC |vi_cap_0_0_value_low |csi0 new time stamp low 32bit|0x0|

**STC_VI_CAP_0_1_Value_High** <a id=STC_VI_CAP_0_1_Value_High></a>
 Offset=0x48,Total Reset Value: 0x0000_0000, Write_enable=no

 |Bits |Access   |Name     |Descriptions   |Reset |
 |-----|---------|---------|---------------|------|
|31:0 |RWSC |vi_cap_0_1_value_high |csi0 old time stamp high 32bit|0x0|

**STC_VI_CAP_0_1_Value_low** <a id=STC_VI_CAP_0_1_Value_low></a>
 Offset=0x4c,Total Reset Value: 0x0000_0000, Write_enable=no

 |Bits |Access   |Name     |Descriptions   |Reset |
 |-----|---------|---------|---------------|------|
|31:0 |RWSC |vi_cap_0_1_value_low |csi0 old time stamp low 32bit|0x0|

**STC_VI_CAP_1_0_Value_High** <a id=STC_VI_CAP_1_0_Value_High></a>
 Offset=0x50,Total Reset Value: 0x0000_0000, Write_enable=no

 |Bits |Access   |Name     |Descriptions   |Reset |
 |-----|---------|---------|---------------|------|
|31:0 |RWSC |vi_cap_1_0_value_high |csi1 new time stamp high 32bit|0x0|

**STC_VI_CAP_1_0_Value_low** <a id=STC_VI_CAP_1_0_Value_low></a>
 Offset=0x54,Total Reset Value: 0x0000_0000, Write_enable=no

 |Bits |Access   |Name     |Descriptions   |Reset |
 |-----|---------|---------|---------------|------|
|31:0 |RWSC |vi_cap_1_0_value_low |csi1 new time stamp low 32bit|0x0|

 **STC_VI_CAP_1_1_Value_High** <a id=STC_VI_CAP_1_1_Value_High></a>
 Offset=0x58,Total Reset Value: 0x0000_0000, Write_enable=no

 |Bits |Access   |Name     |Descriptions   |Reset |
 |-----|---------|---------|---------------|------|
|31:0 |RWSC |vi_cap_1_1_value_high |csi1 old time stamp high 32bit|0x0|

 **STC_VI_CAP_1_1_Value_low** <a id=STC_VI_CAP_1_1_Value_low></a>
 Offset=0x5c,Total Reset Value: 0x0000_0000, Write_enable=no

 |Bits |Access   |Name     |Descriptions   |Reset |
 |-----|---------|---------|---------------|------|
|31:0 |RWSC |vi_cap_1_1_value_low |csi1 old time stamp low 32bit|0x0|

**STC_VI_CAP_2_0_Value_High** <a id=STC_VI_CAP_2_0_Value_High></a>
 Offset=0x60,Total Reset Value: 0x0000_0000, Write_enable=no

 |Bits |Access   |Name     |Descriptions   |Reset |
 |-----|---------|---------|---------------|------|
|31:0 |RWSC |vi_cap_2_0_value_high |csi2 new time stamp high 32bit|0x0|

**STC_VI_CAP_2_0_Value_low** <a id=STC_VI_CAP_2_0_Value_low></a>
 Offset=0x64,Total Reset Value: 0x0000_0000, Write_enable=no

 |Bits |Access   |Name     |Descriptions   |Reset |
 |-----|---------|---------|---------------|------|
|31:0 |RWSC |vi_cap_2_0_value_low |csi2 new time stamp low 32bit|0x0|

**STC_VI_CAP_2_1_Value_High** <a id=STC_VI_CAP_2_1_Value_High></a>
 Offset=0x68,Total Reset Value: 0x0000_0000, Write_enable=no

 |Bits |Access   |Name     |Descriptions   |Reset |
 |-----|---------|---------|---------------|------|
|31:0 |RWSC |vi_cap_2_1_value_high |csi2 old time stamp high 32bit|0x0|

**STC_VI_CAP_2_1_Value_low** <a id=STC_VI_CAP_2_1_Value_low></a>
 Offset=0x6c,Total Reset Value: 0x0000_0000, Write_enable=no

 |Bits |Access   |Name     |Descriptions   |Reset |
 |-----|---------|---------|---------------|------|
|31:0 |RWSC |vi_cap_2_1_value_low |csi2 old time stamp low 32bit|0x0|

**STC_VO_CAP_0_Value_High** <a id=STC_VO_CAP_0_Value_High></a>
 Offset=0x70,Total Reset Value: 0x0000_0000, Write_enable=no

 |Bits |Access   |Name     |Descriptions   |Reset |
 |-----|---------|---------|---------------|------|
|31:0 |RWSC |vo_cap_0_value_high |csi0 new time stamp high 32bit|0x0|

**STC_VO_CAP_0_Value_low** <a id=STC_VO_CAP_0_Value_low></a>
 Offset=0x74,Total Reset Value: 0x0000_0000, Write_enable=no

 |Bits |Access   |Name     |Descriptions   |Reset |
 |-----|---------|---------|---------------|------|
|31:0 |RWSC |vo_cap_0_value_low |csi0 new time stamp low 32bit|0x0|

**STC_VO_CAP_1_Value_High** <a id=STC_VO_CAP_1_Value_High></a>
 Offset=0x78,Total Reset Value: 0x0000_0000, Write_enable=no

 |Bits |Access   |Name     |Descriptions   |Reset |
 |-----|---------|---------|---------------|------|
|31:0 |RWSC |vo_cap_1_value_high |csi0 old time stamp high 32bit|0x0|

**STC_VO_CAP_1_Value_low** <a id=STC_VO_CAP_1_Value_low></a>
 Offset=0x7c,Total Reset Value: 0x0000_0000, Write_enable=no

 |Bits |Access   |Name     |Descriptions   |Reset |
 |-----|---------|---------|---------------|------|
|31:0 |RWSC |vo_cap_1_value_low |csi0 old time stamp low 32bit|0x0|

**STC_AUD0_CAP_0_Value_High** <a id=STC_AUD0_CAP_0_Value_High></a>
 Offset=0x80,Total Reset Value: 0x0000_0000, Write_enable=no

 |Bits |Access   |Name     |Descriptions   |Reset |
 |-----|---------|---------|---------------|------|
|31:0 |RWSC |aud0_cap_0_value_high |csi0 new time stamp high 32bit|0x0|

**STC_AUD0_CAP_0_Value_low** <a id=STC_AUD0_CAP_0_Value_low></a>
 Offset=0x84,Total Reset Value: 0x0000_0000, Write_enable=no

 |Bits |Access   |Name     |Descriptions   |Reset |
 |-----|---------|---------|---------------|------|
|31:0 |RWSC |aud0_cap_0_value_low |csi0 new time stamp low 32bit|0x0|

**STC_AUD0_CAP_1_Value_High** <a id=STC_AUD0_CAP_1_Value_High></a>
 Offset=0x88,Total Reset Value: 0x0000_0000, Write_enable=no

 |Bits |Access   |Name     |Descriptions   |Reset |
 |-----|---------|---------|---------------|------|
|31:0 |RWSC |aud0_cap_1_value_high |csi0 old time stamp high 32bit|0x0|

**STC_AUD0_CAP_1_Value_low** <a id=STC_AUD0_CAP_1_Value_low></a>
 Offset=0x8c,Total Reset Value: 0x0000_0000, Write_enable=no

 |Bits |Access   |Name     |Descriptions   |Reset |
 |-----|---------|---------|---------------|------|
|31:0 |RWSC |aud0_cap_1_value_low |csi0 old time stamp low 32bit|0x0|

**STC_AUD1_CAP_0_Value_High** <a id=STC_AUD1_CAP_0_Value_High></a>
 Offset=0x90,Total Reset Value: 0x0000_0000, Write_enable=no

 |Bits |Access   |Name     |Descriptions   |Reset |
 |-----|---------|---------|---------------|------|
|31:0 |RWSC |aud1_cap_0_value_high |csi0 new time stamp high 32bit|0x0|

**STC_AUD1_CAP_0_Value_low** <a id=STC_AUD1_CAP_0_Value_low></a>
 Offset=0x94,Total Reset Value: 0x0000_0000, Write_enable=no

 |Bits |Access   |Name     |Descriptions   |Reset |
 |-----|---------|---------|---------------|------|
|31:0 |RWSC |aud1_cap_0_value_low |csi0 new time stamp low 32bit|0x0|

**STC_AUD1_CAP_1_Value_High** <a id=STC_AUD1_CAP_1_Value_High></a>
 Offset=0x98,Total Reset Value: 0x0000_0000, Write_enable=no

 |Bits |Access   |Name     |Descriptions   |Reset |
 |-----|---------|---------|---------------|------|
|31:0 |RWSC |aud1_cap_1_value_high |csi0 old time stamp high 32bit|0x0|

**STC_AUD1_CAP_1_Value_low** <a id=STC_AUD1_CAP_1_Value_low></a>
 Offset=0x9c,Total Reset Value: 0x0000_0000, Write_enable=no

 |Bits |Access   |Name     |Descriptions   |Reset |
 |-----|---------|---------|---------------|------|
|31:0 |RWSC |aud1_cap_1_value_low |csi0 old time stamp low 32bit|0x0|

## 2.7 Watchdog

### 2.7.1 overview

&#8195; &#8195;WDT is a programmable Watchdog Timer (WDT) peripheral. This component is an AMBA 2.0-compliant Advanced Peripheral Bus (APB) slave device. WDT can provide interrupt and reset to SOC. Output reset signal can be used to reset CPUs or whole SOC. K230 provides two wdts.

### 2.7.2 feature

The wdt supports the following features:

- APB3 interface support.
- watchdog counter width of 32 bits.
- Counter counts down from a preset value to 0 to indicate the occurrence of a timeout.
- If a timeout occurs the DW_apb_wdt can perform one of the following operations:
  - Generate a system reset
  - First generate an interrupt and even if it is cleared (or not) by the service routine by the time a second timeout occurs then generate a system reset.
- Programmable reset pulse length.

### 2.7.3 Function

<div align=center>

![](./pictures/others/diagram-wdt.png)

</div>
<div align=center>wdt diagram</div>

#### 2.7.3.1 counter

&#8195; &#8195;The wdt counts from a preset (timeout) value in descending order to zero. When the counter reaches zero, depending on the output response mode selected, either a system reset or an interrupt occurs. When the counter reaches zero, it wraps to the selected timeout value and continues decrementing. The user can restart the counter to its initial value. This is programmed by writing to the restart register at any time. The process of restarting the watchdog counter is sometimes referred to as kicking the dog. As a safety feature to prevent accidental restarts, the value 0x76 must be written to the Current Counter Value Register (WDT_CRR).

#### 2.7.3.2 interrupt

&#8195; &#8195;The wdt can be programmed to generate an interrupt (and then a system reset) when a timeout occurs. When a 1 is written to the response mode field (RMOD, bit 1) of the Watchdog Timer Control Register (WDT_CR), the wdt generates an interrupt. When WDT_NEW_RMOD = 0, if the interrupt is not cleared by the time a second timeout occurs, then it generates a system reset. When WDT_NEW_RMOD = 1, even if the interrupt is cleared by the time a second timeout occurs, it generates a system reset.

#### 2.7.3.3 system reset

&#8195; &#8195;When a 0 is written to the output response mode field (RMOD, bit 1) of the Watchdog Timer Control
Register (WDT_CR), the DW_apb_wdt generates a system reset when a timeout occurs.

**System Reset When WDT_NEW_RMOD = 1**
wdt can be programmed to generate the wdt_intr (and then a system reset) when a timeout occurs, that is when the response mode field of the Watchdog Timer Control Register (WDT_CR.RMOD) is set to 1.

When WDT_NEW_RMOD is set to 1, irrespective of whether the wdt_intr is cleared (by reading the WDT_EOI register) and if the second timeout occurs, wdt generates a system reset. For subsequent timeouts, both the interrupt and the system reset are generated. However, this system reset generation can be avoided by performing a restart, that is by writing 0x76 into the WDT_CRR register before the second or subsequent timeout occurs. This behavior of a system reset (when WDT_NEW_RMOD = 1) is enabled only if the Response Mode is set to 1 through programming the WDT_CR.RMOD register bit to 1.

**System Reset When WDT_NEW_RMOD = 0**
When WDT_NEW_RMOD is set to 0, which is the default system reset behavior in which wdt generates a system reset, if the interrupt is not cleared by the time a second timeout occurs.

#### 2.7.3.4 Reset Pulse Length

&#8195; &#8195;The reset pulse length is the number of pclk cycles for which a system reset is asserted. When a system reset
is generated, it remains asserted for the number of cycles specified by the reset pulse length plus two cycles
of synchronization delay.

### 2.7.4 operating mode

Default operating :

- Program WDT_TORR. Select required timeout period.
- Program WDT_CR. Set reset pulse length, response mode, and enable WDT.
- Write 0x76 to WDT_CRR.
- When wdt counter decrease to 0, assert interrupt.
- Can clear interrupt by reading WDT_EOI or restarting (kicking) the counter by writing 0x76 to WDT_CRR.
- Counter wraps to selected timeout period and continues to decrement.
- When wdt counter decrease to 0 and interrupt has not been cleared, assert system reset.

### 2.7.5 register summary

| Register | Offset | Description | page |
| - | - | - | - |
|WDT_CR             |0x0    |Control Register. <br>WDT_DFLT_RPL (3 bits), WDT_DFLT_RMOD (1 bit) and<br>WDT_ALWAYS_EN...| [page WDT_CR](#WDT_CR ) <br>[page WDT_CR](#WDT_CR             )<br>|
|WDT_TORR           |0x4    |Timeout Range Register  |[page WDT_TORR](#WDT_TORR           )|
|WDT_CCVR           |0x8    |Current Counter Value Register.|[page WDT_CCVR](#WDT_CCVR           )|
|WDT_CRR            |0xc    |Counter Restart Register| [page WDT_CRR](#WDT_CRR   )|
|WDT_STAT           |0x10   |Interrupt Status Register|[page WDT_STAT](#WDT_STAT  )|
|WDT_EOI            |0x14   |Interrupt Clear Register| [page WDT_EOI](#WDT_EOI   )|
|WDT_PROT_LEVEL     |0x1c   |WDT Protection level register|[page WDT_PROT_LEVEL](#WDT_PROT_LEVEL     )|
|WDT_COMP_PARAM_5   |0xe4   |Component Parameters Register 5 Note: This is a constant read-only register that contains encoded information about the component'sparameter settings. |[page WDT_COMP_PARAM_5](#WDT_COMP_PARAM_5)|
|WDT_COMP_PARAM_4   |0xe8   |Component Parameters Register 4 Note: This is a constant read-only register that contains encoded information about the component'sparameter settings. |[page WDT_COMP_PARAM_4](#WDT_COMP_PARAM_4)|
|WDT_COMP_PARAM_3   |0xec   |Component Parameters Register 3 Note: This is a constant read-only register that contains encoded information about the component'sparameter settings. |[page WDT_COMP_PARAM_3](#WDT_COMP_PARAM_3)|
|WDT_COMP_PARAM_2   |0xf0   |Component Parameters Register 2 Note: This is a constant read-only register that contains encoded information about the component'sparameter settings. |[page WDT_COMP_PARAM_2](#WDT_COMP_PARAM_2)|
|WDT_COMP_PARAM_1   |0xf4   |Component Parameters Register 1 Note: This is a constant read-only register that contains encoded information about the component'sparameter settings. |[page WDT_COMP_PARAM_1](#WDT_COMP_PARAM_1)|
|WDT_COMP_VERSION   |0xf8   |Component Version Register |[page WDT_COMP_VERSION](#WDT_COMP_VERSION   )|
|WDT_COMP_TYPE      |0xfc   |Component Type Register |[page WDT_COMP_TYPE](#WDT_COMP_TYPE      )|

### 2.7.6 register description

 <a id=WDT_CR></a>WDT_CR

 Offset=0x00,

|Bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:6 |RSVD_WDT_CR |0 |R |WDT_CR[31:6] Reserved bits and read as zero (0).<br>Exists: Always|
|5 |NO_NAME |0 |R/W |Redundant R/W bit. Included for ping test purposes, as it is the only R/W register bit that is in every configuration of the wdt.<br>Exists: Always|
|4:2 |RPL |3'h3 |R/W |Reset pulse length.<br>Writes have no effect when the configuration parameter WDT_HC_RPL is 1, making the register bits read-only. This is used to select the number of pclk cycles for which the system reset stays asserted. The range of values available is 2 to 256 pclk cycles.<br>Note: When WDT_SYNC_CLK_MOPE_ENABLE = 1, the total reset pulse length also includes the reset synchronization delay and the time taken for pclk to be made available. <br>**Values:**<br>0x0 (PCLK_CYCLES2): 2 pclk cycles<br>0x1 (PCLK_CYCLES4): 4 pclk cycles<br>0x2 (PCLK_CYCLES8): 8 pclk cycles<br>0x3 (PCLK_CYCLES16): 16 pclk cycles<br>0x4 (PCLK_CYCLES32): 32 pclk cycles<br>0x5 (PCLK_CYCLES64): 64 pclk cycles<br>0x6 (PCLK_CYCLES128): 128 pclk cycles<br>0x7 (PCLK_CYCLES256): 256 pclk cycles<br>Exists: Always|
|1 |RMOD |0 |R/W |Response mode.<br>Writes have no effect when the parameter WDT_HC_RMOD= 1, thus this register becomes read-only. Selects the outputresponse generated to a timeout.<br>**Values:**<br>0x0 (RESET): Generate a system reset<br>0x1 (INTERRUPT): First generate an interrupt and even if it is cleared by the time a second timeout occurs then generate a system reset<br>Exists: Always|
|0 |WDT_EN |0 |R/W |WDT enable.<br>When the configuration parameter WDT_ALWAYS_EN = 0, this bit can be set; otherwise, it is read-only. This bit is usedto enable and disable the DW_apb_wdt. When disabled, the counter does not decrement. Thus, no interrupts or system resets are generated.<br>The wdt is used to prevent system lock-up. To prevent a software bug from disabling the wdt, once this bit has been enabled, it can be cleared only by a system reset.<br>**Values:**<br>0x0 (DISABLED): Watchdog timer disabled<br>0x1 (ENABLED): Watchdog timer enabled|

 <a id=WDT_TORR></a>WDT_TORR

 Offset=0x04

|Bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:4 |Reserved |0 |R |WDT_TORR[31:24] Reserved and read as zero (0).<br>Exists: Always|
|3:0 |TOP |4'h0 |R/W | Timeout period.<br>Writes have no effect when the configuration parameterWDT_HC_TOP = 1, thus making this register read-only. This field is used to select the timeout period from which the watchdog counter restarts. A change of the timeout period takes effect only after the next counter restart (kick).<br>The range of values is limited by the WDT_CNT_WIDTH. IfTOP is programmed to select a range that is greater than the counter width, the timeout period is truncated to fit to the counter width. This affects only the non-user specified valuesas users are limited to these boundaries during configuration.<br>The range of values available for a 32-bit watchdog counter are:<br>    Where i = TOP and t = timeout period<br>For i = 0 to 15<br>if WDT_USE_FIX_TOP==1<br>t = 2(16 + i)<br>else<br>t = WDT_USER_TOP_(i)<br>**Values:**<br>0x0 (USER0_OR_64K): Time out of WDT_USER_TOP_0 or 64K Clocks<br>0x1 (USER1_OR_128K): Time out of WDT_USER_TOP_1 or 128K Clocks<br>0x2 (USER2_OR_256K): Time out of WDT_USER_TOP_2 or 256K Clocks<br>0x3 (USER3_OR_512K): Time out of WDT_USER_TOP_3 or 512K Clocks<br>0x4 (USER4_OR_1M): Time out of WDT_USER_TOP_4 or 1M Clocks<br>0x5 (USER5_OR_2M): Time out of WDT_USER_TOP_5 or 2M Clocks<br>0x6 (USER6_OR_4M): Time out of WDT_USER_TOP_6 or 4M Clocks<br>0x7 (USER7_OR_8M): Time out of WDT_USER_TOP_7 or 8M Clocks<br>0x8 (USER8_OR_16M): Time out of WDT_USER_TOP_8 or 16M Clocks<br>0x9 (USER9_OR_32M): Time out of WDT_USER_TOP_9 or 32M Clocks<br>0xa (USER10_OR_64M): Time out of WDT_USER_TOP_10 or 64M Clocks<br>0xb (USER11_OR_128M): Time out of WDT_USER_TOP_11 or 128M Clocks<br>0xc (USER12_OR_256M): Time out of WDT_USER_TOP_12 or 256M Clocks<br>0xd (USER13_OR_512M): Time out of WDT_USER_TOP_13 or 512M Clocks<br>0xe (USER14_OR_1G): Time out of WDT_USER_TOP_14 or 1G Clocks<br>0xf (USER15_OR_2G): Time out of WDT_USER_TOP_15 or 2G Clocks<br>Exists: Always|

 <a id=WDT_CCVR></a>WDT_CCVR

 Offset=0x08

|Bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:0 |WDT_CCVR |32'hFFFF |R |WDT Current Counter Value Register.<br>This register, when read, is the current value of the internal counter. This value is read coherently when ever it is read, which is relevant when the APB_DATA_WIDTH is less than the counter width.<br>Exists: Always<br>Volatile: true|

 <a id=WDT_CRR></a>WDT_CRR

 Offset=0x0c

|Bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:8 |RSVD_WDT_CRR |0 |W |WDT_CRR[31:24] Reserved bits - Write Only<br>Exists: Always|
|7:0 |WDT_CRR |0 |W  |Counter Restart Register.<br>This register is used to restart the WDT counter. As a safety feature to prevent accidental restarts, the value 0x76 must be written. A restart also clears the WDT interrupt. Reading this register returns zero.<br>**Values:**<br>- 0x76 (RESTART): Watchdog timer restart command<br>Exists: Always|

 <a id=WDT_STAT></a>WDT_STAT

 Offset=0x10

|Bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:1 |RSVD_WDT_STAT |0 |R | WDT_STAT[31] Reserved bits - Read Only<br>Exists: Always<br>Volatile: true|
|0 |WDT_STAT |0 |R |Interrupt status register<br>This register shows the interrupt status of the WDT.<br>Values:<br>■ 0x0 (INACTIVE): Interrupt is inactive<br>■ 0x1 (ACTIVE): Interrupt is active regardless of polarity<br>Exists: Always<br>Volatile: true|

 <a id=WDT_EOI></a>WDT_EOI

 Offset=0x14

|Bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:1 |RSVD_WDT_EOI |0 |R |RSVD_WDT_EOI[31] Reserved bits and read as zero (0).<br>Exists: Always<br>Volatile: true|
|0 |WDT_EOI |0 |R |Interrupt Clear Register.<br>Clears the watchdog interrupt. This can be used to clear the interrupt without restarting the watchdog counter.<br>Exists: Always<br>Volatile: true|

 <a id=WDT_PROT_LEVEL></a>WDT_PROT_LEVEL

 Offset=0x1c

|Bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:3 |RSVD_WDT_PROT_LEVEL |0 |R  |WDT_PROT_LEVEL[31:29]Reserved field- read-only<br>Exists: Always|
|2:0 |WDT_PROT_LEVEL |3'h2 |R/W |Protection level register.<br>Enabling protection on any of its three bits would require a match on the input PPROT signal to gain access to protected registers of the WDT.<br>Exists: Always|

 <a id=WDT_COMP_PARAM_5></a>WDT_COMP_PARAM_5

 Offset=0xe4

|Bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:0 |CP_WDT_USER_TOP_MAX |32'h0 |R |Upper limit of Timeout Period parameters. <br>Exists: Always|

 <a id=WDT_COMP_PARAM_4></a>WDT_COMP_PARAM_4

 Offset=0xe8

|Bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:0 |CP_WDT_USER_TOP_INIT_MAX |32'h0 |R |Upper limit of Initial Timeout Period parameters. <br>Exists: Always|

 <a id=WDT_COMP_PARAM_3></a>WDT_COMP_PARAM_3

 Offset=0xec

|Bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:0 |CD_WDT_TOP_RST |32'h0 |R |The value of this register is derived from the WDT_TOP_RST parameter.<br>Exists: Always|

 <a id=WDT_COMP_PARAM_2></a>WDT_COMP_PARAM_2

 Offset=0xf0

|Bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:0 |CP_WDT_CNT_RST |32'hffff |R |The value of this register is derived from the WDT_RST_CNT parameter.<br>Exists: Always|

 <a id=WDT_COMP_PARAM_1></a>WDT_COMP_PARAM_1

 Offset=0xf4

|Bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:29 |RSVD_31_29 |0 | R |WDT_COMP_PARAM_1[31:29]Reserved bits and read as zero (0).<br>Exists: Always|
|28:24 |WDT_CNT_WIDTH |5'h10 |R |The Watchdog Timer counter width. <br>Exists: Always|
|23:20 |WDT_DFLT_TOP_INIT |4'h0 |R |Describes the initial timeout period that is available directly after reset. It controls the reset value of the register. <br>Exists: Always|
|19:16 |WDT_DFLT_TOP |4'h0 |R |Selects the timeout period that is available directly after reset. It controls the reset value of the register. <br>Exists: Always|
|15:13 |RSVD_15_13 |3'h0 |R |WDT_COMP_PARAM_1[15:13] Reserved bits and read as zero (0).<br>Exists: Always|
|12:10 |WDT_DFLT_RPL |3'h3 |R |The reset pulse length that is available directly after reset.<br>Exists: Always|
|9:8 |APB_DATA_WIDTH |2'h2 |R |Width of the APB Data Bus to which this component is attached.<br>**Values:**<br>■ 0x0 (APB_8BITS): APB data width is 8 bits<br>■ 0x1 (APB_16BITS): APB data width is 16 bits<br>■ 0x2 (APB_32BITS): APB data width is 32 bits<br>Exists: Always|
|7 |WDT_PAUSE |1'h0 |R |Configures the peripheral to have a pause enable signal (pause) on the interface that can be used to freeze the watchdog counter during pause mode.<br>**Values:**<br>■ 0x0 (DISABLED): Pause enable signal is non existent<br>■ 0x1 (ENABLED): Pause enable signal is included<br>Exists: Always|
|6 |WDT_USE_FIX_TOP |1'h1 |R |When this parameter is set to 1, timeout period range is fixed. The range increments by the power of 2 from 2^16 to 2^(WDT_CNT_WIDTH-1). When this parameter is set to 0, the user must define the timeout period range (2^8 to 2^(WDT_CNT_WIDTH)-1) using the WDT_USER_TOP_(i) parameter.<br>**Values:**<br>■ 0x0 (USERDEFINED): User must define timeout values<br>■ 0x1 (PREDEFINED): Use predefined timeout values<br>Exists: Always|
|5 |WDT_HC_TOP |1'h0 |R |When set to 1, the selected timeout period(s) is set to be hard coded.<br>**Values:**<br>■ 0x0 (PROGRAMMABLE): Timeout period is programmable<br>■ 0x1 (HARDCODED): Timeout period is hard coded<br>Exists: Always|
|4 |WDT_HC_RPL |1'h0 |R |Configures the reset pulse length to be hard coded.<br>**Values:**<br>■ 0x0 (PROGRAMMABLE): Reset pulse length is programmable<br>■ 0x1 (HARDCODED): Reset pulse length is hardcoded<br>Exists: Always|
|3 |WDT_HC_RMOD |1'h0 |R |Configures the output response mode to be hard coded.<br>**Values:**<br>■ 0x0 (PROGRAMMABLE): Output response mode is programmable<br>■ 0x1 (HARDCODED): Output response mode is hard coded<br>Exists: Always|
|2 |WDT_DUAL_TOP |1'b0 |R |When set to 1, includes a second timeout period that is used for initialization prior to the first kick.<br>**Values:**<br>■ 0x0 (DISABLED): Second timeout period is not present<br>■ 0x1 (ENABLED): Second timeout period is present<br>Exists: Always|
|1 |WDT_DFLT_RMOD |1'b0 |R |Describes the output response mode that is available directly after reset. Indicates the output response the WDT gives if a zero count is reached; that is, a system reset if equals 0 and an interrupt followed by a system reset, if equals 1. If WDT_HC_RMOD is 1, then default response mode is the only possible output response mode. <br>Values:<br>■ 0x0 (DISABLED): System reset only<br>■ 0x1 (ENABLED): Interrupt and system reset<br>Exists: Always|
|0 |WDT_ALWAYS_EN |1'b0 |R |Configures the WDT to be enabled from reset. If this setting is 1, the WDT is always enabled and a write to the WDT_EN field (bit 0) of the Watchdog Timer Control Register (WDT_CR) to disable it has no effect.<br>**Values:**<br>■ 0x0 (DISABLED): Watchdog timer disabled on reset<br>■ 0x1 (ENABLED): Watchdog timer enabled on reset<br>Exists: Always|

 <a id=WDT_COMP_VERSION></a>WDT_COMP_VERSION

 Offset=0xf8

|Bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:0 |WDT_COMP_VERSION |32'h3131_302a |R |ASCII value for each number in the version, followed by *. For example, 32_30_31_2A represents the version 2.01*.<br>Exists: Alway|

 <a id=WDT_COMP_TYPE></a>WDT_COMP_TYPE

 Offset=0xfc

|Bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:0 |WDT_COMP_TYPE |32'h4457_0120 |R |Constant value 0x44570120<br>Exists: Alway|

## 2.8 RTC

### 2.8.1 Overview

&#8195; &#8195;Function Real Time Clock (RTC), mainly includes timing (calendar), timing interrupt (timing alarm clock), cycle interrupt (hourly alarm clock) these three parts of the function, among which the calendar function we use the most. RTC contains two 32bit time counting registers that can output the year (including the leap year identifier), month, day, week, hour, minute and second. RTC timing requires the use of an external crystal oscillator clock source (crystal oscillator frequency: 32768Hz=2^15Hz). RTC, placed in PMU, has a separate power supply system and a separate reset. It can continue to work in the case of power failure of the host (normal power failure of the system and abnormal shutdown of the system), so it can provide accurate real-time time for people or accurate time benchmark for the system. Its typical application scenarios include: calendar, alarm clock, hour ticking, etc.<br>

### 2.8.2 Feature

The RTC has the following features:<br>

- typical working frequency: external clock source 32768 Hz<br>
- involved in the work mode: normal working mode, independent power supply working mode<br>
- interface type: APB3.0 interface<br>
- support calendar initial value configuration, configuration items including year, month, day, week, when, minutes and seconds<br>
- can read less than 1 second counter count, and the initial values can be configured, minimum scale unit for each calibration cycle of the crystals<br>
- support disruption: a timer interrupt (configurable project includes year, month, day, week,, minutes and seconds), the interrupt for level interrupts, need to register to clear; Periodic interruption (including annual, monthly, daily, weekly, every hour, every minute, every second, every 1/8 of a second, 1/64 of a second trigger interrupt) the interrupts for pulse, pulse width is two 32768 hz clock cycles<br>
- typical application scenario: calendar, timing interrupt trigger interrupt trigger, cycle<br>
- other features: a regular in the system domain, need external power supply; A low speed clock of 32768Hz is required<br>

### 2.8.3 Block Diagram

[Figure 2-8-1](#Figure_2-8-1) shows the following functional groupings of the main interfaces to the RTC block

<center>
<a id=Figure_2-8-1></a>

![](./pictures/chapter/2/2-8-1.png)<br>

Figure <a id=2.8图1></a>2-8-1 RTC Block Diagram<br></center>

&#8195; &#8195;As shown in the Figure [2-8-1](#Figure_2-8-1), the RTC module needs a high-precision 32.768KHz clock as the basic clock of real time timing. Through the APB bus interface, the initial value configuration of its internal time register, and the interrupt control configuration of its timing time register and interrupt control register can be carried out. RTC can produce periodic and periodic interrupts. RTC is placed in PMU, and LDO provides 0.8V power supply to it, so that it can work in normal mode and independent power supply mode respectively (the two modes have no perception difference for RTC). In normal working mode, the system does not power off, the pclk clock is effective, the RTC register can be configured; In the independent power supply mode, the system is powered off and the pclk clock fails. RTC only retains the functions of real-time timing and interrupt, and the register cannot be configured.<br>

### 2.8.4 Function Description

&#8195; &#8195;RTC, as shown in the Figure [2-8-2](#2.8图2), consists of three sub-modules: RTC_register, RTC_Timer and RTC_interrupt.<br>
The RTC_register module is a register module of RTC. It mainly interacts with the system through the APB bus and stores the configuration information of RTC delivered by the system (including the initialization time of timed RTC, timing time of interrupt and interrupt control information). When the system is powered off, the registers inside the module cannot be rewritten.<br>
The RTC_Timer module is the main functional module of RTC, which is used to realize the real-time timing function and complete the counting of year, month, day, week, hour, minute and second. RTC The minimum unit of timing is one cycle of a 32768Hz clock. RTC The function of automatically setting a leap in leap years is supported.<br>
The RTC_interrupt module is the interrupt generation unit of RTC, which mainly generates periodic interrupt and periodic interrupt. The timed interrupt supports each independent timed interrupt of the year, month, day, week, hour, minute, and second, or several combinations of timed interrupts. The year triggers the comparison of leap year flags, and the century triggers the comparison of the preceding and later century flags. Periodic interrupt can be triggered every year, month, day, week, hour, minute, second, 1/8 second, and 1/64 second.<br>

![](./pictures/chapter/2/2-8-2.png)<br>

Figure <a id=2.8图2>2-8-2</a> RTC Architecture Diagram<br>

RTC provides three functions: perpetual calendar, periodic interrupt and periodic interrupt:<br>

1. Calendar function is mainly realized by basic counter, second counter, minute counter, hour counter, day counter, week counter, month counter and year counter. The basic counter is controlled by 323768Hz clock, each clock increases by 1; The second counter is increased by 1 when the base counter returns to 0. The minute counter increases by 1 when the second counter returns to 0. Similarly, other counters are also carried in this way to achieve real-time timing. According to the leap algorithm, the leap register can be automatically set in leap year.<br>
2. The periodic interrupt and periodic interrupt functions are generated by the interrupt unit.<br>

- Timing interrupt: The interrupt control register first determines which values in the preset value register of timing alarm clock (including: year, month, day, week, hour, minute, second) are compared with the value in the time and date register. When matched, the corresponding timing alarm clock interrupt is triggered. Finally, all timing alarm clock interrupts are matched as the output of the total alarm clock interrupt, which is enabled and cleared by the system.<br>
- Cycle interrupt function: When the year, month, day, week, hour, minute and second increase by 1 hour, every 1/8 second and every 1/64 second, the corresponding cycle interrupt will be triggered respectively. Then the interrupt control register will decide which time interrupt will be output as the source of cycle interrupt. The interrupt is enabled by the system and maintains two cycles.<br>

### 2.8.5 Register Description

#### 2.8.5.1 Register Summary

The RTC base addresses is 0x9100_0C00.<br>

Table **<a id=2.8表1></a>2-8-1** Summary of RTC registers<br>

|Offset Address |Register |Description |Page |
|---------------|---------|------------|-----|
|0x00           |DATE     |It is used to store the time register of century (including pre-century... |[2-8-2](#2.8表2) |
|0x04           |TIME     |A time register used to store weeks, hours, minutes and seconds|[2-8-3](#2.8表3) |
|0x08           |ALARM_DATE |A preset time register used to store the century (including pre-century... |[2-8-4](#2.8表4) |
|0x0C           |ALARM_TIME |A preset time register that stores weeks, hours, minutes, and seconds... |[2-8-5](#2.8表5) |
|0x10           |COUNT    |A register used to store the count value and maximum count comparison... |[2-8-6](#2.8表6) |
|0x14           |INT_CTRL |A register used to store RTC interrupt control information |[2-8-7](#2.8表7) |

#### 2.8.5.2 Register Description

##### 2.8.5.2.1 DATE

- Name: Date register<br>
- Description: It is used to store the time register of century (including pre-century and post-century flag bits), year (including leap year leap flag bits), month, and day<br>
- Reset Value: 0x1_0101<br>
- Offset Address: 0x00<br>

Table **<a id=2.8表2></a>2-8-2** Fields for Register: DATE<br>

|Bits |Access |Name |Description |Reset Value |
|-----|-------|-----|------------|------------|
|31   |R      |RSVD |Reserved |0x0 |
|30:24|R/W    |year_H|Annual high (thousand, hundred) digit count value, 0~127 |0x0 |
|23   |R/W    |leap_year |Leap year leap flag bit: 0: non-leap year; 1: Leap year|0x0 |
|22:16|R/W    |year_L|The low (ten or ten) digit value of the year, 1~100|0x1 |
|15:12|R      |RSVD |Reserved |0x0 |
|11:8 |R/W    |month|Monthly value, 1~12|0x1 |
|7:5  |R      |RSVD |Reserved |0x0 |
|4:0  |R/W    |day  |Daily value, 1~31|0x1 |

##### 2.8.5.2.2 TIME

- Name: Time register<br>
- Description: A time register used to store weeks, hours, minutes and seconds<br>
- Reset Value: 0x00<br>
- Offset Address: 0x04<br>

Table **<a id=2.8表3></a>2-8-3** Fields for Register: TIME<br>

|Bits |Access |Name |Description |Reset Value |
|-----|-------|-----|------------|------------|
|31:27 |R |RSVD |Reserved |0x0 |
|26:24 |R/W |week |Weekly value, 0~6|0x0 |
|23:21 |R |RSVD |Reserved |0x0 |
|20:16 |R/W |hour |Hour value, 0~23 |0x0 |
|15:14 |R |RSVD |Reserved |0x0 |
|13:8 |R/W |minute |The value of minutes, 0~59 |0x0 |
|7:6 |R |RSVD |Reserved |0x0 |
|5:0 |R/W |second |Number of seconds, 0~59|0x0 |

##### 2.8.5.2.3 ALARM_DATE

- Name: Preset date register<br>
- Description: A preset time register used to store the century (including pre-century and post-century flag bits), year (including leap year leap flag bits), month, and day of the preset timing interrupt<br>
- Reset Value: 0x1_0101<br>
- Offset Address: 0x08<br>

Table **<a id=2.8表4></a>2-8-4** Fields for Register: ALARM_DATE<br>

|Bits |Access |Name |Description |Reset Value |
|-----|-------|-----|------------|------------|
|31 |R |RSVD |Reserved |0x0 |
|30:24 |R/W |alarm_year_H |Timing interrupt preset the high (thousand, hundred) digit value of the year, 0~127 |0x0 |
|23 |R |RSVD |Reserved |0x0 |
|22:16 |R/W |alarm_year_L |Timing interrupt preset the low (ten or ten) digit value of the year, 1~100 |0x1 |
|15:12 |R |RSVD |Reserved |0x0 |
|11:8 |R/W |alarm_month |Timing interrupt preset value in monthly, 1~12 |0x1 |
|7:5 |R |RSVD |Reserved |0x0 |
|4:0 |R/W |alarm_day |Timing interrupt preset value in daily, 1~31 |0x1 |

##### 2.8.5.2.4 ALARM_TIME

- Name: Preset time register<br>
- Description: A preset time register that stores weeks, hours, minutes, and seconds of preset timing interrupts<br>
- Reset Value: 0x00<br>
- Offset Address: 0x0C<br>

Table **<a id=2.8表5></a>2-8-5** Fields for Register: ALARM_TIME<br>

|Bits |Access |Name |Description |Reset Value |
|-----|-------|-----|------------|------------|
|31:27 |R |RSVD |Reserved |0x0 |
|26:24 |R/W |alarm_week |Timing interrupt preset value in weekly, 0~6 |0x0 |
|23:21 |R |RSVD |Reserved |0x0 |
|20:16 |R/W |alarm_hour |Timing interrupt preset value in hour, 0~23 |0x0 |
|15:14 |R |RSVD |Reserved |0x0 |
|13:8 |R/W |alarm_minute |Timing interrupt preset value in minutes, 0~59 |0x0 |
|7:6 |R |RSVD |Reserved |0x0 |
|5:0 |R/W |alarm_second |Timing interrupt preset value in seconds, 0~59 |0x0 |

##### 2.8.5.2.5 COUNT

- Name: Count value register<br>
- Description: A register used to store the count value and maximum count comparison value of the base timer<br>
- Reset Value: 0x7FFF_0000<br>
- Offset Address: 0x10<br>

Table **<a id=2.8表6></a>2-8-6** Fields for Register: COUNT<br>

|Bits |Access |Name |Description |Reset Value |
|-----|-------|-----|------------|------------|
|31 |R |RSVD |Reserved |0x0 |
|30:16 |R/W |sum_count |The preset maximum count value of the basic counter, typical value is 32,767 |0x7FFF |
|15 |R |RSVD |Reserved |0x0 |
|14:0 |R/W |curr_count |Current count value of basic counter, 0~32767 |0x0 |

##### 2.8.5.2.6 INT_CTRL

- Name: Interrupt control register<br>
- Description: A register used to store RTC interrupt control information<br>
- Reset Value: 0x00<br>
- Offset Address: 0x14<br>

Table **<a id=2.8表7></a>2-8-7** Fields for Register: INT_CTRL<br>

|Bits |Access |Name |Description |Reset Value |
|-----|-------|-----|------------|------------|
|31 |R |RSVD |Reserved |0x0 |
|30 |R/W |year_cmp |Annual value comparison triggers a timed interrupt |0x0 |
|29 |R/W |month_cmp |The monthly value comparison triggers a fixed interruption |0x0 |
|28 |R/W |day_cmp |Day value comparison triggers a timed interrupt |0x0 |
|27 |R/W |week_cmp |Weekly value comparison triggers a timed interrupt |0x0 |
|26 |R/W |hour_cmp |Time interrupt triggered by hour value comparison |0x0 |
|25 |R/W |minute_cmp |Minute value comparison triggers a timed interrupt |0x0 |
|24 |R/W |second_cmp |The second value comparison triggers a timed interrupt |0x0 |
|23:18 |R |RSVD |Reserved |0x0 |
|17 |RWSC |alarm_clr |Timed Interrupt Clear |0x0 |
|16 |R/W |alarm_en |Timed interrupt enable |0x0 |
|15:13 |R |RSVD |Reserved |0x0 |
|12:9 |R/W |tick_sel |Cycle interrupt trigger source selection:<br>0000: 1/64 second interrupt<br>0001: 1/8 second interrupt<br>0010: 1 second interrupt<br>0011: 1 minute interrupt<br>0100: 1 hour interrupt<br>0101: 1 week interrupt<br>0110: 1 day interrupt<br>0111: 1 month interrupt<br>1000: 1 whole year interrupt |0x0 |
|8 |R/W |tick_en |Cycle interrupt enable |0x0 |
|7:2 |R |RSVD |Reserved |0x0 |
|1 |R/W |timer_r_en |Timer current value read out enable |0x0 |
|0 |R/W |timer_w_en |Timer initial value write enable |0x0 |

### 2.8.6 Application Notes

1. A note on the time register<br>
The initial time of RTC can be configured via a register. The low year_L is timed from 1 to 100 for the first century; The high of the year (year_H) starts at 0 and ends at a maximum of 127. For example, in 2000, the low of the year is 100, and the high of the year is 19; For example, in 2005, the low of the year is 5 and the high of the year is 20.<br>

2. A note on the interrupt register<br>
RTC A timed interrupt can be triggered by the year, month, day, week, hour, minute and second alone or by several combinations of them. It is a level interrupt and requires register clearing. The trigger source of cycle interrupt can be selected as year, month, day, week, hour, minute, second, 1/8 second and 1/64 second respectively, which is pulse interrupt. The pulse width is two 32768Hz clock cycles.<br>

3. A note on the base counter registers<br>
The count clock of the basic counter is 32768Hz, so the count from 0 to 32767 is 1 second. The initial count value can be configured, and the maximum count value is generally configured as 32767.<br>

4. Configuration flow about registers<br>
When configuring the register of RTC, you need to configure the ALARM_DATE and ALARM_TIME registers, the interrupt control (INT_CTRL) register, the initial TIME (DATE and TIME) register, and the basic counter (COUNT) register.<br>
NOTE: After the RTC module is powered on for the first time, it usually keeps working and does not reset.

## 2.9 Mailbox

### 2.9.1 Overview

&#8195; &#8195;This article describes the design of the K230, which is located within SYSCTL and involves the following functions.<br>
(1)cpu0_sys and cpu1_sys shake hands with each other and share storage resources through a hardware mutual exclusion (interlock) mechanism.<br>
(2) The cpu0_sys and cpu1_sys modules perform register configuration for certain submodules.<br>
(3) Query reading of certain submodule status information by cpu0_sys and cpu1_sys.

### 2.9.2 Features

(1)Bus interface: Mailbox with APB 3.0 interface.<br>
(2)Data bit width: 32bit, configurable via APB bus.<br>
(3)Configuring the clock: configuring the clock to be the pclk clock.<br>
(4)Support for hardware locks.<br>
(5)Support for cpu0_sys and cpu1_sys to send interrupts to each other.<br>
(6)Support for register configuration and status reading of submodules.<br>

### 2.9.3 Function Description

[Figure 2-9-1](#Figure_2-9-1) Block diagram of mailbox structure

<a id=Figure_2-9-1></a>

![](./pictures/images/mailbox.png)

&#8195; &#8195;As shown above, the Mailbox clock reset signal comes from mailbox_pclk and mailbox_presetn of sysctrl, and the default operating frequency is 100MHz.
Mailbox is composed of interface control module, mutual exclusion lock module and RegFile module. The interface control module is responsible for communicating with the bus interface; the mutual exclusion lock module provides mutual exclusion lock service to cpu0_sys and cpu1_sys; RegFile is responsible for signal configuration or state latching of each module.

### 2.9.4 Operation Mode

&#8195; &#8195;The mailbox modules can all be configured with information and sub-module status reading via APB3.0 bus.

### 2.9.5 Register Summary

The base address of Mailbox is 0x9110_4000.
Table 2- Summary of Mailbox registers

| Offset <br>Address | Register                             | Description                                    |
|--------------------|--------------------------------------|------------------------------------------------|
| 0x0000             | [CPU2DSP_INT_EN0](#mb_jump1)         | cpu0_sys2cpu1_sys interrupt enable register 0  |
| 0x0004             | [CPU2DSP_INT_SET0](#mb_jump2)        | cpu0_sys2cpu1_sys interrupt setting register 0 |
| 0x0008             | [CPU2DSP_INT_CLEAR0](#mb_jump3)      | cpu0_sys2cpu1_sys interrupt clear register 0   |
| 0x000C             | [CPU2DSP_INT_STATUS0](#mb_jump4)     | cpu0_sys2cpu1_sys interrupt status register 0  |
| 0x0010             | [CPU2DSP_INT_ERR0](#mb_jump5)        | cpu0_sys2cpu1_sys interrupt error register 0   |
| 0x0014             | [DSP2CPU_INT_EN0](#mb_jump6)         | cpu1_sys2cpu0_sys interrupt enable register 0  |
| 0x0018             | [DSP2CPU_INT_SET0](#mb_jump7)        | cpu1_sys2cpu0_sys interrupt setting register 0 |
| 0x001C             | [DSP2CPU_INT_CLEAR0](#mb_jump8)      | cpu1_sys2cpu0_sys interrupt clear register 0   |
| 0x0020             | [DSP2CPU_INT_STATUS0](#mb_jump9)     | cpu1_sys2cpu0_sys interrupt status register 0  |
| 0x0024             | [DSP2CPU_INT_ERR0](#mb_jump10)       | cpu1_sys2cpu0_sys interrupt error register 0   |
| 0x0028             | [CPU2DSP_INT_EN1](#mb_jump11)        | Same as group 0 register description           |
| 0x002C             | [CPU2DSP_INT_SET1](#mb_jump12)       | Same as group 0 register description           |
| 0x0030             | [CPU2DSP_INT_CLEAR1](#mb_jump13)     | Same as group 0 register description           |
| 0x0034             | [CPU2DSP_INT_STATUS1](#mb_jump14)    | Same as group 0 register description           |
| 0x0038             | [CPU2DSP_INT_ERR1](#mb_jump15)       | Same as group 0 register description           |
| 0x003C             | [DSP2CPU_INT_EN1](#mb_jump16)        | Same as group 0 register description           |
| 0x0040             | [DSP2CPU_INT_SET1](#mb_jump17)       | Same as group 0 register description           |
| 0x0044             | [DSP2CPU_INT_CLEAR1](#mb_jump18)     | Same as group 0 register description           |
| 0x0048             | [DSP2CPU_INT_STATUS1](#mb_jump19)    | Same as group 0 register description           |
| 0x004C             | [DSP2CPU_INT_ERR1](#mb_jump20)       | Same as group 0 register description           |
| 0x0050             | [CPU2DSP_INT_EN2](#mb_jump21)        | Same as group 0 register description           |
| 0x0054             | [CPU2DSP_INT_SET2](#mb_jump22)       | Same as group 0 register description           |
| 0x0058             | [CPU2DSP_INT_CLEAR2](#mb_jump23)     | Same as group 0 register description           |
| 0x005C             | [CPU2DSP_INT_STATUS2](#mb_jump24)    | Same as group 0 register description           |
| 0x0060             | [CPU2DSP_INT_ERR2](#mb_jump25)       | Same as group 0 register description           |
| 0x0064             | [DSP2CPU_INT_EN2](#mb_jump26)        | Same as group 0 register description           |
| 0x0068             | [DSP2CPU_INT_SET2](#mb_jump27)       | Same as group 0 register description           |
| 0x006C             | [DSP2CPU_INT_CLEAR2](#mb_jump28)     | Same as group 0 register description           |
| 0x0070             | [DSP2CPU_INT_STATUS2](#mb_jump29)    | Same as group 0 register description           |
| 0x0074             | [DSP2CPU_INT_ERR2](#mb_jump30)       | Same as group 0 register description           |
| 0x0078             | [CPU2DSP_INT_EN3](#mb_jump31)        | Same as group 0 register description           |
| 0x007C             | [CPU2DSP_INT_SET3](#mb_jump32)       | Same as group 0 register description           |
| 0x0080             | [CPU2DSP_INT_CLEAR3](#mb_jump33)     | Same as group 0 register description           |
| 0x0084             | [CPU2DSP_INT_STATUS3](#mb_jump34)    | Same as group 0 register description           |
| 0x0088             | [CPU2DSP_INT_ERR3](#mb_jump35)       | Same as group 0 register description           |
| 0x008C             | [DSP2CPU_INT_EN3](#mb_jump36)        | Same as group 0 register description           |
| 0x0090             | [DSP2CPU_INT_SET3](#mb_jump37)       | Same as group 0 register description           |
| 0x0094             | [DSP2CPU_INT_CLEAR3](#mb_jump38)     | Same as group 0 register description           |
| 0x0098             | [DSP2CPU_INT_STATUS3](#mb_jump39)    | Same as group 0 register description           |
| 0x009C             | [DSP2CPU_INT_ERR3](#mb_jump40)       | Same as group 0 register description           |
| 0x00A0             | [MAILBOX0](#mb_jump41)               | MAILBOX interlock register 0                   |
| 0x00A4             | [MAILBOX1](#mb_jump42)               | MAILBOX interlock register 1                   |
| 0x00A8             | [MAILBOX2](#mb_jump43)               | MAILBOX interlock register 2                   |
| 0x00AC             | [MAILBOX3](#mb_jump44)               | MAILBOX interlock register 3                   |
| 0x00B0-            | [MAILBOX4-](#mb_jump45)              | MAILBOX interlock register 4                   |
| 0x0298             | [MAILBOX126](#mb_jump45)             | MAILBOX interlock register 126                 |
| 0x029C             | [MAILBOX127](#mb_jump47)             | MAILBOX interlock register 127                 |
| 0x02A0             | [UART_LP_REQ_SCLK](#mb_jump48)       | UART SLCK Low Power Status Register            |
| 0x02A4             | [UART_LP_REQ_PCLK](#mb_jump49)       | UART PLCK low-power status register            |
| 0x02A8             | [QOS_CTRL0](#mb_jump50)              | QOS control register 0                         |
| 0x02AC             | [QOS_CTRL1](#mb_jump51)              | QOS control register 1                         |
| 0x02B0             | [QOS_CTRL2](#mb_jump52)              | QOS control register 2                         |
| 0x02B4             | [QOS_CTRL3](#mb_jump53)              | QOS control register 3                         |
| 0x02B8             | [QOS_CTRL4](#mb_jump54)              | QOS control register 4                         |
| 0x02BC             | [NOC_WR_BUFFERABLE_CTRL](#mb_jump55) | Noc bufferable control register                |
| 0x02C0             | [DDR_URGENT_MASK](#mb_jump56)        | DDR configuration register 0                   |
| 0x02C4             | [DDR_BypassOutEnDAT](#mb_jump57)     | DDR configuration register 1                   |
| 0x02C8             | [DDR_BypassInDataDat](#mb_jump58)    | DDR configuration register 2                   |
| 0x02CC             | [DDR_BypassDat_H](#mb_jump59)        | DDR configuration register 3                   |
| 0x02D0             | [DDR_BypassOutEnAC](#mb_jump60)      | DDR configuration register 4                   |
| 0x02D4             | [DDR_BypassInDataAC](#mb_jump61)     | DDR configuration register 5                   |
| 0x02D8             | [DDR_BypassInDataAC](#mb_jump62)     | DDR configuration register 6                   |
| 0x02DC             | [MIPI_TX_BISTON](#mb_jump63)         |                  |
| 0x02E0             | [SSI_SLEEP](#mb_jump64)              | SSI Low Power Register                         |
| 0x02E4             | [PVDET_EN](#mb_jump65)               | PVDET enable register                          |
| 0x02E8             | [PVDET_OUT_DET](#mb_jump66)          | PVDET output detection register                |
| 0x02EC             | [OTP_HS_MSC_SEL](#mb_jump67)         |                  |
| 0x02F0             | [DDRC_SELFREF_TYPE](#mb_jump68)      |                  |
| 0x02F4             | [CODEC_AD2DA_LOOP](#mb_jump69)       |                  |
| 0x02F8             | [TIMER_EN](#mb_jump70)               |                  |

### 2.9.6 Mailbox Register Description

<span id = "mb_jump1">CPU2DSP_INT_EN0</span><br>
cpu0_sys2cpu1_sys interrupt enable register 0.
<br>Offset:0x0  Total Reset Value:0x0000_0000

| Bits  | Access | Name         | Description               | Reset |
|-------|--------|--------------|---------------------------|-------|
| 31:16 | RW       | intr_raw_en    | 1: enable 0:disable   | 0     |
| 15:2  | Reserved | Reserved       | Reserved              | -     |
| 1     | RW       | intr _soft_rst | Mutual interrupt global reset, clear all interrupt counts for CPU2DSP and DSP2CPU<br>1: Soft reset is valid 0: Reset is invalid | 0     |
| 0     | RW       | intr_en        | 1:enable 0:disable    | 0     |

<span id = "mb_jump2">CPU2DSP_INT_SET0</span><br>
cpu0_sys2cpu1_sys interrupt setting register 0.
<br>Offset:0x4  Total Reset Value:-

| Bits  | Access | Name         | Description               | Reset |
|-------|--------|--------------|---------------------------|-------|
| 31:0 | W      | intr set | Take the value range [0, 15].<br>The interrupt status register CPU2DSP_INT_STATUS corresponds to the interrupt count from intr_raw0 to intr_raw15, and the interrupt count is increased by 1 for each setting. | -     |

<span id = "mb_jump3">CPU2DSP_INT_CLEAR0</span><br>
cpu0_sys2cpu1_sys interrupt clear register 0.
<br>Offset:0x8  Total Reset Value:0x0000_0000

| Bits  | Access | Name         | Description               | Reset |
|-------|--------|--------------|---------------------------|-------|
| 31:0 | W      | intr set | Take the value range [0, 15].<br>The interrupt count of CPU2DSP_INT_STATUS corresponds to the interrupt count of intr_raw0 ~ intr_raw15, respectively, and the interrupt count is decremented by 1 for each setting. | -     |

<span id = "mb_jump4">CPU2DSP_INT_STATUS0</span><br>
cpu0_sys2cpu1_sys interrupt status register 0.
<br>Offset:0xc  Total Reset Value:0x0000_0000

| Bits  | Access | Name         | Description               | Reset |
|-------|--------|--------------|---------------------------|-------|
| 31:30 | R      | intr_raw[15] | When writing 15 to 16'h4, the interrupt count adds 1; when writing 15 to 16'h8, the interrupt count decreases 1; when cpu2dsp_intr_soft_rst, the interrupt count clears 0  | 0     |
| 29:28 | R      | intr_raw[14] | When writing 14 to 16'h4, the interrupt count is added by 1; when writing 14 to 16'h8, the interrupt count is subtracted by 1; when cpu2dsp_intr                           | 0     |
| 27:26 | R      | intr_raw[13] | When writing 13 to 16'h4, the interrupt count is added 1; when writing 13 to 16'h8, the interrupt count is subtracted 1; when cpu2dsp_intr                                 | 0     |
| 25:24 | R      | intr_raw[12] | When writing 12 to 16'h4, the interrupt count is added 1; when writing 12 to 16'h8, the interrupt count is subtracted 1; when cpu2dsp_intr                                 | 0     |
| 23:22 | R      | intr_raw[11] | When writing 11 to 16'h4, the interrupt count is added 1; when writing 11 to 16'h8, the interrupt count is subtracted 1; when cpu2dsp_intr                                 | 0     |
| 21:20 | R      | intr_raw[10] | When writing 10 to 16'h4, the interrupt count is added 1; when writing 10 to 16'h8, the interrupt count is subtracted 1; when cpu2dsp_intr                                 | 0     |
| 19:18 | R      | intr_raw[9]  | When writing 9 to 16'h4, the interrupt count is added 1; when writing 9 to 16'h8, the interrupt count is subtracted 1; when cpu2dsp_intr     | 0     |
| 17:16 | R      | intr_raw[8]  | When writing 8 to 16'h4, the interrupt count is added 1; when writing 8 to 16'h8, the interrupt count is subtracted 1; when cpu2dsp_intr     | 0     |
| 15:14 | R      | intr_raw[7]  | When writing 7 to 16'h4, the interrupt count is added 1; when writing 7 to 16'h8, the interrupt count is subtracted 1; when cpu2dsp_intr     | 0     |
| 13:12 | R      | intr_raw[6]  | When writing 6 to 16'h4, the interrupt count is added 1; when writing 6 to 16'h8, the interrupt count is subtracted 1; when cpu2dsp_intr     | 0     |
| 11:10 | R      | intr_raw[5]  | When writing 5 to 16'h4, the interrupt count is added 1; when writing 5 to 16'h8, the interrupt count is subtracted 1; when cpu2dsp_intr     | 0     |
| 9:8   | R      | intr_raw[4]  | When writing 4 to 16'h4, the interrupt count is added 1; when writing 4 to 16'h8, the interrupt count is subtracted 1; when cpu2dsp_intr     | 0     |
| 7:6   | R      | intr_raw[3]  | When writing 3 to 16'h4, the interrupt count is added 1; when writing 3 to 16'h8, the interrupt count is subtracted 1; when cpu2dsp_intr     | 0     |
| 5:4   | R      | intr_raw[2]  | When writing 2 to 16'h4, the interrupt count is added 1; when writing 2 to 16'h8, the interrupt count is subtracted 1; when cpu2dsp_intr     | 0     |
| 3:2   | R      | intr_raw[1]  | When writing 1 to 16'h4, the interrupt count is added 1; when writing 1 to 16'h8, the interrupt count is subtracted 1; when cpu2dsp_intr     | 0     |
| 1:0   | R      | intr_raw[0]  | When writing 0 to 16'h4, the interrupt count is added 1; when writing 0 to 16'h8, the interrupt count is subtracted 1; when cpu2dsp_intr     | 0     |

<span id = "mb_jump5">CPU2DSP_INT_ERR0</span><br>
cpu0_sys2cpu1_sys interrupt error register 0.
<br>Offset:0x10  Total Reset Value:0x0000_0000

| Bits | Access | Name                   | Description        | Reset |
|------|--------|------------------------|--------------------|-------|
| 31   | R      | intr_raw_overflow[15]  | When 15 is written to 16'h4, the corresponding interrupt count is 3 and an overflow error occurs      | 0     |
| 30   | R      | intr_raw_overflow[14]  | When 14 is written to 16'h4, the corresponding interrupt count is 3 and an overflow error occurs      | 0     |
| 29   | R      | intr_raw_overflow[13]  | When 13 is written to 16'h4, the corresponding interrupt count is 3 and an overflow error occurs      | 0     |
| 28   | R      | intr_raw_overflow[12]  | When 12 is written to 16'h4, the corresponding interrupt count is 3 and an overflow error occurs      | 0     |
| 27   | R      | intr_raw_overflow[11]  | When writing 11 to 16'h4, the corresponding interrupt count is 3 and an overflow error occurs         | 0     |
| 26   | R      | intr_raw_overflow[10]  | When 10 is written to 16'h4, the corresponding interrupt count is 3 and an overflow error occurs      | 0     |
| 25   | R      | intr_raw_overflow[9]   | When 9 is written to 16'h4, the corresponding interrupt count is 3 and an overflow error occurs       | 0     |
| 24   | R      | intr_raw_overflow[8]   | When writing 8 to 16'h4, the corresponding interrupt count is 3 and an overflow error occurs          | 0     |
| 23   | R      | intr_raw_overflow[7]   | When 7 is written to 16'h4, the corresponding interrupt count is 3 and an overflow error occurs       | 0     |
| 22   | R      | intr_raw_overflow[6]   | When writing 6 to 16'h4, the corresponding interrupt count is 3 and an overflow error occurs          | 0     |
| 21   | R      | intr_raw_overflow[5]   | When writing 5 to 16'h4, the corresponding interrupt count is 3 and an overflow error occurs          | 0     |
| 20   | R      | intr_raw_overflow[4]   | When writing 4 to 16'h4, the corresponding interrupt count is 3 and an overflow error occurs          | 0     |
| 19   | R      | intr_raw_overflow[3]   | When writing 3 to 16'h4, the corresponding interrupt count is 3 and an overflow error occurs          | 0     |
| 18   | R      | intr_raw_overflow[2]   | When writing 2 to 16'h4, the corresponding interrupt count is 3 and an overflow error occurs          | 0     |
| 17   | R      | intr_raw_overflow[1]   | When writing 1 to 16'h4, the corresponding interrupt count is 3 and an overflow error occurs          | 0     |
| 16   | R      | intr_raw_overflow[0]   | When writing 0 to 16'h4, the corresponding interrupt count is 3 and an overflow error occurs          | 0     |
| 15   | R      | intr_raw_underflow[15] | When 15 is written to 16'h8, the corresponding interrupt count is 0 and a lower overflow error occurs | 0     |
| 14   | R      | intr_raw_underflow[14] | When 14 is written to 16'h8, the corresponding interrupt count is 0 and a lower overflow error occurs | 0     |
| 13   | R      | intr_raw_underflow[13] | When 13 is written to 16'h8, the corresponding interrupt count is 0 and a lower overflow error occurs | 0     |
| 12   | R      | intr_raw_underflow[12] | When 12 is written to 16'h8, the corresponding interrupt count is 0 and a lower overflow error occurs | 0     |
| 11   | R      | intr_raw_underflow[11] | When writing 11 to 16'h8, the corresponding interrupt count is 0 and a lower overflow error occurs    | 0     |
| 10   | R      | intr_raw_underflow[10] | When 10 is written to 16'h8, the corresponding interrupt count is 0 and a lower overflow error occurs | 0     |
| 9    | R      | intr_raw_underflow[9]  | When writing 9 to 16'h8, the corresponding interrupt count is 0 and a lower overflow error occurs     | 0     |
| 8    | R      | intr_raw_underflow[8]  | When writing 8 to 16'h8, the corresponding interrupt count is 0 and a lower overflow error occurs     | 0     |
| 7    | R      | intr_raw_underflow[7]  | When writing 7 to 16'h8, the corresponding interrupt count is 0 and a lower overflow error occurs     | 0     |
| 6    | R      | intr_raw_underflow[6]  | When writing 6 to 16'h8, the corresponding interrupt count is 0 and a lower overflow error occurs     | 0     |
| 5    | R      | intr_raw_underflow[5]  | When writing 5 to 16'h8, the corresponding interrupt count is 0 and a lower overflow error occurs     | 0     |
| 4    | R      | intr_raw_underflow[4]  | When writing 4 to 16'h8, the corresponding interrupt count is 0 and a lower overflow error occurs     | 0     |
| 3    | R      | intr_raw_underflow[3]  | When writing 3 to 16'h8, the corresponding interrupt count is 0 and a lower overflow error occurs     | 0     |
| 2    | R      | intr_raw_underflow[2]  | When writing 2 to 16'h8, the corresponding interrupt count is 0 and a lower overflow error occurs     | 0     |
| 1    | R      | intr_raw_underflow[1]  | When writing 1 to 16'h8, the corresponding interrupt count is 0 and a lower overflow error occurs     | 0     |
| 0    | R      | intr_raw_underflow[0]  | When writing 0 to 16'h8, the corresponding interrupt count is 0 and a lower overflow error occurs     | 0     |

<span id = "mb_jump6">DSP2CPU_INT_EN0</span><br>
cpu1_sys2cpu0_sys interrupt enable register 0.
<br>Offset:0x14  Total Reset Value:0x0000_0000

| Bits  | Access   | Name        | Description         | Reset |
|-------|----------|-------------|---------------------|-------|
| 31:16 | RW       | intr_raw_en | 1: enable 0:disable | 0     |
| 15:1  | Reserved | Reserved    | Reserved            | -     |
| 0     | RW       | intr_en     | 1:enable 0:disable  | 0     |

<span id = "mb_jump7">DSP2CPU_INT_SET0</span><br>
cpu1_sys2cpu0_sys interrupt setting register 0.
<br>Offset:0x18  Total Reset Value:0x0000_0000

| Bits  | Access | Name         | Description          | Reset |
|-------|--------|--------------|----------------------|-------|
| 31:0 | W      | intr set | Take the value range [0, 15].<br>The interrupt count of intr_raw0 ~ intr_raw15 of DSP2CPU_INT_STATUS corresponds to the interrupt status register, and the interrupt count is increased by 1 for each setting. | -     |

<span id = "mb_jump8">DSP2CPU_INT_CLEAR0</span><br>
cpu1_sys2cpu0_sys interrupt clear register 0.
<br>Offset:0x1c  Total Reset Value:0x0000_0000

| Bits  | Access | Name         | Description          | Reset |
|-------|--------|--------------|----------------------|-------|
| 31:0 | W      | intr set | Take the value range [0, 15].<br>The interrupt count of intr_raw0 ~ intr_raw15 of DSP2CPU_INT_STATUS corresponds to the interrupt count of interrupt status register, and the interrupt count is decremented by 1 for each setting. | -     |

<span id = "mb_jump9">DSP2CPU_INT_STATUS0</span><br>
cpu1_sys2cpu0_sys interrupt status register 0.
<br>Offset:0x20  Total Reset Value:0x0000_0000

| Bits  | Access | Name         | Description          | Reset |
|-------|--------|--------------|----------------------|-------|
| 31:30 | R      | intr_raw[15] | When writing 15 to 16'h14, the interrupt count is added 1; when writing 15 to 16'h18, the interrupt count is subtracted 1; when cpu2dsp_intr_soft_rst, the interrupt count is cleared 0  | 0     |
| 29:28 | R      | intr_raw[14] | When writing 14 to 16'h14, the interrupt count is added 1; when writing 14 to 16'h18, the interrupt count is subtracted 1; when cpu2dsp_intr_soft_rst, the interrupt count is cleared 0  | 0     |
| 27:26 | R      | intr_raw[13] | When writing 13 to 16'h14, the interrupt count is added 1; when writing 13 to 16'h18, the interrupt count is subtracted 1; when cpu2dsp_intr_soft_rst, the interrupt count is cleared 0  | 0     |
| 25:24 | R      | intr_raw[12] | When writing 12 to 16'h14, the interrupt count is added 1; when writing 12 to 16'h18, the interrupt count is subtracted 1; when cpu2dsp_intr_soft_rst, the interrupt count is cleared 0  | 0     |
| 23:22 | R      | intr_raw[11] | When writing 11 to 16'h14, the interrupt count is added 1; when writing 11 to 16'h18, the interrupt count is subtracted 1; when cpu2dsp_intr_soft_rst, the interrupt count is cleared 0  | 0     |
| 21:20 | R      | intr_raw[10] | When writing 10 to 16'h14, the interrupt count is added 1; when writing 10 to 16'h18, the interrupt count is subtracted 1; when cpu2dsp_intr_soft_rst, the interrupt count is cleared 0  | 0     |
| 19:18 | R      | intr_raw[9]  | When writing 9 to 16'h14, the interrupt count is added 1; when writing 9 to 16'h18, the interrupt count is subtracted 1; when cpu2dsp_intr_soft_rst, the interrupt count is cleared 0    | 0     |
| 17:16 | R      | intr_raw[8]  | When writing 8 to 16'h14, the interrupt count is added 1; when writing 8 to 16'h18, the interrupt count is subtracted 1; when cpu2dsp_intr_soft_rst, the interrupt count is cleared 0    | 0     |
| 15:14 | R      | intr_raw[7]  | When writing 7 to 16'h14, the interrupt count is added 1; when writing 7 to 16'h18, the interrupt count is subtracted 1; when cpu2dsp_intr_soft_rst, the interrupt count is cleared 0    | 0     |
| 13:12 | R      | intr_raw[6]  | When writing 6 to 16'h14, the interrupt count is added 1; when writing 6 to 16'h18, the interrupt count is subtracted 1; when cpu2dsp_intr_soft_rst, the interrupt count is cleared 0    | 0     |
| 11:10 | R      | intr_raw[5]  | When writing 5 to 16'h14, the interrupt count is added 1; when writing 5 to 16'h18, the interrupt count is subtracted 1; when cpu2dsp_intr_soft_rst, the interrupt count is cleared 0    | 0     |
| 9:8   | R      | intr_raw[4]  | When writing 4 to 16'h14, the interrupt count is added 1; when writing 4 to 16'h18, the interrupt count is subtracted 1; when cpu2dsp_intr_soft_rst, the interrupt count is cleared 0    | 0     |
| 7:6   | R      | intr_raw[3]  | When writing 3 to 16'h14, the interrupt count is added 1; when writing 3 to 16'h18, the interrupt count is subtracted 1; when cpu2dsp_intr_soft_rst, the interrupt count is cleared 0    | 0     |
| 5:4   | R      | intr_raw[2]  | When writing 2 to 16'h14, the interrupt count is added 1; when writing 2 to 16'h18, the interrupt count is subtracted 1; when cpu2dsp_intr_soft_rst, the interrupt count is cleared 0    | 0     |
| 3:2   | R      | intr_raw[1]  | When writing 1 to 16'h14, the interrupt count is added 1; when writing 1 to 16'h18, the interrupt count is subtracted 1; when cpu2dsp_intr_soft_rst, the interrupt count is cleared 0    | 0     |
| 1:0   | R      | intr_raw[0]  | When writing 0 to 16'h14, the interrupt count is added 1; when writing 0 to 16'h18, the interrupt count is subtracted 1; when cpu2dsp_intr_soft_rst, the interrupt count is cleared 0    | 0     |

<span id = "mb_jump10">DSP2CPU_INT_ERR0</span><br>
cpu1_sys2cpu0_sys interrupt error register 0.
<br>Offset:0x24  Total Reset Value:0x0000_0000

| Bits | Access | Name                   | Description         | Reset |
|------|--------|------------------------|---------------------|-------|
| 31   | R      | intr_raw_overflow[15]  | When 15 is written to 16'h14, the corresponding interrupt count is 3 and an overflow error occurs      | 0     |
| 30   | R      | intr_raw_overflow[14]  | When writing 14 to 16'h14, the corresponding interrupt count is 3 and an overflow error occurs         | 0     |
| 29   | R      | intr_raw_overflow[13]  | When 13 is written to 16'h14, the corresponding interrupt count is 3 and an overflow error occurs      | 0     |
| 28   | R      | intr_raw_overflow[12]  | When 12 is written to 16'h14, the corresponding interrupt count is 3 and an overflow error occurs      | 0     |
| 27   | R      | intr_raw_overflow[11]  | When writing 11 to 16'h14, the corresponding interrupt count is 3 and an overflow error occurs         | 0     |
| 26   | R      | intr_raw_overflow[10]  | When writing 10 to 16'h14, the corresponding interrupt count is 3 and an overflow error occurs         | 0     |
| 25   | R      | intr_raw_overflow[9]   | When writing 9 to 16'h14, the corresponding interrupt count is 3 and an overflow error occurs          | 0     |
| 24   | R      | intr_raw_overflow[8]   | When writing 8 to 16'h14, the corresponding interrupt count is 3 and an overflow error occurs          | 0     |
| 23   | R      | intr_raw_overflow[7]   | When writing 7 to 16'h14, the corresponding interrupt count is 3 and an overflow error occurs          | 0     |
| 22   | R      | intr_raw_overflow[6]   | When writing 6 to 16'h14, the corresponding interrupt count is 3 and an overflow error occurs          | 0     |
| 21   | R      | intr_raw_overflow[5]   | When writing 5 to 16'h14, the corresponding interrupt count is 3 and an overflow error occurs          | 0     |
| 20   | R      | intr_raw_overflow[4]   | When writing 4 to 16'h14, the corresponding interrupt count is 3 and an overflow error occurs          | 0     |
| 19   | R      | intr_raw_overflow[3]   | When writing 3 to 16'h14, the corresponding interrupt count is 3 and an overflow error occurs          | 0     |
| 18   | R      | intr_raw_overflow[2]   | When writing 2 to 16'h14, the corresponding interrupt count is 3 and an overflow error occurs          | 0     |
| 17   | R      | intr_raw_overflow[1]   | When writing 1 to 16'h14, the corresponding interrupt count is 3 and an overflow error occurs          | 0     |
| 16   | R      | intr_raw_overflow[0]   | When writing 0 to 16'h14, the corresponding interrupt count is 3 and an overflow error occurs          | 0     |
| 15   | R      | intr_raw_underflow[15] | When 15 is written to 16'h18, the corresponding interrupt count is 0 and a lower overflow error occurs | 0     |
| 14   | R      | intr_raw_underflow[14] | When 14 is written to 16'h18, the corresponding interrupt count is 0 and a lower overflow error occurs | 0     |
| 13   | R      | intr_raw_underflow[13] | When 13 is written to 16'h18, the corresponding interrupt count is 0 and a lower overflow error occurs | 0     |
| 12   | R      | intr_raw_underflow[12] | When 12 is written to 16'h18, the corresponding interrupt count is 0 and a lower overflow error occurs | 0     |
| 11   | R      | intr_raw_underflow[11] | When writing 11 to 16'h18, the corresponding interrupt count is 0 and a lower overflow error occurs    | 0     |
| 10   | R      | intr_raw_underflow[10] | When 10 is written to 16'h18, the corresponding interrupt count is 0 and a lower overflow error occurs | 0     |
| 9    | R      | intr_raw_underflow[9]  | When writing 9 to 16'h18, the corresponding interrupt count is 0 and a lower overflow error occurs     | 0     |
| 8    | R      | intr_raw_underflow[8]  | When writing 8 to 16'h18, the corresponding interrupt count is 0 and a lower overflow error occurs     | 0     |
| 7    | R      | intr_raw_underflow[7]  | When writing 7 to 16'h18, the corresponding interrupt count is 0 and a lower overflow error occurs     | 0     |
| 6    | R      | intr_raw_underflow[6]  | When writing 6 to 16'h18, the corresponding interrupt count is 0 and a lower overflow error occurs     | 0     |
| 5    | R      | intr_raw_underflow[5]  | When writing 5 to 16'h18, the corresponding interrupt count is 0 and a lower overflow error occurs     | 0     |
| 4    | R      | intr_raw_underflow[4]  | When writing 4 to 16'h18, the corresponding interrupt count is 0 and a lower overflow error occurs     | 0     |
| 3    | R      | intr_raw_underflow[3]  | When writing 3 to 16'h18, the corresponding interrupt count is 0 and a lower overflow error occurs     | 0     |
| 2    | R      | intr_raw_underflow[2]  | When writing 2 to 16'h18, the corresponding interrupt count is 0 and a lower overflow error occurs     | 0     |
| 1    | R      | intr_raw_underflow[1]  | When writing 1 to 16'h18, the corresponding interrupt count is 0 and a lower overflow error occurs     | 0     |
| 0    | R      | intr_raw_underflow[0]  | When writing 0 to 16'h18, the corresponding interrupt count is 0 and a lower overflow error occurs     | 0     |

<span id = "mb_jump11">CPU2DSP_INT_EN1</span><br>
cpu0_sys2cpu1_sys interrupt enable register 1.
<br>Offset:0x28  Total Reset Value:0x0000_0000
The detailed description is the same as Group 0 registers.

<span id = "mb_jump12">CPU2DSP_INT_SET1</span><br>
cpu0_sys2cpu1_sys interrupt setting register 1.
<br>Offset:0x2c  Total Reset Value:0x0000_0000
The detailed description is the same as Group 0 registers.

<span id = "mb_jump13">CPU2DSP_INT_CLEAR1</span><br>
cpu0_sys2cpu1_sys interrupt clear register 1.
<br>Offset:0x30  Total Reset Value:0x0000_0000
The detailed description is the same as Group 0 registers.

<span id = "mb_jump14">CPU2DSP_INT_STATUS1</span><br>
cpu0_sys2cpu1_sys interrupt status register 1.
<br>Offset:0x34  Total Reset Value:0x0000_0000
The detailed description is the same as Group 0 registers.

<span id = "mb_jump15">CPU2DSP_INT_ERR1</span><br>
cpu0_sys2cpu1_sys interrupt error register 1.
<br>Offset:0x38  Total Reset Value:0x0000_0000
The detailed description is the same as Group 0 registers.

<span id = "mb_jump16">DSP2CPU_INT_EN1</span><br>
cpu1_sys2cpu0_sys interrupt enable register 1.
<br>Offset:0x3c  Total Reset Value:0x0000_0000
The detailed description is the same as Group 0 registers.

<span id = "mb_jump17">DSP2CPU_INT_SET1</span><br>
cpu1_sys2cpu0_sys interrupt setting register 1.
<br>Offset:0x40  Total Reset Value:0x0000_0000
The detailed description is the same as Group 0 registers.

<span id = "mb_jump18">DSP2CPU_INT_CLEAR1</span><br>
cpu1_sys2cpu0_sys interrupt clear register 1.
<br>Offset:0x44  Total Reset Value:0x0000_0000
The detailed description is the same as Group 0 registers.

<span id = "mb_jump19">DSP2CPU_INT_STATUS1</span><br>
cpu1_sys2cpu0_sys interrupt status register 1.
<br>Offset:0x48  Total Reset Value:0x0000_0000
The detailed description is the same as Group 0 registers.

<span id = "mb_jump20">DSP2CPU_INT_ERR1</span><br>
cpu1_sys2cpu0_sys interrupt error register 1.
<br>Offset:0x4c  Total Reset Value:0x0000_0000
The detailed description is the same as Group 0 registers.

<span id = "mb_jump21">CPU2DSP_INT_EN2</span><br>
cpu0_sys2cpu1_sys interrupt enable register 2.
<br>Offset:0x50  Total Reset Value:0x0000_0000
The detailed description is the same as Group 0 registers.

<span id = "mb_jump22">CPU2DSP_INT_SET2</span><br>
cpu0_sys2cpu1_sys interrupt setting register 2.
<br>Offset:0x54  Total Reset Value:0x0000_0000
The detailed description is the same as Group 0 registers.

<span id = "mb_jump23">CPU2DSP_INT_CLEAR2</span><br>
cpu0_sys2cpu1_sys interrupt clear register 2.
<br>Offset:0x58  Total Reset Value:0x0000_0000
The detailed description is the same as Group 0 registers.

<span id = "mb_jump24">CPU2DSP_INT_STATUS2</span><br>
cpu0_sys2cpu1_sys interrupt status register 2.
<br>Offset:0x5c  Total Reset Value:0x0000_0000
The detailed description is the same as Group 0 registers.

<span id = "mb_jump25">CPU2DSP_INT_ERR2</span><br>
cpu0_sys2cpu1_sys interrupt error register 2.
<br>Offset:0x60  Total Reset Value:0x0000_0000
The detailed description is the same as Group 0 registers.

<span id = "mb_jump26">DSP2CPU_INT_EN2</span><br>
cpu1_sys2cpu0_sys interrupt enable register 2.
<br>Offset:0x64  Total Reset Value:0x0000_0000
The detailed description is the same as Group 0 registers.

<span id = "mb_jump27">DSP2CPU_INT_SET2</span><br>
cpu1_sys2cpu0_sys interrupt setting register 2.
<br>Offset:0x68  Total Reset Value:0x0000_0000
The detailed description is the same as Group 0 registers.

<span id = "mb_jump28">DSP2CPU_INT_CLEAR2</span><br>
cpu1_sys2cpu0_sys interrupt clear register 2.
<br>Offset:0x6c  Total Reset Value:0x0000_0000
The detailed description is the same as Group 0 registers.

<span id = "mb_jump29">DSP2CPU_INT_STATUS2</span><br>
cpu1_sys2cpu0_sys interrupt status register 2.
<br>Offset:0x70  Total Reset Value:0x0000_0000
The detailed description is the same as Group 0 registers.

<span id = "mb_jump30">DSP2CPU_INT_ERR2</span><br>
cpu1_sys2cpu0_sys interrupt error register 2.
<br>Offset:0x74  Total Reset Value:0x0000_0000
The detailed description is the same as Group 0 registers.

<span id = "mb_jump31">CPU2DSP_INT_EN3</span><br>
cpu0_sys2cpu1_sys interrupt enable register 3.
<br>Offset:0x78  Total Reset Value:0x0000_0000
The detailed description is the same as Group 0 registers.

<span id = "mb_jump32">CPU2DSP_INT_SET3</span><br>
cpu0_sys2cpu1_sys interrupt setting register 3.
<br>Offset:0x7c  Total Reset Value:0x0000_0000
The detailed description is the same as Group 0 registers.

<span id = "mb_jump33">CPU2DSP_INT_CLEAR3</span><br>
cpu0_sys2cpu1_sys interrupt clear register 3.
<br>Offset:0x80  Total Reset Value:0x0000_0000
The detailed description is the same as Group 0 registers.

<span id = "mb_jump34">CPU2DSP_INT_STATUS3</span><br>
cpu0_sys2cpu1_sys interrupt status register 3.
<br>Offset:0x84  Total Reset Value:0x0000_0000
The detailed description is the same as Group 0 registers.

<span id = "mb_jump35">CPU2DSP_INT_ERR3</span><br>
cpu0_sys2cpu1_sys interrupt error register 3.
<br>Offset:0x88  Total Reset Value:0x0000_0000
The detailed description is the same as Group 0 registers.

<span id = "mb_jump36">DSP2CPU_INT_EN3</span><br>
cpu1_sys2cpu0_sys interrupt enable register 3.
<br>Offset:0x8c  Total Reset Value:0x0000_0000
The detailed description is the same as Group 0 registers.

<span id = "mb_jump37">DSP2CPU_INT_SET3</span><br>
cpu1_sys2cpu0_sys interrupt setting register 3.
<br>Offset:0x90  Total Reset Value:0x0000_0000
The detailed description is the same as Group 0 registers.

<span id = "mb_jump38">DSP2CPU_INT_CLEAR3</span><br>
cpu1_sys2cpu0_sys interrupt clear register 3.
<br>Offset:0x94  Total Reset Value:0x0000_0000
The detailed description is the same as Group 0 registers.

<span id = "mb_jump39">DSP2CPU_INT_STATUS3</span><br>
cpu1_sys2cpu0_sys interrupt status register 3.
<br>Offset:0x98  Total Reset Value:0x0000_0000
The detailed description is the same as Group 0 registers.

<span id = "mb_jump40">DSP2CPU_INT_ERR3</span><br>
cpu1_sys2cpu0_sys interrupt error register 3.
<br>Offset:0x9c  Total Reset Value:0x0000_0000
The detailed description is the same as Group 0 registers.

<span id = "mb_jump41">MAILBOX0</span><br>
MAILBOX interlock register 0.
<br>Offset:0xa0  Total Reset Value:0x0000_0000

| Bits | Access | Name | Description                | Reset |
|------|--------|------|----------------------------|-------|
| 31:1 | -      | -    | Reserved                   | -     |
| 0    | RW     | Lock | 1: locked<br>0: not locked | 0     |

<span id = "mb_jump42">MAILBOX1</span><br>
MAILBOX interlock register 1.
<br>Offset:0xa4  Total Reset Value:0x0000_0000

| Bits | Access | Name | Description                | Reset |
|------|--------|------|----------------------------|-------|
| 31:1 | -      | -    | Reserved                   | -     |
| 0    | RW     | Lock | 1: locked<br>0: not locked | 0     |

<span id = "mb_jump43">MAILBOX2</span><br>
MAILBOX interlock register 2.
<br>Offset:0xa8  Total Reset Value:0x0000_0000

| Bits | Access | Name | Description                | Reset |
|------|--------|------|----------------------------|-------|
| 31:1 | -      | -    | Reserved                   | -     |
| 0    | RW     | Lock | 1: locked<br>0: not locked | 0     |

<span id = "mb_jump44">MAILBOX3</span><br>
MAILBOX interlock register 3.
<br>Offset:0xac  Total Reset Value:0x0000_0000

| Bits | Access | Name | Description                | Reset |
|------|--------|------|----------------------------|-------|
| 31:1 | -      | -    | Reserved                   | -     |
| 0    | RW     | Lock | 1: locked<br>0: not locked | 0     |

<span id = "mb_jump45">MAILBOX4~MAILBOX126</span><br>
MAILBOX interlock register 4~126.
<br>Offset:0xb0~0x298  Total Reset Value:0x0000_0000

| Bits | Access | Name | Description                | Reset |
|------|--------|------|----------------------------|-------|
| 31:1 | -      | -    | Reserved                   | -     |
| 0    | RW     | Lock | 1: locked<br>0: not locked | 0     |

<span id = "mb_jump47">MAILBOX127</span><br>
MAILBOX interlock register 127.
<br>Offset:0x29c  Total Reset Value:0x0000_0000

| Bits | Access | Name | Description                | Reset |
|------|--------|------|----------------------------|-------|
| 31:1 | -      | -    | Reserved                   | -     |
| 0    | RW     | Lock | 1: locked<br>0: not locked | 0     |

<span id = "mb_jump48">UART_LP_REQ_SCLK</span><br>
UART SLCK low-power status register.
<br>Offset:0x2a0  Total Reset Value:0x0000_0000

| Bits | Access | Name                      | Description                    | Reset |
|------|--------|---------------------------|--------------------------------|-------|
| 31:5 | -      | -                         | Reserved                       | -     |
| 4    | R      | UART4 sclk low power req  | The sclk domain clock gate signal indicates that the UART is inactive, so clocks may be gated to put the device in a low-power(lp) mode.<br>exists: CLK_GATE_EN == 1 && CLOCK_MODE == 2<br>1: active<br>0: non-active | 0     |
| 3    | R      | UART3 sclk low power req  | The sclk domain clock gate signal indicates that the UART is inactive, so clocks may be gated to put the device in a low-power(lp) mode.<br>exists: CLK_GATE_EN == 1 && CLOCK_MODE == 2<br>1: active<br>0: non-active | 0     |
| 2    | R      | UART 2 sclk low power req | The sclk domain clock gate signal indicates that the UART is inactive, so clocks may be gated to put the device in a low-power(lp) mode.<br>exists: CLK_GATE_EN == 1 && CLOCK_MODE == 2<br>1: active<br>0: non-active | 0     |
| 1    | R      | UART 1 sclk low power req | The sclk domain clock gate signal indicates that the UART is inactive, so clocks may be gated to put the device in a low-power(lp) mode.<br>exists: CLK_GATE_EN == 1 && CLOCK_MODE == 2<br>1: active<br>0: non-active | 0     |
| 0    | R      | UART 0 sclk low power req | The sclk domain clock gate signal indicates that the UART is inactive, so clocks may be gated to put the device in a low-power(lp) mode.<br>exists: CLK_GATE_EN == 1 && CLOCK_MODE == 2<br>1: active<br>0: non-active | 0     |

<span id = "mb_jump49">UART_LP_REQ_PCLK</span><br>
UART PLCK low-power status register.
<br>Offset:0x2a4  Total Reset Value:0x0000_0000

| Bits | Access | Name                      | Description                    | Reset |
|------|--------|---------------------------|--------------------------------|-------|
| 31:5 | -      | -                         | Reserved                       | -     |
| 4    | R      | UART 4 pclk low power req | The pclk domain clock gate signal indicates that the UART is inactive, so clocks may be gated to put the device in a low-power(lp) mode.<br>exists: CLK_GATE_EN == 1<br>1: active<br>0: non-active | 0     |
| 3    | R      | UART 3 pclk low power req | The pclk domain clock gate signal indicates that the UART is inactive, so clocks may be gated to put the device in a low-power(lp) mode.<br>exists: CLK_GATE_EN == 1<br>1: active<br>0: non-active | 0     |
| 2    | R      | UART 2 pclk low power req | The pclk domain clock gate signal indicates that the UART is inactive, so clocks may be gated to put the device in a low-power(lp) mode.<br>exists: CLK_GATE_EN == 1<br>1: active<br>0: non-active | 0     |
| 1    | R      | UART 1 pclk low power req | The pclk domain clock gate signal indicates that the UART is inactive, so clocks may be gated to put the device in a low-power(lp) mode.<br>exists: CLK_GATE_EN == 1<br>1: active<br>0: non-active | 0     |
| 0    | R      | UART 0 pclk low power req | The pclk domain clock gate signal indicates that the UART is inactive, so clocks may be gated to put the device in a low-power(lp) mode.<br>exists: CLK_GATE_EN == 1<br>1: active<br>0: non-active | 0     |

<span id = "mb_jump50">QOS_CTRL0</span><br>
QOS control register 0.
<br>Offset:0x2a8  Total Reset Value:0x0000_0000

| Bits  | Access | Name               | Description                                                      | Reset |
|-------|--------|--------------------|------------------------------------------------------------------|-------|
| 31:28 | RW     | Cpu1 axi read QoS  | QoS level, range from 0 to 7<br>0: minimum QoS<br>7: maximum QoS | 0     |
| 27:24 | RW     | Cpu1axi write QoS  | QoS level, range from 0 to 7<br>0: minimum QoS<br>7: maximum QoS | 0     |
| 23:20 | RW     | Cpu0 axi read QoS  | QoS level, range from 0 to 7<br>0: minimum QoS<br>7: maximum QoS | 0     |
| 19:16 | RW     | cpu0 axi write QoS | QoS level, range from 0 to 7<br>0: minimum QoS<br>7: maximum QoS | 0     |
| 15:12 | RW     | Ai axi1 read QoS   | QoS level, range from 0 to 7<br>0: minimum QoS<br>7: maximum QoS | 0     |
| 11:8  | RW     | Ai axi1 write QoS  | QoS level, range from 0 to 7<br>0: minimum QoS<br>7: maximum QoS | 0     |
| 7:4   | RW     | Ai axi0 read QoS   | QoS level, range from 0 to 7<br>0: minimum QoS<br>7: maximum QoS | 0     |
| 3:0   | RW     | Ai axi0 write QoS  | QoS level, range from 0 to 7<br>0: minimum QoS<br>7: maximum QoS | 0     |

<span id = "mb_jump51">QOS_CTRL1</span><br>
QOS control register 1.
<br>Offset:0x2ac  Total Reset Value:0x0000_0000

| Bits  | Access | Name              | Description                                                      | Reset |
|-------|--------|-------------------|------------------------------------------------------------------|-------|
| 31:28 | RW     | Hi sd read QoS    | QoS level, range from 0 to 7<br>0: minimum QoS<br>7: maximum QoS | 0     |
| 27:24 | RW     | Hi sd write QoS   | QoS level, range from 0 to 7<br>0: minimum QoS<br>7: maximum QoS | 0     |
| 23:20 | RW     | g2p5d read QoS    | QoS level, range from 0 to 7<br>0: minimum QoS<br>7: maximum QoS | 0     |
| 19:16 | RW     | g2p5d write QoS   | QoS level, range from 0 to 7<br>0: minimum QoS<br>7: maximum QoS | 0     |
| 15:12 | RW     | dpu read QoS      | QoS level, range from 0 to 7<br>0: minimum QoS<br>7: maximum QoS | 0     |
| 11:8  | RW     | dpu write QoS     | QoS level, range from 0 to 7<br>0: minimum QoS<br>7: maximum QoS | 0     |
| 7:4   | RW     | display read QoS  | QoS level, range from 0 to 7<br>0: minimum QoS<br>7: maximum QoS | 0     |
| 3:0   | RW     | display write QoS | QoS level, range from 0 to 7<br>0: minimum QoS<br>7: maximum QoS | 0     |

<span id = "mb_jump52">QOS_CTRL2</span><br>
QOS control register 2.
<br>Offset:0x2b0  Total Reset Value:0x0000_0000

| Bits  | Access | Name                | Description                                                      | Reset |
|-------|--------|---------------------|------------------------------------------------------------------|-------|
| 31:28 | RW     | Isp_3dnr read QoS   | QoS level, range from 0 to 7<br>0: minimum QoS<br>7: maximum QoS | 0     |
| 27:24 | RW     | isp_3dnr write QoS  | QoS level, range from 0 to 7<br>0: minimum QoS<br>7: maximum QoS | 0     |
| 23:20 | -      | -                   | -           | -     |
| 19:16 | RW     | Hi usb write QoS    | QoS level, range from 0 to 7<br>0: minimum QoS<br>7: maximum QoS | 0     |
| 15:12 | RW     | Hi Ssi1_2 read QoS  | QoS level, range from 0 to 7<br>0: minimum QoS<br>7: maximum QoS | 0     |
| 11:8  | RW     | Hi Ssi1_2 write QoS | QoS level, range from 0 to 7<br>0: minimum QoS<br>7: maximum QoS | 0     |
| 7:4   | RW     | Hi ssi0 read QoS    | QoS level, range from 0 to 7<br>0: minimum QoS<br>7: maximum QoS | 0     |
| 3:0   | RW     | Hi ssi0 write QoS   | QoS level, range from 0 to 7<br>0: minimum QoS<br>7: maximum QoS | 0     |

<span id = "mb_jump53">QOS_CTRL3</span><br>
QOS control register 3.
<br>Offset:0x2b4  Total Reset Value:0x0000_0000

| Bits  | Access | Name                 | Description                                                      | Reset |
|-------|--------|----------------------|------------------------------------------------------------------|-------|
| 31:28 | RW     | Isp_scal read QoS    | QoS level, range from 0 to 7<br>0: minimum QoS<br>7: maximum QoS | 0     |
| 27:24 | RW     | Isp_scal write QoS   | QoS level, range from 0 to 7<br>0: minimum QoS<br>7: maximum QoS | 0     |
| 23:20 | RW     | Isp_mp_mcm read QoS  | QoS level, range from 0 to 7<br>0: minimum QoS<br>7: maximum QoS | 0     |
| 19:16 | RW     | Isp_mp_mcm write QoS | QoS level, range from 0 to 7<br>0: minimum QoS<br>7: maximum QoS | 0     |
| 15:12 | RW     | Isp_hdr read QoS     | QoS level, range from 0 to 7<br>0: minimum QoS<br>7: maximum QoS | 0     |
| 11:8  | RW     | Isp_hdr write QoS    | QoS level, range from 0 to 7<br>0: minimum QoS<br>7: maximum QoS | 0     |
| 7:4   | RW     | Isp_dwe read QoS     | QoS level, range from 0 to 7<br>0: minimum QoS<br>7: maximum QoS | 0     |
| 3:0   | RW     | Isp_dwe write QoS    | QoS level, range from 0 to 7<br>0: minimum QoS<br>7: maximum QoS | 0     |

<span id = "mb_jump54">QOS_CTRL4</span><br>
QOS control register 4.
<br>Offset:0x2b8  Total Reset Value:0x0000_0000

| Bits  | Access | Name           | Description                                                      | Reset |
|-------|--------|----------------|------------------------------------------------------------------|-------|
| 31:28 | RW     | vpu read QoS   | QoS level, range from 0 to 7<br>0: minimum QoS<br>7: maximum QoS | 0     |
| 27:24 | RW     | vpu write QoS  | QoS level, range from 0 to 7<br>0: minimum QoS<br>7: maximum QoS | 0     |
| 23:20 | RW     | stor read QoS  | QoS level, range from 0 to 7<br>0: minimum QoS<br>7: maximum QoS | 0     |
| 19:16 | RW     | stor write QoS | QoS level, range from 0 to 7<br>0: minimum QoS<br>7: maximum QoS | 0     |
| 15:12 | -      | -              | -           | -     |
| 11:8  | -      | -              | -           | -     |
| 7:4   | RW     | sec read QoS   | QoS level, range from 0 to 7<br>0: minimum QoS<br>7: maximum QoS | 0     |
| 3:0   | RW     | sec write QoS  | QoS level, range from 0 to 7<br>0: minimum QoS<br>7: maximum QoS | 0     |

<span id = "mb_jump55">NOC_WR_BUFFERABLE_CTRL</span><br>
NOC Bufferable Control Register.
<br>Offset:0x2bc  Total Reset Value:0xffff_ffff

| Bits  | Access | Name                | Description                        | Reset |
|-------|--------|---------------------|------------------------------------|-------|
| 31:20 | -      |                     | Reserved                           | -     |
| 19    | RW     | Master19_bufferable | 1: Bufferable<br>0: Non-bufferable | 1     |
| 18    | RW     | Master18_bufferable | 1: Bufferable<br>0: Non-bufferable | 1     |
| 17    | RW     | Master17_bufferable | 1: Bufferable<br>0: Non-bufferable | 1     |
| 16    | RW     | Master16_bufferable | 1: Bufferable<br>0: Non-bufferable | 1     |
| 15    | RW     | Master15_bufferable | 1: Bufferable<br>0: Non-bufferable | 1     |
| 14    | RW     | Master14_bufferable | 1: Bufferable<br>0: Non-bufferable | 1     |
| 13    | RW     | Master13_bufferable | 1: Bufferable<br>0: Non-bufferable | 1     |
| 12    | RW     | Master12_bufferable | 1: Bufferable<br>0: Non-bufferable | 1     |
| 11    | RW     | Master11_bufferable | 1: Bufferable<br>0: Non-bufferable | 1     |
| 10    | RW     | Master10_bufferable | 1: Bufferable<br>0: Non-bufferable | 1     |
| 9     | RW     | Master9_bufferable  | 1: Bufferable<br>0: Non-bufferable | 1     |
| 8     | RW     | Master8_bufferable  | 1: Bufferable<br>0: Non-bufferable | 1     |
| 7     | RW     | Master7_bufferable  | 1: Bufferable<br>0: Non-bufferable | 1     |
| 6     | RW     | Master6_bufferable  | 1: Bufferable<br>0: Non-bufferable | 1     |
| 5     | RW     | Master5_bufferable  | 1: Bufferable<br>0: Non-bufferable | 1     |
| 4     | RW     | Master4_bufferable  | 1: Bufferable<br>0: Non-bufferable | 1     |
| 3     | RW     | Master3_bufferable  | 1: Bufferable<br>0: Non-bufferable | 1     |
| 2     | RW     | Master2_bufferable  | 1: Bufferable<br>0: Non-bufferable | 1     |
| 1     | RW     | Master1_bufferable  | 1: Bufferable<br>0: Non-bufferable | 1     |
| 0     | RW     | Master0_bufferable  | 1: Bufferable<br>0: Non-bufferable | 1     |

<span id = "mb_jump56">DDR_REG0</span><br>
DDR_URGENT_MASK.
<br>Offset:0x2c0  Total Reset Value:0x0000_0000

| Bits  | Access | Name        | Description  | Reset |
|-------|--------|-------------|--------------|-------|
| 31:30 | -      |             | Reserve      | -     |
| 29    | RW     | arurgentb_4 | 1: urgent transaction (use with caution, use with port_urgent_en enabled)<br>0: not urgent transaction. | 0     |
| 28    | RW     | awurgent_4  | 1: urgent transaction (use with caution, use with port_urgent_en enabled)<br>0: not urgent transaction. | 0     |
| 27    | -      |             | Reserve      | -     |
| 26    | RW     | arurgentb_3 | 1: urgent transaction (use with caution, use with port_urgent_en enabled)<br>0: not urgent transaction. | 0     |
| 25    | RW     | awurgent_3  | 1: urgent transaction (use with caution, use with port_urgent_en enabled)<br>0: not urgent transaction. | 0     |
| 24    | -      |             | Reserve      | -     |
| 23    | RW     | arurgentb_2 | 1: urgent transaction (use with caution, use with port_urgent_en enabled)<br>0: not urgent transaction. | 0     |
| 22    | RW     | awurgent_2  | 1: urgent transaction (use with caution, use with port_urgent_en enabled)<br>0: not urgent transaction. | 0     |
| 21    | -      |             | Reserve      | -     |
| 20    | RW     | arurgentb_1 | 1: urgent transaction (use with caution, use with port_urgent_en enabled)<br>0: not urgent transaction. | 0     |
| 19    | RW     | awurgent_1  | 1: urgent transaction (use with caution, use with port_urgent_en enabled)<br>0: not urgent transaction. | 0     |
| 18    | -      |             | Reserve      | -     |
| 17    | RW     | arurgentb_0 | 1: urgent transaction (use with caution, use with port_urgent_en enabled)<br>0: not urgent transaction. | 0     |
| 16    | RW     | awurgent_0  | 1: urgent transaction (use with caution, use with port_urgent_en enabled)<br>0: not urgent transaction. | 0     |
| 15    |        |             | Reserve      | -     |
| 14:5  | RW     | pa_rmask    | 1: mask corresponding port (read)<br>0: not mask   | 0     |
| 4:0   | RW     | pa_wmask    | 1: mask corresponding port (write)<br>0: not mask  | 0     |

<span id = "mb_jump57">DDR_BypassOutEnDAT</span><br>
DDR_BypassOutEnDAT.
<br>Offset:0x2c4  Total Reset Value:0x0000_0000

| Bits | Access | Name                 | Description                                       | Reset |
|------|--------|----------------------|---------------------------------------------------|-------|
| 31:0 | R/W    | BypassOutEnDAT[31:0] | Flyover signal (corresponding control BP_D[31:0]) | 0     |

<span id = "mb_jump58">DDR_BypassInDataDat</span><br>
DDR_BypassInDataDat.
<br>Offset:0x2c8  Total Reset Value:0x0000_0000

| Bits | Access | Name                  | Description                                          | Reset |
|------|--------|-----------------------|------------------------------------------------------|-------|
| 31:0 | R      | BypassInDataDAT[31:0] | Flyover signal (corresponding BP_D[31:0] for sample) | 0     |

<span id = "mb_jump59">DDR_BypassDat_H</span><br>
DDR_BypassDat_H.
<br>Offset:0x2cc  Total Reset Value:0x0000_0000

| Bits  | Access | Name                   | Description                                           | Reset |
|-------|--------|------------------------|-------------------------------------------------------|-------|
| 31:16 | R      | BypassInDataDAT[47:32] | Flyover signal (corresponding BP_D[47:32] for sample) | 0     |
| 15:0  | R/W    | BypassOutEnDAT[47:32]  | Flyover signal (corresponding control BP_D[47:32])    | 0     |

<span id = "mb_jump60">DDR_BypassOutEnAC</span><br>
DDR_BypassOutEnAC.
<br>Offset:0x2d0  Total Reset Value:0x0000_0000

| Bits | Access | Name                | Description                                       | Reset |
|------|--------|---------------------|---------------------------------------------------|-------|
| 31:0 | R/W    | BypassOutEnAC[31:0] | Flyover signal (corresponding control BP_A[31:0]) | 0     |

<span id = "mb_jump61">DDR_BypassInDataAC</span><br>
DDR_BypassInDataAC.
<br>Offset:0x2d4

| Bits | Access | Name                 | Description                                          | Reset |
|------|--------|----------------------|------------------------------------------------------|-------|
| 31:0 | R      | BypassInDataAC[31:0] | Flyover signal (corresponding BP_A[31:0] for sample) | 0     |

<span id = "mb_jump62">DDR_BypassInDataAC</span><br>
DDR_URGENT_MASK.
<br>Offset:0x2d8  Total Reset Value:0x0000_0000

| Bits  | Access | Name                  | Description                                              | Reset |
|-------|--------|-----------------------|----------------------------------------------------------|-------|
| 31:24 | R      | BypassInDataAC[39:32] | Flyover signal (corresponding BP_A[39:32] for sample)    | 0     |
| 23:16 | R/W    | BypassOutEnAC[39:32]  | Flyover signal (corresponding control BP_A[39:32])       | 0     |
| 15:10 |        |                       | Reserved                   |       |
| 9     | R/W    | BypassOutDataDAT      | input data for Bypass mode (one signal controls all Dat) | 0     |
| 8     | R/W    | BypassOutDataAC       | input data for Bypass mode (one signal controls all ac)  | 0     |
| 7:6   | R      | BypassInDataMASTER    | output data for Bypass mode                              | 0     |
| 5     | R/W    | BypassOutDataMASTER   | input data for Bypass mode                               | 0     |
| 4:3   | R/W    | BypassOutEnMASTER     | input enable for Bypass mode                             | 0     |
| 2     | R/W    | BypassModeEnMASTER    | Bypass mode enable for Master                            | 0     |
| 1     | R/W    | BypassModeEnDAT       | Bypass mode enable for DAT                               | 0     |
| 0     | R/W    | BypassModeEnAC        | Bypass mode enable for AC                                | 0     |

<span id = "mb_jump63">DDRC_Refresh</span><br>
DDRC 0 Self Refresh status and type.
<br>Offset:0x2f0  Total Reset Value:0x0000_0000

| Bits | Access | Name                    | Description | Reset |
|------|--------|-------------------------|-------------|-------|
| 31:2 | -      | -                       | -           | -     |
| 1:00 | R      | DDRC_SELFREF_TYPE[31:0] | Flags if self-refresh (except LPDDR4), or SR-Powerdown<br>(LPDDR4) is entered, and if it is under automatic self-refresh<br>control only or not.<br>Values:<br> 0x0 (NoSRorSRPD): SDRAM is not in self-refresh (except<br>LPDDR4) or SR-Powerdown (LPDDR4). If retry is enabled<br>by CRCPARCTL1.crc_parity_retry_enable, this also indicates<br>that the SRE command is still in parity error window<br>or retry is in-progress<br> 0x1 (SRPHY): SDRAM is in self-refresh, which is caused<br>by PHY Master Request<br> 0x2 (SRorSRPDnoAUTO): SDRAM is in self-refresh<br>(except LPDDR4) or SR-Powerdown (LPDDR4), which<br>It was not caused solely under automatic self-refresh control.<br>It could have been caused by Hardware Low Power Interface<br>and/or Software (PWRCTL.selfref_sw). If retry is<br>enabled, this ensures that the SRE command is executed<br>correctly without parity error<br> 0x3 (SRorSRPDAUTO): SDRAM is in self-refresh (except<br>LPDDR4) or SR-Powerdown (LPDDR4), which was<br>If retry is enabled,<br>This ensures that the SRE command is executed correctly<br>without parity error | 0     |

<span id = "mb_jump64">MIPI_TX_BISTON</span><br>
MIPI Tx Dphy Configuration Register.
<br>Offset:0x2dc  Total Reset Value:0x0000_0000

| Bits | Access | Name           | Description          | Reset |
|------|--------|----------------|----------------------|-------|
| 31:1 | -      | -              | -                    | -     |
| 0    | RW     | MIPI_TX_BISTON | Starts the pattern generator.<br>Active State:High | 0     |

<span id = "mb_jump65">SSI_SLEEP</span><br>
SSI Low Power Register.
<br>Offset:0x2e0  Total Reset Value:0x0000_0000

| Bits | Access | Name       | Description                          | Reset |
|------|--------|------------|--------------------------------------|-------|
| 31:3 | -      | -          | Reserved                             | -     |
| 2    | R      | SSI2_SLEEP | 0: ssi0 is working, cannot close ssi_clk<br>1: The system controller can turn off ssi_clk | 0     |
| 1    | R      | SSI1_SLEEP | 0: ssi0 is working, cannot close ssi_clk<br>1: The system controller can turn off ssi_clk | 0     |
| 0    | R      | SSI0_SLEEP | 0: ssi0 is working, cannot close ssi_clk<br>1: The system controller can turn off ssi_clk | 0     |

<span id = "mb_jump66">PVDET_EN</span><br>
PVDET enable register.
<br>Offset:0x2e4  Total Reset Value:0x0000_0000

| Bits | Access | Name       | Description      | Reset |
|------|--------|------------|------------------|-------|
| 31:6 | -      | -          | Reserved         | -     |
| 5    | RW     | PVDET_ENB5 | 1: no active<br>0: pvdet output enable, active | 0     |
| 4    | RW     | PVDET_ENB4 | 1: no active<br>0: pvdet output enable, active | 0     |
| 3    | RW     | PVDET_ENB3 | 1: no active<br>0: pvdet output enable, active | 0     |
| 2    | RW     | PVDET_ENB2 | 1: no active<br>0: pvdet output enable, active | 0     |
| 1    | RW     | PVDET_ENB1 | 1: no active<br>0: pvdet output enable, active | 0     |
| 0    | RW     | PVDET_ENB0 | 1: no active<br>0: pvdet output enable, active | 0     |

<span id = "mb_jump67">PVDET_OUT_DET</span><br>
PVDET output detection register.
<br>Offset:0x2e8  Total Reset Value:0x0000_0000

| Bits | Access | Name       | Description        | Reset |
|------|--------|------------|--------------------|-------|
| 31:6 | -      | -          | Reserved           | -     |
| 5    | R      | PVDET_OUT5 | 1: 1.8v<br>0: 3.3v | 0     |
| 4    | R      | PVDET_OUT4 | 1: 1.8v<br>0: 3.3v | 0     |
| 3    | R      | PVDET_OUT3 | 1: 1.8v<br>0: 3.3v | 0     |
| 2    | R      | PVDET_OUT2 | 1: 1.8v<br>0: 3.3v | 0     |
| 1    | R      | PVDET_OUT1 | 1: 1.8v<br>0: 3.3v | 0     |
| 0    | R      | PVDET_OUT0 | 1: 1.8v<br>0: 3.3v | 0     |

<span id = "mb_jump68">OTP_HS_MSC_SEL</span><br>
OTP_HS_MSC_SEL register.
<br>Offset:0x2ec  Total Reset Value:0x0000_0000

| Bits | Access | Name               | Description                     | Reset |
|------|--------|--------------------|---------------------------------|-------|
| 31:2 | -      | -                  | Reserved                        | -     |
| 1    | RW     | SW_OTP_SEL         | 0: SW<br>1: OTP                 | 0     |
| 0    | RW     | SW_CTRL_HS_MSC_SEL | 0: Software controlled voltage switching<br>1: Software controlled voltage switching | 0     |

<span id = "mb_jump69">CODEC_AD2DA_LOOP</span><br>
CODEC register.
<br>Offset:0x2f4  Total Reset Value:0x0000_0000

| Bits | Access | Name             | Description                              | Reset |
|------|--------|------------------|------------------------------------------|-------|
| 31:1 | -      | -                | Reserved                                 | -     |
| 0    | RW     | CODEC_AD2DA_LOOP | 0: not loop<br>1: ADC to DAC loop active | 0     |

<span id = "mb_jump70">TIMER_EN</span><br>
TIMER register.
<br>Offset:0x2f8  Total Reset Value:0x0000_0000

| Bits | Access | Name     | Description | Reset |
|------|--------|----------|-------------|-------|
| 31:6 | -      | -        | Reserved    | -     |
| 5:0  | RW     | Timer_en |             | 0     |

## 2.10 Temperature Sensor

### 2.10.1 Overview

   The TSENSOR is a high precision and low power temperature sensor that embedded in a temperature sensor monitor and a 12-bit resolution analog to digital converter. The TSENSOR has the resolution lower than 0.05℃ and 100uA power consumption both on single output mode and continuous mode. The accuracy is within ±3℃ worst without any trimming.

   The TSENSOR is suitable for applications that the working frequency is adjusted according to the temperature value monitored in real time by the TSENSOR. The input clock of TSENSOR is 100KHz.

### 2.10.2 Block Diagram

[Figure 2-10-1](#Figure_2-10-1) TSENSOR Block Diagram
The block diagram of TSENSOR is shown in Figure 2-10-1. It contains a TSensor IP and a TSensor controller.

<div align=center>
<a id=Figure_2-10-1></a>

![](./pictures/images/ts_block_diagram.jpg)

</div>

### 2.10.3 FEATURE

- ±3°C Accuracy Without Trimming

- Supply voltages: VDD 0.72-0.88V, VDDA 1.62-1.98V
- Temperature Measurement Range: -40 ~ 125℃

### 2.10.4 Function Description

&#8195; &#8195;The TSensor IP is configured by The TSensor controller, which is interacted with the APB, and returns the temperature value monitored to The TSensor controller.

There are three output modes: Single output mode, Continuous output mode and Standby mode.

#### 2.10.4.1 Single output mode

Figure 2-10-2 Single Output Mode Sequence
<div align=center>

![](./pictures/images/ts_single_mode.jpg)

</div>

&#8195; &#8195;The TSensor IP will be started the temperature monitor after EN signal from 1'b0 to 1'b1. Before EN signal being from 1'b0 to 1'b1, MODE must be 1'b0. After 1305 CLKs, the DATA_VALID signal will go to high level and DATA_OUT data is ready. The Single output is done when EN signal is from 1'b1 to 1'b0 in the meantime DATA_VALID signal is going to low level.

#### 2.10.4.2 Continuous output mode

Figure 2-10-3 Continuous Output Mode Sequence
<div align=center>

![](./pictures/images/ts_continouns_mode.jpg)

</div>

&#8195; &#8195;The TSensor IP will be started the temperature monitor after EN signal from 1'b0 to 1'b1. Before EN signal being from 1'b0 to 1'b1, MODE must be 1'b1. After 1305 CLKs, the DATA_VALID signal will go to high level for a CLK, and DATA_OUT data is ready firstly. The DATA_OUT data will not continuously be updated every 256 clock cycles until EN signal from 1'b1 to 1'b0. The Continuous Output is done when EN signal is from 1'b1 to 1'b0.

#### 2.10.4.3 Standby mode

In the Standby mode, the EN signal and TEST_EN signal is 1'b0, and the MODE signal don't care.

### 2.10.5 Register Description

#### 2.10.5.1 Register Summary

Table 2-1 describes TSENSOR registers.

Table 2-1 Summary of TSENSOR registers (base address: 0x9110_7000)

| Offset Address | Register | DESCRIPTIONS |
|----------------|----------|--------------|
| 0x000          | [REG_TSenW](#REG_TSenW) | TSensor IP Configuration Register. |
| 0x004          | [REG_TSenR](#REG_TSenR) | Read retured value of TSensor IP Register. |

#### 2.10.5.2 Detail Register Description

**REG_TSenW** <a id="REG_TSenW"></a><br>
Offset Address: 0x000   Total Reset Value: 0x0000_0020

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:7] | -  | reserved     | Reserved | - |
| [6]    | RW | ts_test_en   | Internal Reference Voltage test enable, active high. | 0x0 |
| [5:2]  | RW | ts_trim      | TSensor Reference Voltage calibration. | 0x8 |
| [1]    | RW | ts_conv_mode | TSensor Output mode selection. 0: Single output mode  1: Continuous output mode  | 0x0 |
| [0]    | RW | ts_en        | TSensor enable, active high. | 0x0 |

**REG_TSenR** <a id="REG_TSenR"></a><br>
Offset Address: 0x004   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:13] | -  | reserved      | Reserved | - |
| [12]    | RC | ts_dout_valid | ts_dout is valid when high. | 0x0 |
| [11:0]  | RO | ts_dout       | TSensor data out. | 0x000 |

### 2.10.6 Interface Descriptions

IO pads of TSENSOR are listed in the following table.

Table 2-2  TSENSOR interface description

|Module Pin     | Direction | Pad Name      |
|---------------|-----------|---------------|
|VTEST          | O         | ANA_ts0_VTEST |

### 2.10.7 Application Notes

&#8195; &#8195;The sections describe how to carry out temperature conversions using the TSENSOR.

Steps required to carry out a temperature measurement:

Step1. Initialise the IP

Step2. Configure the IP - Register [REG_TSenW](#REG_TSenW) bit[1] configured to 0 represents the Single output mode, and [REG_TSenW](#REG_TSenW) bit[1] configured to 1 represents the Continuous output mode. Register [REG_TSenW](#REG_TSenW) bit[0] configured to 0 and register [REG_TSenW](#REG_TSenW) bit[6] configured to 0 represents the Standby mode.

Step3. Start conversion - Register [REG_TSenW](#REG_TSenW) bit[0] configured to 1 starts conversion.

Step4. Read Register - The [REG_TSenR](#REG_TSenR) bit[11:0] data is valid when [REG_TSenR](#REG_TSenR) bit[12] is high. Meanwhile clear the [REG_TSenR](#REG_TSenR) bit[12] status. Then the [REG_TSenR](#REG_TSenR) bit[11:0] value is converted to temperature value according to the temperature calculation formula below.
