# 14 PMU

## 14.1 overview

PMU (power management unit) is used to control the core power on and off.The power management unit (PMU) controls output IOs to enable or disable the PMIC power supply to CORE domain to achieve low power consumption control in the CORE domain. The PADs inputs, RTC timer interrupts, or configurable register values can be programed to control the outputs to control the external PMIC.
<a id=Figure_14-1-1></a>

![](./pictures/pmu/pmu_architecture.png)
[Figure 14-1-1](#Figure_14-1-1) PMU block diagram

## 14.2 features

- support RTC function in 32Khz
- support the default 6 inputs and 2 outputs
- support IO configurable, reusable as GPIOs, the highest rate up to 25 MHZ
- support a set of long and short press detection function
- support a set of edge number counter
- support two sets of edge and level detection with debounce
- support four groups of edge and level detection IOs
- support configurable interrupt operation
- support 512 bits system log when it is been shutdown
- sopport two sets of output IOs with configurable delay time

## 14.3 Function Description

The following is the detail description of PMU.

|name|bit width|direction|edge triggered|level triggered|debounce|edge number detection|long or short press detection|application|
|----|---------|---------|--------------|---------------|--------|---------------------|-----------------------------|-----------|
|  internal interrupt source  |||||||||
|RTC interrupt|2|internal|support|support|NA|-|-|timed wakeup|
|  external interrupt source  |||||||||
|PAD_64|1|input|support|support|support|-|support|wakeup input/GPIO|
|PAD_65|1|input|support|support|support|support|-|wakeup input/GPIO|
|PAD_66|1|input|support|support|-|-|-|wakeup input/GPIO|
|PAD_67|1|input|support|support|-|-|-|wakeup input/GPIO|
|PAD_68|1|input|-|support|-|-|-|wakeup input/GPIO|
|PAD_69|1|input|-|support|-|-|-|wakeup input/GPIO|
|  interrupt to cpu |||||||||
|int_to_cpu|1|internal|-|-|-|-|-|int to CPU|
|  output IO  |||||||||
|PAD_69|1|output|-|-|-|-|-|PMIC power on enable/GPIO|
|PAD_69|1|output|-|-|-|-|-|system reset|

<p align=left>At present, in the cold start state, the pmu only enables the long-press interrupt of PAD64 and the high-level input interrupt of PAD68 as the trigger source of the pmu module startup.
<p align=left>When the pmu receives either of the above two interrupts, the PAD70 will be raised to enable the external PMIC to supply power to the core domain. After the reset signal PAD71 lasts for about 50ms, it will be dereset as the normal system power on reset signal(POR).
<p align=left>There are iso isolated signals on both sides of the Normal domain and the pmu domain. The signals from the normal domain to the pmu domain are in the pmu domain and are automatically removed after the PAD70 is enabled for about 60ms. Signals from the pmu to the normal domain are enabled by iso by default in the normal domain. If you want to access the pmu, you need to enable ISO control registers in sysctl.
<p align=left>When the core domain needs to be powered off, the software needs to ensure that the effective data in the core domain has been stored and the last request is sent after there is no effective operation command.

![](./pictures/pmu/pmu_interrupt_control.png)

The PMU supports different combinations logic control of six groups of input PAD signals and interrupt signals of the digital RTC module to generate the required output signals and interrupt to cpu. Six groups of input pads support the following interrupt detection functions:

1. <p align=left>The PAD64 input pair have three detection units, namely long press detection, short press detection, edge or level detection with debounce function. Among them, the long-press detection has two independent detection logic, respectively set different trigger thresholds, for example, 3s can generate the ordinary long-press interrupt signal, and 8s can generate the long-press shutdown interrupt trigger signal. Short press detection can also set a trigger threshold, such as 500ms can trigger short press interrupt. Edge or level detection can be set to detect input signal skipping edge or level to generate edge or level interrupt signal. As a whole, PAD64 can detect and generate four interrupt signals, int8 (long press to power off), int0_0 (long press), int0_1 (short press), int0_2 (edge or level), etc.
2. <p align=left>The PAD65 input pair have two detection units, which are quantity detection, edge detection with debounce function or level detection. Edge quantity detection is to set the quantity threshold of detecting rising edge or falling edge. When the set value is reached, the corresponding interrupt signal can be generated. At the same time, the detection unit can also enable the use of RTC tick interrupt signal to periodically clear edge number count, for example, when RTC tick interrupt comes, edge number has not reached the preset value, the edge number register will clear to zero and start counting again. Edge or level detection can be set to detect input signal skipping edge or level to generate edge or level interrupt signal. Overall, PAD65 can detect and generate two interrupt signals respectively, int1_0 (along the number), int1_1 (edge or level) and so on.
3. <p align=left>The PAD66 input corresponds to an edge or level detection unit with debounce. Edge or level detection can be set to detect input signal skipping edge or level to generate edge or level interrupt signal. PAD66 can be detected to produce int2 (edge or level).
4. <p align=left>PAD67 Input corresponds to a edge or level detection unit with debounce. Edge or level detection can be set to detect input signal skipping edge or level to generate edge or level interrupt signal. PAD67 can be detected to produce int3 (edge or level).
5. <p align=left>PAD68 input corresponds to an edge or level detection unit. Edge or level detection can be set to detect input signal skipping edge or level to generate edge or level interrupt signal. PAD68 can be detected to produce int4 (edge or level).
6. <p align=left>PAD69 input corresponds to an edge or level detection unit. Edge or level detection can be set to detect input signal skipping edge or level to generate edge or level interrupt signal. PAD69 can be detected to produce int5 (edge or level).

There are two interrupt signals from RTC module, namely RTC alarm interrupt and RTC tick interrupt. The interrupt signals generated by the other six input pads can be enabled in the PMU module for logical operation respectively. The events that generate the interrupt signal int_to_cpu and control the output logic of the two output pads trigger the output control unit (O_0) and logic output control unit (O_1) signals. For an introduction to the two RTC interrupts, see Introduction to the RTC Module.
The functions of the two output pads are as follows:

1. <p align=left>PAD70 corresponds to the event triggering output signal of the control unit. The unit corresponds to three groups of input signals, respectively O_0, register configuration input and long-press shutdown int8, event trigger is pulse detection, when detected along the output will change, the output can also be superimposed preset delay time output, as the enable signal of PMIC power supply.
2. <p align=left>PAD71 corresponds to the output signal of the logic output control unit. The unit corresponds to three groups of input signals, respectively O_1, register configuration input and long press off int8, the output changes with the input, but also can overlay preset delay time output, as the reset signal of the system.

---

## 14.4 Register Summary

 [Table 14-1](#Table_14-1) describes PMU registers.

<p align=left><a id= "Table_14-1"></a> &ensp;&ensp;

|Offset Address| Register| Description|
|--------------|---------|------------|
|0x0000~0x003C|[PMU_LOGGER_REGISTER](#PMU_LOGGER_REGISTER)|PMU logger registers|
|0x0040|[PMU_INT0_TO_CTL_REGISTER](#PMU_INT0_TO_CTL_REGISTER)|PMU int0 ctrl register|
|0x0044|[PMU_INT1_TO_CTL_REGISTER](#PMU_INT1_TO_CTL_REGISTER)|PMU int1 ctrl register|
|0x0048|[PMU_INT0_TO_CPU_REGISTER](#PMU_INT0_TO_CPU_REGISTER)|PMUint0toCPU|
|0x004C|[PMU_INT_DETECT_EN](#PMU_INT_DETECT_EN)|PMUintdetectionenableregister|
|0x0050|[PMU_INT_DETECT_TYP](#PMU_INT_DETECT_TYP)|PMUinttypeconfigregister|
|0x0054|[PMU_INT_DETECT_CLR](#PMU_INT_DETECT_CLR)|PMUintclearregister|
|0x0058|[PMU_INT0_LONG_PRESS_TRIGGER_VAL](#PMU_INT0_LONG_PRESS_TRIGGER_VAL)|PMUint0longpressvalue|
|0x005c|[PMU_INT0_LONG_PRESS_SHUTDOWN_VAL](#PMU_INT0_LONG_PRESS_SHUTDOWN_VAL)|PMUint0longpressshutdownvalue|
|0x0060|[PMU_INT0_SHORT_PRESS_TRIGGER_VAL](#PMU_INT0_SHORT_PRESS_TRIGGER_VAL)|PMUint0shrortpressvalue|
|0x0064|[PMU_INT0_LEVEL_DEBOUNCE_VAL](#PMU_INT0_LEVEL_DEBOUNCE_VAL)|PMUint0debouncevalue|
|0x0068|[PMU_INT1_EDGE_NUMBER_VAL](#PMU_INT1_EDGE_NUMBER_VAL)|PMUint1edgenumber|
|0x006c|[PMU_INT1_LEVEL_DEBOUNCE_VAL](#PMU_INT1_LEVEL_DEBOUNCE_VAL)|PMUint1debouncevalue|
|0x0070|[PMU_INT2_LEVEL_DEBOUNCE_VAL](#PMU_INT2_LEVEL_DEBOUNCE_VAL)|PMUint2debouncevalue|
|0x0074|[PMU_INT3_LEVEL_DEBOUNCE_VAL](#PMU_INT3_LEVEL_DEBOUNCE_VAL)|PMUint3debouncevalue|
|0x0078|[PMU_SYSCTRL_REG](#PMU_SYSCTRL_REG)|PMUsoftwareconfigregister|
|0x007c|[PMU_OUT_DELAY_SET](#PMU_OUT_DELAY_SET)|PMUoutputdelaysetregister|
|0x0080~0x0094|[PMU_IO_CFG_0~PMU_IO_CFG_5](#PMU_IO_CFG_0_5)|PMUioconfigureregister|
|0x0098|[PMU_IO_CFG_6](#PMU_IO_CFG_6)|PMUioconfigureregister|
|0x009c|[PMU_IO_CFG_7](#PMU_IO_CFG_7)|PMUioconfigureregister|
|0x00a0|[PMU_NORMAL_TIMER_VAL](#PMU_NORMAL_TIMER_VAL)|PMUcoredomainreadyvalue|
|0x00a4|[PMU_OUT_EVENT_CTRL](#PMU_OUT_EVENT_CTRL)|PMUeventtriggeredoutputcontrolregister|
|0x00a8|[PMU_OUT_LOGIC_CTRL](#PMU_OUT_LOGIC_CTRL)|PMUlogictriggeredoutputcontrolregister|
|0x00ac|[PMU_INT_STATE_REG](#PMU_INT_STATE_REG)|PMUinterruptstateregister|

## 14.5 Register Description

**PMU_LOGGER_REGISTER** <a id=PMU_LOGGER_REGISTER></a>
PMU_LOGGER_REGISTER is the logger register when CPU domain shutdown
offset Address: 0x0000~0x003C Total reset value: 0x0

|Bits | Access | Name | Description | Reset|
|-----|--------|------|-------------|------|
|[31:0]|R/W| Logger0~Logger15| Core domain information saved by CPUs| 0x0|

 **PMU_INT0_TO_CTL_REGISTER** <a id=PMU_INT0_TO_CTL_REGISTER></a>
PMU_INT0_TO_CTL_REGISTER is the interrupt enable register for for output pad70
offset Address: 0x0040 Total reset value: 0xFFF

|Bits | Access | Name | Description | Reset|
|----|---|-----------------------|---------------------------------------------------------------------|---|
|[31:13]| --| Reserved|||
|[12]|R/W|int_to_ctrl_0_logic_set|Interrupt logical Combination: <br> 0: Or operation; 1: And operation|0x0|
|[11]|R/W|int0_to_CTRL_0_set     |int0_0 interrupt <br> 1: Enable. 0: disable                          |0x1|
|[10]|R/W|int0_to_ctrl_0_1_set   |int0_1 interrupt <br> 1: Enable. 0: disable                          |0x1|
|[9 ]|R/W|int0_to_ctrl_0_2_set   |int0_2 interrupt <br> 1: Enable. 0: disable                          |0x1|
|[8 ]|R/W|int0_to_ctrl_1_0_set   |int1_0 interrupt <br> 1: Enable. 0: disable                          |0x1|
|[7 ]|R/W|int0_to_ctrl_1_1_set   |int1_1 interrupt <br> 1: Enable. 0: disable                          |0x1|
|[6 ]|R/W|int0_to_ctrl_2_set     |int2 interrupt   <br> 1: Enable. 0: disable                          |0x1|
|[5 ]|R/W|int0_to_ctrl_3_set     |int3 interrupt   <br> 1: Enable. 0: disable                          |0x1|
|[4 ]|R/W|int0_to_ctrl_4_set     |Int4 interrupt   <br> 1: Enable. 0: disable                          |0x1|
|[3 ]|R/W|int0_to_ctrl_5_set     |int5 interrupt   <br> 1: Enable. 0: disable                          |0x1|
|[2 ]|R/W|int0_to_ctrl_6_set     |Int6 interrupt   <br> 1: Enable. 0: disable                          |0x1|
|[1 ]|R/W|int0_to_ctrl_7_set     |Int7 interrupt   <br> 1: Enable. 0: disable                          |0x1|
|[0 ]|R/W|int0_to_ctrl_8_set     |Int8 interrupt   <br> 1: Enable. 0: disable                          |0x1|

 **PMU_INT1_TO_CTL_REGISTER** <a id=PMU_INT1_TO_CTL_REGISTER></a>
PMU_INT1_TO_CTL_REGISTER is the interrupt enable register for output pad71
offset Address: 0x0044 Total reset value: 0xFFF

|Bits | Access | Name | Description | Reset|
|----|---|-----------------------|---------------------------------------------------------------------|---|
|[31:13]| --| Reserved|||
|[12]|R/W|int_to_ctrl_0_logic_set|Interrupt logical Combination: <br> 0: Or operation; 1: And operation|0x0|
|[11]|R/W|int0_to_CTRL_0_set     |int0_0 interrupt <br> 1: Enable. 0: disable                          |0x1|
|[10]|R/W|int0_to_ctrl_0_1_set   |int0_1 interrupt <br> 1: Enable. 0: disable                          |0x1|
|[9 ]|R/W|int0_to_ctrl_0_2_set   |int0_2 interrupt <br> 1: Enable. 0: disable                          |0x1|
|[8 ]|R/W|int0_to_ctrl_1_0_set   |int1_0 interrupt <br> 1: Enable. 0: disable                          |0x1|
|[7 ]|R/W|int0_to_ctrl_1_1_set   |int1_1 interrupt <br> 1: Enable. 0: disable                          |0x1|
|[6 ]|R/W|int0_to_ctrl_2_set     |int2 interrupt   <br> 1: Enable. 0: disable                          |0x1|
|[5 ]|R/W|int0_to_ctrl_3_set     |int3 interrupt   <br> 1: Enable. 0: disable                          |0x1|
|[4 ]|R/W|int0_to_ctrl_4_set     |Int4 interrupt   <br> 1: Enable. 0: disable                          |0x1|
|[3 ]|R/W|int0_to_ctrl_5_set     |int5 interrupt   <br> 1: Enable. 0: disable                          |0x1|
|[2 ]|R/W|int0_to_ctrl_6_set     |Int6 interrupt   <br> 1: Enable. 0: disable                          |0x1|
|[1 ]|R/W|int0_to_ctrl_7_set     |Int7 interrupt   <br> 1: Enable. 0: disable                          |0x1|
|[0 ]|R/W|int0_to_ctrl_8_set     |Int8 interrupt   <br> 1: Enable. 0: disable                          |0x1|

**PMU_INT0_TO_CPU_REGISTER** <a id=PMU_INT0_TO_CPU_REGISTER></a>
PMU_INT0_TO_CPU_REGISTER is the interrupt enable register for int to CPU
offset Address: 0x0048 Total reset value: 0x0

|Bits | Access | Name | Description | Reset|
|----|---|-----------------------|---------------------------------------------------------------------|---|
|[31:13]| --| Reserved|||
|[12]|R/W|int_to_ctrl_0_logic_set|Interrupt logical Combination: <br> 0: Or operation; 1: And operation|0x0|
|[11]|R/W|int0_to_CTRL_0_set     |int0_0 interrupt <br> 1: Enable. 0: disable                          |0x0|
|[10]|R/W|int0_to_ctrl_0_1_set   |int0_1 interrupt <br> 1: Enable. 0: disable                          |0x0|
|[9 ]|R/W|int0_to_ctrl_0_2_set   |int0_2 interrupt <br> 1: Enable. 0: disable                          |0x0|
|[8 ]|R/W|int0_to_ctrl_1_0_set   |int1_0 interrupt <br> 1: Enable. 0: disable                          |0x0|
|[7 ]|R/W|int0_to_ctrl_1_1_set   |int1_1 interrupt <br> 1: Enable. 0: disable                          |0x0|
|[6 ]|R/W|int0_to_ctrl_2_set     |int2 interrupt   <br> 1: Enable. 0: disable                          |0x0|
|[5 ]|R/W|int0_to_ctrl_3_set     |int3 interrupt   <br> 1: Enable. 0: disable                          |0x0|
|[4 ]|R/W|int0_to_ctrl_4_set     |Int4 interrupt   <br> 1: Enable. 0: disable                          |0x0|
|[3 ]|R/W|int0_to_ctrl_5_set     |int5 interrupt   <br> 1: Enable. 0: disable                          |0x0|
|[2 ]|R/W|int0_to_ctrl_6_set     |Int6 interrupt   <br> 1: Enable. 0: disable                          |0x0|
|[1 ]|R/W|int0_to_ctrl_7_set     |Int7 interrupt   <br> 1: Enable. 0: disable                          |0x0|
|[0 ]|R/W|int0_to_ctrl_8_set     |Int8 interrupt   <br> 1: Enable. 0: disable                          |0x0|

 **PMU_INT_DETECT_EN** <a id=PMU_INT_DETECT_EN></a>
PMU_INT_DETECT_EN is the interrupt detection enable register
offset Address: 0x004C Total reset value: 0x810

|Bits | Access | Name | Description | Reset|
|----|---|-----------------------|---------------------------------------------------------------------|---|
|[31:13]| --| Reserved|||
|[12]|R/W|int0_shutdown_press_en|int0 long press to shut down detection  <br> 1: Enable. 0: disable    |0x0|
|[11]|R/W|int0_long_press_en |int0 long press detection<a id="pmu_int8"></a>    <br> 1: Enable. 0: disable |0x1|
|[10]|R/W|int0_short_press_en |int0 short press detection <br> 1: Enable. 0: disable                   |0x0|
|[9 ]|R/W|int0_edge_level_en |int0 edge/level detection <br> 1: Enable. 0: disable                     |0x0|
|[8 ]|R/W|int1_edge_num_en |int1 edge number detection <br> 1: Enable. 0: disable                      |0x0|
|[7 ]|R/W|int1_edge_level_en |int1 edge/level detection <br> 1: Enable. 0: disable                     |0x0|
|[6 ]|R/W|int2_edge_level_en |int2 edge/level detection <br> 1: Enable. 0: disable                     |0x0|
|[5 ]|R/W|int3_edge_level_en |int3 edge/level detection <br> 1: Enable. 0: disable                     |0x0|
|[4 ]|R/W|int4_edge_level_en |Int4 edge/level detection <br> 1: Enable. 0: disable                     |0x1|
|[3 ]|R/W|int5_edge_level_en |int5 edge/level detection <br> 1: Enable. 0: disable                     |0x0|
|[2 ]|R/W|int6_en         |Int6 rtc alarm detection  <br> 1: Enable. 0: disable                        |0x0|
|[1 ]|R/W|int7_en         |Int7 rtc tick detection <br> 1: Enable. 0: disable                          |0x0|
|[0 ]|R/W|int1_edge_num_tick_en |Int1 edge number detection <br> 1: Enable. 0: disable                 |0x0|

 **PMU_INT_DETECT_TYP** <a id=PMU_INT_DETECT_TYP></a>
PMU_INT_DETECT_TYP is the interrupt detection type configure register
offset Address: 0x0050 Total reset value: 0x0

|Bits | Access | Name | Description | Reset|
|----|---|-----------------------|------------------------------------------------------------------|-|
|[31:21]| --| Reserved|||
|[20]|R/W|int0_long_press_level_eff_val |int0 effective long press level value <br> 0: high; 1: low |0|
|[19]|R/W|int0_short_press_level_eff_val|int0 effective short press level value <br> 0: high; 1: low|0|
|[18]|R/W|int0_level_eff_val         |int0 effective level value <br> 0: high; 1: low               |0|
|[17]|R/W|int0_edge_eff_val         |int0 effective edge type <br> 0: rise; 1: down                 |0|
|[16]|R/W|int0_edge_level_trigger_type |int0 effective trigeer type <br> 0: level; 1: edge          |0|
|[15]|R/W|int1_edge_num_eff_val  |int1 effective edge type <br> 0:rise; 1: down                     |0|
|[14]|R/W|int1_level_eff_val  |int1 effective level type <br> 0: high; 1: low                       |0|
|[13]|R/W|int1_edge_eff_val  |int1 effective edge type <br> 0: rise; 1: down                        |0|
|[12]|R/W|int1_edge_level_trigger_type |int1 effective trigeer type <br> 0: level; 1: edge          |0|
|[11]|R/W|int2_level_eff_val  |int2 effective level type <br> 0: high; 1: low                       |0|
|[10]|R/W|int2_edge_eff_val  |int2 effective edge type <br> 0: rise; 1: down                        |0|
|[9 ]|R/W|int2_edge_level_trigger_type |int2 effective trigeer type <br> 0: level; 1: edge          |0|
|[8 ]|R/W|int3_level_eff_val  |int3 effective level type <br> 0: high; 1: low                       |0|
|[7 ]|R/W|int3_edge_eff_val  |int3 effective edge type <br> 0: rise; 1: down                        |0|
|[6 ]|R/W|int3_edge_level_trigger_type |int3 effective trigeer type <br> 0: level; 1: edge          |0|
|[5 ]|R/W|int4_level_eff_val  |int4 effective level type <br> 0: high; 1: low                       |0|
|[4 ]|R/W|int4_edge_eff_val  |int4 effective edge type <br> 0: rise; 1: down                        |0|
|[3 ]|R/W|int4_edge_level_trigger_type |int4 effective trigeer type <br> 0: level; 1: edge          |0|
|[2 ]|R/W|int5_level_eff_val  |int5 effective level type <br> 0: high; 1: low                       |0|
|[1 ]|R/W|int5_edge_eff_val  |int5 effective edge type <br> 0: rise; 1: down                        |0|
|[0 ]|R/W|int5_edge_level_trigger_type |int5 effective trigeer type <br> 0: level; 1: edge          |0|

 **PMU_INT_DETECT_CLR** <a id=PMU_INT_DETECT_CLR></a>
PMU_INT_DETECT_CLR is the interrupt clear register
offset Address: 0x0054 Total reset value: 0x0

|Bits | Access | Name | Description | Reset|
|-----|---|--------------------|------------------------------------|-|
|[31:10]| --| Reserved|||
|[9:8]|W1C|int0_long_press_clr |1x: int0 long press interrupt clear; <br> x1 int0 long press to shutdown interrupt clear;|0|
|[7  ]|W1C|int0_short_press_clr|Int0 short press interrupt clear    |0|
|[6  ]|W1C|int0_edge_level_clr |Int0 edge/level interrupt clear     |0|
|[5  ]|W1C|int1_edge_num_clr   |Int1 edge number interruput clear   |0|
|[4  ]|W1C|int1_edge_level_clr |Int1 edge/level interrupt clear     |0|
|[3  ]|W1C|int2_edge_level_clr |Int2 edge/level interrupt clear     |0|
|[2  ]|W1C|int3_edge_level_clr |Int3 edge/level interrupt clear     |0|
|[1  ]|W1C|int4_edge_level_clr |Int4 edge/level interrupt clear     |0|
|[0  ]|W1C|int5_edge_level_clr |Int5 edge/level interrupt clear     |0|

 **PMU_INT0_LONG_PRESS_TRIGGER_VAL** <a id=PMU_INT0_LONG_PRESS_TRIGGER_VAL></a>
PMU_INT0_LONG_PRESS_TRIGGER_VAL is the long press trigger register for PAD64
offset Address: 0x0058 Total reset value: 0x17700

|Bits | Access | Name | Description | Reset|
|-----|--------|------|-------------|------|
|[31:20]| --| Reserved|||
|[19:0 ]|R/W| int0_long_press_trigger_val|effetive long press interrupt time in 32Khz |0x17700|

 **PMU_INT0_LONG_PRESS_SHUTDOWN_VAL** <a id=PMU_INT0_LONG_PRESS_SHUTDOWN_VAL></a>
PMU_INT0_LONG_PRESS_SHUTDOWN_VAL is used to set the shutdown trigger value for PAD64
offset Address: 0x005c Total reset value: 0x4e200

|Bits | Access | Name | Description | Reset|
|-----|--------|------|-------------|------|
|[31:20]| --| Reserved|||
|[19:0 ]|R/W|int0_long_press_shutdown_val|effective long press to shutdown interrupt time in 32Khz|0x4E200|

 **PMU_INT0_SHORT_PRESS_TRIGGER_VAL** <a id=PMU_INT0_SHORT_PRESS_TRIGGER_VAL></a>
PMU_INT0_SHORT_PRESS_TRIGGER_VAL is the short press trigger register for PAD64
offset Address: 0x0060 Total reset value: 0x3E800

|Bits | Access | Name | Description | Reset|
|-----|--------|------|-------------|------|
|[31:16]| --| Reserved|||
|[15:0 ]|R/W|int0_short_press_trigger_val|effctive short press interrupt time in 32Khz|0x3E800|

 **PMU_INT0_LEVEL_DEBOUNCE_VAL** <a id=PMU_INT0_LEVEL_DEBOUNCE_VAL></a>
PMU_INT0_LEVEL_DEBOUNCE_VAL is the level debounce value for PAD64
offset Address: 0x0064 Total reset value: 0x100

|Bits | Access | Name | Description | Reset|
|-----|--------|------|-------------|------|
|[31:12]| --| Reserved|||
|[11:0 ]|R/W|int0_level_debounce_val|effective debounce time for level detection intrrupt in 32Khz|12'h100|

 **PMU_INT1_EDGE_NUMBER_VAL** <a id=PMU_INT1_EDGE_NUMBER_VAL></a>
PMU_INT1_EDGE_NUMBER_VAL is edge number trigger value for PAD65
offset Address: 0x0068 Total reset value: 0x1

|Bits | Access | Name | Description | Reset|
|-----|--------|------|-------------|------|
|[31:10]| --| Reserved|||
|[9:0  ]|R/W|int1_edge_number_val|int1 effective edge numbers in 32Khz|10'b1|

 **PMU_INT1_LEVEL_DEBOUNCE_VAL** <a id=PMU_INT1_LEVEL_DEBOUNCE_VAL></a>
PMU_INT1_LEVEL_DEBOUNCE_VAL is the debounce value register for PAD65
offset Address: 0x006c Total reset value: 0x100

|Bits | Access | Name | Description | Reset|
|-----|--------|------|-------------|------|
|[31:12]| --| Reserved|||
|[11:0 ]|R/W|int1_level_debounce_val|int1 effective level debounce time in 32Khz|12'h100|

 **PMU_INT2_LEVEL_DEBOUNCE_VAL** <a id=PMU_INT2_LEVEL_DEBOUNCE_VAL></a>
PMU_INT2_LEVEL_DEBOUNCE_VAL is the debounce value register for PAD66
offset Address: 0x0070 Total reset value: 0x100

|Bits | Access | Name | Description | Reset|
|-----|--------|------|-------------|------|
|[31:12]| --| Reserved|||
|[11:0 ]|R/W|int2_level_debounce_val|int2 effecitve level debounce time in 32Khz|12'h100|

 **PMU_INT3_LEVEL_DEBOUNCE_VAL** <a id=PMU_INT3_LEVEL_DEBOUNCE_VAL></a>
PMU_INT3_LEVEL_DEBOUNCE_VAL is the debounce value register for PAD67
offset Address: 0x0074 Total reset value: 0x100

|Bits | Access | Name | Description | Reset|
|-----|--------|------|-------------|------|
|[31:12]| --| Reserved|||
|[11:0 ]|R/W|int2_level_debounce_val|int3 effecitve level debounce time in 32Khz|12'h100|

 **PMU_SYSCTRL_REG** <a id=PMU_SYSCTRL_REG></a>
PMU_SYSCTRL_REG is the software configured value to control the output PAD70 and PAD71
offset Address: 0x0078 Total reset value: 0x1

|Bits | Access | Name | Description | Reset|
|-----|--------|------|-------------|------|
|[31:2]| --| Reserved|||
|[1   ]|R/W|to_ctrl_1_reg_o|value to combination logic output control block|0|
|[0   ]|R/W|to_ctrl_0_reg_o|value to event output control block. edge toggle through configuration is necessary|1|

 **PMU_OUT_DELAY_SET** <a id=PMU_OUT_DELAY_SET></a>
PMU_OUT_DELAY_SET is the output delay value for output PAD70 and PAD71
offset Address: 0x007c Total reset value: 0x1100640

|Bits | Access | Name | Description | Reset|
|-----|--------|------|-------------|------|
|[31:26]| --| Reserved|||
|[25   ]|R/W|event_delay_en_o |enable output delay on event output control block. <br> 1:enable;0:disable |0|
|[24   ]|R/W|logic_delay_en_o |enable output delay on combination logic output control block. <br> 1:enable;0:disable |1|
|[23:12]|R/W|event_delay_val_o|evnent output control block delay time in 32khz|12'h100|
|[11:0 ]|R/W|logic_delay_val_o|combination logic output control block delay time in 32khz|12'h640|

 **PMU_IO_CFG_0~ PMU_IO_CFG_5** <a id=PMU_IO_CFG_0_5></a>
PMU_IO_CFG_0~ PMU_IO_CFG_5 is the PAD configuration registers from PAD64 to PAD69
offset Address: 0x0080~0x0094 Total reset value: 0x1124

|Bits | Access | Name | Description | Reset|
|-----|--------|------|-------------|------|
|[31:24]| --| Reserved|||
|[13:11]|R/W|IO_SEL|mode selection <br> 010: interrupt input;001: reuse as GPIO|3'b010|
|[10   ]|R/W|SL    ||1'b0|
|[9    ]|-  |-     ||- |
|[8    ]|R/W|IE    |1:input enable; 0:input disable|1'b1|
|[7    ]|R/W|OE    |1:output enable; 0:output disable|1'b0|
|[6    ]|R/W|PU    |pull up|1'b0|
|[5    ]|R/W|PD    |pull down|1'b1|
|[4    ]|-  |-     ||- |
|[3    ]|R/W|DS2   ||1'b0|
|[2    ]|R/W|DS1   ||1'b1|
|[1    ]|R/W|DS0   ||1'b0|
|[0    ]|R/W|ST    ||1'b0|

 **PMU_IO_CFG_6** <a id=PMU_IO_CFG_6></a>
PMU_IO_CFG_6 is the PAD configuration register to PAD70
offset Address: 0x0098 Total reset value: 0x10a4

|Bits | Access | Name | Description | Reset|
|-----|--------|------|-------------|------|
|[31:14]| --| Reserved|||
|[13:11]|R/W|IO_SEL|mode selection <br> 010: interrupt input;001: reuse as GPIO|3'b010|
|[10   ]|R/W|SL    ||1'b0|
|[9    ]|-  |-     ||- |
|[8    ]|R/W|IE    |1:input enable; 0:input disable|1'b0|
|[7    ]|R/W|OE    |1:output enable; 0:output disable|1'b1|
|[6    ]|R/W|PU    |pull up|1'b0|
|[5    ]|R/W|PD    |pull down|1'b1|
|[4    ]|-  |-     ||- |
|[3    ]|R/W|DS2   ||1'b0|
|[2    ]|R/W|DS1   ||1'b1|
|[1    ]|R/W|DS0   ||1'b0|
|[0    ]|R/W|ST    ||1'b0|

 **PMU_IO_CFG_7** <a id=PMU_IO_CFG_7></a>
PMU_IO_CFG_6 is the PAD configuration register to PAD71
offset Address: 0x009c Total reset value: 0x1084

|Bits | Access | Name | Description | Reset|
|-----|--------|------|-------------|------|
|[31:14]| --| Reserved|||
|[13:11]|R/W|IO_SEL|mode selection <br> 010: interrupt input;001: reuse as GPIO|3'b010|
|[10   ]|R/W|SL    ||1'b0|
|[9    ]|-  |-     ||- |
|[8    ]|R/W|IE    |1:input enable; 0:input disable|1'b0|
|[7    ]|R/W|OE    |1:output enable; 0:output disable|1'b1|
|[6    ]|R/W|PU    |pull up|1'b0|
|[5    ]|R/W|PD    |pull down|1'b0|
|[4    ]|-  |-     ||- |
|[3    ]|R/W|DS2   ||1'b0|
|[2    ]|R/W|DS1   ||1'b1|
|[1    ]|R/W|DS0   ||1'b0|
|[0    ]|R/W|ST    ||1'b0|

 **PMU_NORMAL_TIMER_VAL** <a id=PMU_NORMAL_TIMER_VAL></a>
PMU_NORMAL_TIMER_VAL is the isolation time from CPU domain power on to stable operation
offset Address: 0x00a0 Total reset value: 0x780

|Bits | Access | Name | Description | Reset|
|-----|--------|------|-------------|------|
|[31:16]| --| Reserved|||
|[15:0 ]|R/W|normal_timer_val_reg|Wait for the core domain power supply to stabilize. The preset time is 60ms|16'h780|

**PMU_OUT_EVENT_CTRL** <a id=PMU_OUT_EVENT_CTRL></a>
PMU_OUT_EVENT_CTRL is configuration register for output PAD70
offset Address: 0x00a4 Total reset value: 0x5c

|Bits | Access | Name | Description | Reset|
|-----|--------|------|-------------|------|
|[31:13]| --| Reserved|||
|[12:5 ]|R/W| normal_sta_timeout_val|No response timeout count in 32Khz to power off request which control output pad Disable PMIC| 8'h2|
|[4:2  ]|R/W| to_ctrl_0_set      |Enable the inputs to event output block. <br> 1: effective; 0: Disable. <br> Bit2: [PMU_INT0_TO_CTL_REGISTER](#PMU_INT0_TO_CTL_REGISTER)Interrupt logic results  <br> Bit3:int0 long press to power off [int8](#pmu_int8)  Long press power off<br>Bit4: Software register configuration value[PMU_SYSCTRL_REG](#PMU_SYSCTRL_REG) <br>When event_mode is pulse triggered, [PMU_INT0_TO_CTL_REGISTER](#PMU_INT0_TO_CTL_REGISTER) and [PMU_SYSCTRL_REG](#PMU_SYSCTRL_REG) usually used as power-on trigger, and [int8](#pmu_int8) and [PMU_SYSCTRL_REG](#PMU_SYSCTRL_REG) usually used as power-off trriger. <br> When event_mode is in level triggered mode, all these inputs can be used| 3'h7|
|[1]    |R/W| to_ctrl_0_logic_set   |logical operations for inputs to event output block <br> 0: logic "or" ; 1: logic "and" |0|
|[0]    |R/W| event_mode            |trigger mode of the event output control block. 0: pulse. 1: Level        |0|

 **PMU_OUT_LOGIC_CTRL** <a id=PMU_OUT_LOGIC_CTRL></a>
PMU_OUT_LOGIC_CTRL is the configuration register for output PAD71
offset Address: 0x00a8 Total reset value: 0x2

|Bits | Access | Name | Description | Reset|
|-----|--------|------|-------------|------|
|[31:4]| --| Reserved|||
|[3:1 ]|R/W| to_ctrl_0_set      |Enable the inputs to event output block. <br> 1: effective; 0: Disable. <br> Bit1: [PMU_INT0_TO_CTL_REGISTER](#PMU_INT0_TO_CTL_REGISTER)Interrupt logic results  <br> Bit2:int0 long press to power off [int8](#pmu_int8)  Long press power off<br> Bit3: Software register configuration value[PMU_SYSCTRL_REG](#PMU_SYSCTRL_REG) <br>When event_mode is pulse triggered| 3'h1|
|[0]   |R/W| to_ctrl_1_logic_set   |logical operations for inputs to combination logic output block <br> 0: logic "or" ; 1: logic "and" |0|

 **PMU_INT_STATE_REG** <a id=PMU_INT_STATE_REG></a>
PMU_INT_STATE_REG is the interrupt state register
offset Address: 0x00ac Total reset value: 0x0

|Bits | Access | Name | Description | Reset|
|-----|--------|------|-------------|------|
|[31:14]| --| Reserved|||
|[13   ]|RO|rtc_alarm_int_state|1: rtc alarm interrupt inputs state; 0: NA|0x0|
|[12   ]|RO|rtc_tick_int_state |1: rtc tick interrupt input state; 0: NA|0x0|
|[11   ]|RO|int0_0_state       |1: int0 long press to power off interrupt triggered ; 0: NA|0x0|
|[10   ]|RO|int0_1_state       |1: int0 short press interrupt triggered ; 0: NA|0x0|
|[9    ]|RO|int0_2_state       |1: int0 edge/level press interrupt triggered ; 0: NA|0x0|
|[8    ]|RO|int1_0_state       |1: int1 edge number interrupt triggered ; 0: NA|0x0|
|[7    ]|RO|int1_1_state       |1: int1 edge/level interrupt triggered ; 0: NA|0x0|
|[6    ]|RO|int2_state         |1: int2 edge/level interrupt triggered ; 0: NA|0x0|
|[5    ]|RO|int3_state         |1: int3 edge/level interrupt triggered ; 0: NA|0x0|
|[4    ]|RO|Int4_state         |1: int4 edge/level interrupt triggered ; 0: NA|0x0|
|[3    ]|RO|Int5_state         |1: int5 edge/level interrupt triggered ; 0: NA|0x0|
|[2    ]|RO|Int6_state         |1: rtc alarm interrupt triggered ; 0: NA|0x0|
|[1    ]|RO|Int7_state         |1: rtl tick interrupt triggered ; 0: NA|0x0|
|[0    ]|RO|Int8_state         |1: int0 long press to poweroff interrupt triggered ; 0: NA|0x0|

## 14.6 WorkingFlow

### 14.6.1 Cold Reset Flow

<p align=center>

![](./pictures/pmu/pmu_cold_start_flow.png)
 <p align=left>

### 14.6.2 Working to low power and wake up flow

![](./pictures/pmu/pmu_restart.png)
