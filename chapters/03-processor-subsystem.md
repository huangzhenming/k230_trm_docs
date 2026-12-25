# 3 Processor Subsystem

&#8195; &#8195;The Processor Subsystem contains two CPUs, namely small core(cpu0_subsystem) and big core(cpu1_subsystem). Detailed descriptions of cpu0_subsystem and cpu1_subsystem will be introduced in the following chapters.

## 3.1 cpu0 subsystem

### 3.1.1 Overview

cpu0_subsystem is used to SoC system services, run LINUX OS.

### 3.1.2 Function Description

#### 3.1.2.1 Logical Block Diagram

[Figure 3-1-1](#Figure_3-1-1) Logical block diagram of the cpu0 subsystem
<a id=Figure_3-1-1></a>

![](./pictures/images/cpu0.png)

#### 3.1.2.2 Features

The cpu0_subsystem uses the T-head C908 processor, which has the following features:
1.Supports maximum 800 MHz working frequency.
2.Cpu contains floating-point units (FPUs).
3.L1 cache contains 32 KB instruction cache (I-cache) and 32 KB data cache (D-cache).
4.Integrates with 128 KB L2 cache.
5.Supports memory management unit (MMU).
6.Integrates with the interrupt controller (PLIC), which can process 208 interrupt external sources.
7.Supports the Joint Test Action Group (JTAG) debugging interface.
8.Supports WFI.
9.Supports T-head TEE(T-head Security extension).

### 3.1.3 Register Summary

#### 3.1.3.1 System Control Register

Table 3-1 Summary of RISC-V Standard Machine Mode Control Registers

| Offset <br>Address | Register                      | Description                                             |
|--------------------|-------------------------------|---------------------------------------------------------|
| 0xF11              | [MVENDORID](#cpu0_jump1)      | Supplier Number Register                                |
| 0xF12              | [MARCHID](#cpu0_jump2)        | Architecture Number Register                            |
| 0xF13              | [MIMPID](#cpu0_jump3)         | Machine mode hardware implementation number register    |
| 0xF14              | [MHARTID](#cpu0_jump4)        | Machine mode logical core number register               |
| 0xF15              | [MCONFIGPTR](#cpu0_jump5)     | Machine mode configuration data structure pointer       |
| 0x300              | [MSTATUS](#cpu0_jump6)        | Machine Mode Processor Status Register                  |
| 0x301              | [MISA](#cpu0_jump7)           | Machine Mode Processor Instruction Set Feature Register |
| 0x302              | [MEDELEG](#cpu0_jump8)        | Machine mode exception degradation control register     |
| 0x303              | [MIDELEG](#cpu0_jump9)        | Machine mode interrupt degradation control register     |
| 0x304              | [MIE](#cpu0_jump10)           | Machine mode interrupt enable control register          |
| 0x305              | [MTVEC](#cpu0_jump11)         | Machine mode vector base address register               |
| 0x306              | [MCOUNTEREN](#cpu0_jump12)    | Machine mode counter authorization control register     |
| 0x340              | [MSCRATCH](#cpu0_jump13)      | Machine mode exception temporary data backup register   |
| 0x341              | [MEPC](#cpu0_jump14)          | Machine mode exception retention program counter        |
| 0x342              | [MCAUSE](#cpu0_jump15)        | Machine mode abnormal event cause register              |
| 0x343              | [MTVAL]         | Machine mode exception event vector register                          |
| 0x344              | [MIP](#cpu0_jump17)           | Machine mode interrupt wait status register             |
| 0x30A              | [MENVCFG](#cpu0_jump18)       | Machine mode environment configuration register         |
| 0x3A0              | [PMPCFG0](#cpu0_jump19)       | Physical Memory Protection Configuration Register 0     |
| 0x3A2              | [PMPCFG2](#cpu0_jump19)       | Physical Memory Protection Configuration Register 2     |
| ⋯⋯...             | ...                           |                                                         |
| 0x3AE              | [PMPCFG14](#cpu0_jump19)      | Physical Memory Protection Configuration Register 14    |
| 0x3B0              | [PMPADDR0](#cpu0_jump22)      | Physical Memory Protection Base Address Register 0      |
| ⋯⋯...             | ...                           |                                                         |
| 0x3EF              | [PMPADDR63](#cpu0_jump22)     | Physical Memory Protection Base Address Register 63     |
| 0xB00              | [MCYCLE](#cpu0_jump24)        | Machine mode cycle counter                              |
| 0xB02              | [MINSTRET](#cpu0_jump25)      | Machine mode retirement instruction counter             |
| 0xB03              | [MHPMCOUNTER3](#cpu0_jump26)  | Machine mode counter 3                                  |
| ⋯⋯...             | ...                           |                                                         |
| 0xB1F              | [MHPMCOUNTER31](#cpu0_jump26) | Machine mode counter 15                                 |
| 0x320              | [MCOUNTINHIBIT](#cpu0_jump28) | Machine mode count disable register                     |
| 0x323              | [MHPMEVENT3](#cpu0_jump29)    | Machine mode event selection register 3                 |
| ⋯⋯...             | ...                           |                                                         |
| 0x33F              | [MHPMEVENT31](#cpu0_jump29)   | Machine mode event selection register 31                |
| 0x7A0              | [TSELECT](#cpu0_jump31)       | Debug/trace trigger selection register                  |
| 0x7A1              | [TDATA1](#cpu0_jump32)        | Debug/Trace Trigger Data Register 1                     |
| 0x7A2              | [TDATA2](#cpu0_jump33)        | Debug/Trace Trigger Data Register 2                     |
| 0x7A3              | [TDATA3](#cpu0_jump34)        | Debug/Trace Trigger Data Register 3                     |
| 0x7A4              | [TINFO](#cpu0_jump35)         | Debug/Trace Trigger Information Register                |
| 0x7A5              | [TCONTROL](#cpu0_jump36)      | Debug/trace trigger control register                    |
| 0x7A8              | [MCONTEXT](#cpu0_jump37)      | Machine mode content register                           |
| 0x7B0              | [DCSR](#cpu0_jump38)          | Debug mode control and status registers                 |
| 0x7B1              | [DPC](#cpu0_jump39)           | Debug mode program counter                              |
| 0x7B2              | [DSCRATCH0](#cpu0_jump40)     | Debug mode temporary data backup register 0             |
| 0x7B3              | [DSCRATCH1](#cpu0_jump41)     | Debug mode temporary data backup register 1             |

Table 3-2 Summary of RISC-V Standard Super User Mode Control Registers

| Offset <br>Address | Register                   | Description                                                    |
|--------------------|----------------------------|----------------------------------------------------------------|
| 0x100              | [SSTATUS](#cpu0_jump50)    | Super User Mode Processor Status Register                      |
| 0x104              | [SIE](#cpu0_jump51)        | Super User Mode Interrupt Enable Control Register              |
| 0x105              | [STVEC](#cpu0_jump52)      | Super user mode vector base address register                   |
| 0x106              | [SCOUNTEREN](#cpu0_jump53) | Super User Mode Counter Enable Control Register                |
| 0x10A              | [SENVCFG](#cpu0_jump54)    | Super User Mode Environment Configuration Register             |
| 0x140              | [SSCRATCH](#cpu0_jump55)   | Super user mode exception temporary data backup register       |
| 0x141              | [SEPC](#cpu0_jump56)       | Superuser mode exception retention program counter             |
| 0x142              | [SCAUSE](#cpu0_jump57)     | Super User Mode Exception Event Cause Register                 |
| 0x143              | [STVAL]                    | Superuser mode exception event vector register                 |
| 0x144              | [SIP](#cpu0_jump59)        | Super User Mode Interrupt Waiting Status Register              |
| 0x14D              | [STIMECMP](#cpu0_jump60)   | Super User Mode Timer Interrupt Compare Value Register         |
| 0x180              | [SATP](#cpu0_jump61)       | Super User Virtual Address Translation and Protection Register |
| 0x5A8              | [SCONTEXT](#cpu0_jump62)   | Super User Mode Content Register                               |

Table 3-3 Summary of RISC-V Standard User Mode Control Registers

| Offset <br>Address | Register                      | Description                                                   |
|--------------------|-------------------------------|---------------------------------------------------------------|
| 0x001              | [FFLAGS](#cpu0_jump70)        | Floating point exception accumulation status register         |
| 0x002              | [FRM](#cpu0_jump71)           | Floating-point dynamic rounding mode control register         |
| 0x003              | [FCSR](#cpu0_jump72)          | Floating point control status register                        |
| 0xC00              | [CYCLE](#cpu0_jump73)         | User mode cycle counter                                       |
| 0xC01              | [TIME](#cpu0_jump74)          | User mode time counter                                        |
| 0xC02              | [INSTRET](#cpu0_jump75)       | User mode retirement command counter                          |
| 0xC03              | [HPMCOUNTER3](#cpu0_jump76)   | User mode counter 3                                           |
| ...                | ...                           |                                                               |
| 0xC1F              | [HPMCOUNTER31](#cpu0_jump76)  | User mode counter 31                                          |
| 0xC80              | [CYCLEH]                      | The high 32 bits of the cycle, which exists only under RV32   |
| 0xC81              | [TIMEH]                       | The high 32 bits of time, which exists only under RV32        |
| 0xC82              | [INSTRETH]                    | The high 32 bits of instret, which exists only under RV32     |
| 0xC83              | [HPMCOUNTER3H]                | The high 32 bits of hpmcounter3, which exists only under RV32 |
| ...                | ...                           |                                                               |
| 0xC9F              | [HPMCOUNTER31H]               | The higher 32 bits of hpmcounter31 exist only under RV32      |
| 0x008              | [VSTART](#cpu0_jump83)        | Vector start position register                                |
| 0x009              | [VXSAT](#cpu0_jump84)         | Fixed point overflow flag bit register                        |
| 0x00A              | [VXRM](#cpu0_jump85)          | Fixed-point rounding mode register                            |
| 0x00F              | [VCSR]                        | Vector control and status registers                           |
| 0xC20              | [VL](#cpu0_jump87)            | Vector length register                                        |
| 0xC21              | [VTYPE](#cpu0_jump88)         | Vector data type register                                     |
| 0xC22              | [VLENB](#cpu0_jump89)         | Vector width in bytes                                         |

#### 3.1.3.2 Extended Control Register

Table 3-4 Summary of C908 Extended Machine Mode Control Registers

| Register number | Name                          | Description                                           |
|-----------------|-------------------------------|-------------------------------------------------------|
| 0x7C0           | [MXSTATUS](#cpu0_jump90)      | Machine Mode Extended Status Register                 |
| 0x7C1           | [MHCR](#cpu0_jump91)          | Machine mode hardware configuration register          |
| 0x7C2           | [MCOR](#cpu0_jump92)          | Machine mode hardware operation register              |
| 0x7C3           | [MCCR2](#cpu0_jump93)         | Machine mode L2C ache control register                |
| 0x7C4           | [MCER2](#cpu0_jump94)         | Machine mode L2Cache ECC register                     |
| 0x7C5           | [MHINT](#cpu0_jump95)         | Machine mode implicit operation register              |
| 0x7C7           | [MRVBR](#cpu0_jump96)         | Machine mode reset vector base address register       |
| 0x7C8           | [MCER](#cpu0_jump97)          | Machine mode L1Cache ECC register                     |
| 0x7C9           | [MCOUNTERWEN](#cpu0_jump98)   | Super User Mode Counter Write Enable Register         |
| 0x7CA           | [MCOUNTERINTEN](#cpu0_jump99) | Machine mode event interrupt enable register          |
| 0x7CB           | [MCOUNTEROF](#cpu0_jump100)   | Overflow annotation register on machine mode events   |
| 0x7F0           | [MHPMCR]                      | Performance Monitoring Control Register               |
| 0x7F1           | [MHPMSR](#cpu0_jump102)       | Performance Monitor Start Trigger Register            |
| 0x7F2           | [MHPMER](#cpu0_jump102)       | Performance monitoring termination trigger register   |
| 0x7F5           | [MZONEID](#cpu0_jump104)      | zoneid register                                       |
| 0x7F6           | [MLLCPID](#cpu0_jump105)      | Last-level cache fine-grained ID register             |
| 0x7F7           | [ML2WP](#cpu0_jump106)        | L2 cache fine-grained backfill configuration register |
| 0x7D2           | [MCINS](#cpu0_jump107)        | Machine Mode C ache Instruction Register              |
| 0x7D3           | [MCINDEX](#cpu0_jump108)      | Machine Mode Cache Access Index Register              |
| 0x7D4           | [MCDATA0](#cpu0_jump109)      | Machine mode Ca che Data register 0                   |
| 0x7D5           | [MCDATA1](#cpu0_jump109)      | Machine mode Ca che Data register 1                   |
| 0x7D6           | [MEICR](#cpu0_jump111)        | L1Cache hardware error injection register             |
| 0x7D7           | [MEICR2](#cpu0_jump112)       | L2Cache hardware error injection register             |
| 0x7D8           | [MBEADDR](#cpu0_jump113)      | L1 LD BUS ERR Address Register                        |
| 0xFC0           | [MCPUID](#cpu0_jump114)       | Machine mode processor model register                 |
| 0xFC1           | [MAPBADDR](#cpu0_jump115)     | On-chip bus base address                              |
| 0x7F3           | [MSMPR](#cpu0_jump116)        | Snoop Listening Enable Register                       |
| 0xFE0           | [MHALTCAUSE](#cpu0_jump117)   | HALT Cause Register                                   |
| 0xFE1           | [MDBGINFO](#cpu0_jump118)     | Debug Information Register                            |
| 0xFE2           | [MPCFIFO](#cpu0_jump119)      | pcfifo registers                                      |
| 0xFE3           | [MDBGINFO2](#cpu0_jump120)    | Debug information register 2                          |

Table 3-5 Summary of C908 Extended Super User Mode Control Registers

| Offset <br>Address | Register                       | Description                                                          |
|--------------------|--------------------------------|----------------------------------------------------------------------|
| 0x5C0              | [SXTATUS]                      | Super User Mode Extended Status Register                             |
| 0x5C1              | [SHCR](#cpu0_jump131)          | Super User Mode Hardware Control Register                            |
| 0x5C2              | [SCER2](#cpu0_jump132)         | Super User Mode L2Cache ECC Register                                 |
| 0x5C3              | [SCER](#cpu0_jump133)          | Super user mode L1Cache ECC register                                 |
| 0x5C4              | [SCOUNTERINTEN](#cpu0_jump134) | Super User Mode Event Interrupt Enable Register                      |
| 0x5C5              | [SCOUNTEROF](#cpu0_jump135)    | Overflow annotation register on superuser mode events                |
| 0x5C8              | [SHPMINHIBIT]                  | Super User Mode Time Disable Count Register                          |
| 0x5C9              | [SHPMCR](#cpu0_jump137)        | Super User Mode Performance Monitoring Control Register              |
| 0x5CA              | [SHPMSR](#cpu0_jump138)        | Super user mode monitoring start trigger register                    |
| 0x5CB              | [SHPMER](#cpu0_jump138)        | Super user mode monitoring termination trigger register              |
| 0x5CC              | [SLLCPID](#cpu0_jump140)       | Superuser mode end-level cache fine-grained ID register              |
| 0x5CD              | [SL2WP](#cpu0_jump141)         | Superuser mode L2 cache fine-grained backfill configuration register |
| 0x5CE              | [SBEADDR](#cpu0_jump142)       | Super User Mode L1 LD BUS ERR Address Register                       |
| 0x5E0              | [SCYCLE](#cpu0_jump143)        | Super User Mode Cycle Counter                                        |
| ...                | ...                            |                                                                      |
| 0x5FF              | [SHPMCOUNTER31](#cpu0_jump144) | Super User Mode Counter 31                                           |
| 0x9C0              | [SMIR](#cpu0_jump145)          | Super User Mode MMU Index Register                                   |
| 0x9C1              | [SMEL](#cpu0_jump146)          | Super User Mode MMU EntryLo Register                                 |
| 0x9C2              | [SMEH](#cpu0_jump147)          | Super User Mode MMU EntryHi Register                                 |
| 0x9C3              | [SMCIR](#cpu0_jump148)         | Super User Mode MMU Control Register                                 |

Table 3-6 Summary of C908 Extended User Mode Control Registers

| Offset <br>Address | Register | Description          |
|--------------------|----------|----------------------|
| 0x800              | [fxcr](#cpu0_jump150)     | User Mode Extended Floating Point Control Register |

#### 3.1.3.3 CLIC Register

Base Addr:0x0f_0000_0000
Table 3-7 Summary of C908 CLIC Registers

| Offset <br>Address | Register                    | Description      |
|--------------------|-----------------------------|------------------|
| 0x4000000          | [MSIP0](#cpu0_jump160)      | Core 0 Machine mode software interrupts |
| 0x4000004          | [MSIP1]                     | Core 1 Machine mode software interrupts |
| ...                | ...                         | ...              |
| 0x4000000+4*n      | [MSIPN](#cpu0_jump162)      | n=hart_id, n<256 |
| 0x4004000          | [MTIMECMPL0](#cpu0_jump163) | Core 0 Machine mode clock timer,Compare Value Register (low 32 bits)  |
| 0x4004004          | [MTIMECMP0](#cpu0_jump164)  | Core 0 Machine mode clock timer,Compare Value Register (high 32 bits) |
| 0x4004008          | [MTIMECMPL1]                | Core 1 Machine mode clock timer,Compare Value Register (low 32 bits)  |
| 0x400400c          | [MTIMECMP1]                 | Core 1 Machine mode clock timer,Compare Value Register (high 32 bits) |
| ...                | ...                         | ...              |
| 0x4004000+8*n      | [MTIMECMPLN]                | n=hart_id, n<256 |
| 0x4004000+8*n+4    | [MTIMECMPN]                 | n=hart_id, n<256 |
| 0x400bff8          | [MTIME](#cpu0_jump169)      | Machine Mode Clock Timer |
| 0x400bffc          | [MTIMEH](#cpu0_jump170)     | Machine Mode Clock Timer |
| 0x400c000          | [SSIP0](#cpu0_jump171)      | Core 0 super user mode software interruption |
| ...                | ...                         | ...              |
| 0x400c000+4*n      | [SSIPN]                     | n=hart_id, n<256 |
| 0x400d000          | [STIMECMPL0]                | "Core 0 Super User Mode Clock Timer Comparison Value Register (lower 32 bits)"   |
| 0x400d004          | [STIMECMPH0]                | "Core 0 Super User Mode Clock Timer Comparison Value Register (high 32 bits)"    |
| 0x400d000+8*n      | [STIMECMPLN]                | n=hart_id, n<256 |
| 0x400d000+8*n+4    | [STIMECMPHN]                | n=hart_id, n<256 |
| 0x400fff8          | [STIMEL]                    | Super user mode clock timer |
| 0x400fffc          | [STIMEH]                    | Super user mode clock timer |

#### 3.1.3.4 PLIC Register

Base Addr:0x0f_0000_0000
Table 3-8 Summary of C908 PLIC Registers

| Offset <br>Address       | Register                       | Description                                                   |
|--------------------------|--------------------------------|---------------------------------------------------------------|
| 0x0000004                | [PLIC_PRIO1](#cpu0_jump179)    | Interrupt source 1 priority configuration register            |
| 0x0000008                | [PLIC_PRIO2](#cpu0_jump179)    | Interrupt source 2 priority configuration register            |
| ...                      | ...                            | ...      |
| 0x0000FFC                | [PLIC_PRIO1023](#cpu0_jump179) | Interrupt source 1023 priority configuration register         |
| 0x0001000                | [PLIC_IP0](#cpu0_jump182)      | "Interruption No. 1~31 Interrupt Wait Register"               |
| ...                      | ...                            | ...      |
| 0x000107C                | [PLIC_IP31](#cpu0_jump182)     | Interruption No. 992 ～ 1023Interrupt Wait Register           |
| 0x0002000                | [PLIC_H0_MIE0](#cpu0_jump184)  | Core 0 1~31 machine mode interrupt enable register            |
| ...                      | ...                            | ...      |
| 0x000207C                | [PLIC_H0_MIE31](#cpu0_jump184) | Core 0 992 ～ 1023 machine mode interrupt enable register     |
| 0x01FFFFC                | [PLIC_CTRL](#cpu0_jump186)     | PLIC authority control register                               |
| 0x0200000                | [PLIC_H0_MTH](#cpu0_jump187)   | Core 0 machine mode interrupt threshold register              |
| 0x0200004                | [PLIC_H0_MCL](#cpu0_jump188)   | Core 0 machine mode interrupt response/completion register    |
| 0x0201000                | [PLIC_H0_STH](#cpu0_jump189)   | Core 0 superuser mode interrupt threshold register            |
| 0x0201004                | [PLIC_H0_SCLA](#cpu0_jump190)  | Core 0 super user mode interrupt response/completion register |

### 3.1.4 Register Description

#### 3.1.4.1 System Control Register

<span id = "cpu0_jump1">MVENDORID</span><br>
The Machine Mode Vendor Number Register (MVENDORID) stores the vendor number information for Pinto Semiconductor Ltd. and is currently undefined with an all-zero value.
The bit length of this register is 64 bits, and the read/write permission of the register is machine mode read-only, i.e., both non-machine mode access and machine mode write operation access will result in an illegal instruction exception.
<br>Offset:0xF11  Total Reset Value:0x5b7

<span id = "cpu0_jump2">MARCHID</span><br>
The Machine Mode Architecture Number Register (MARCHID) stores the architecture number of the processor core and is used to store the internal number of the Pinto Semiconductor Ltd. product, whose reset value is determined by the product itself.
The bit length of this register is 64 bits, and the read/write permission of the register is machine mode read-only, i.e. both non-machine mode access and machine mode write operation access will result in an illegal instruction exception.
<br>Offset:0xF12  Total Reset Value:0x8000_0000_0914_0d00

<span id = "cpu0_jump3">MIMPID</span><br>
The Machine Mode Hardware Implementation Number Register (MIMPID) stores the hardware implementation number of the processor core.
The bit length of this register is 64 bits, and the read/write permission of the register is machine mode read-only, i.e. both non-machine mode access and machine mode write operation access will result in an illegal instruction exception.
<br>Offset:0xF13  Total Reset Value:0x5_0000

<span id = "cpu0_jump4">MHARTID</span><br>
The Machine Mode Logical Core Number Register (MHARTID) stores the hardware logical core number of the processor core.
The bit length of this register is 64 bits, and the read/write permission of the register is machine mode read-only, i.e. both non-machine mode access and machine mode write operation access will result in an illegal instruction exception.
<br>Offset:0xF14  Total Reset Value:0x0

<span id = "cpu0_jump5">MCONFIGPTR</span><br>
The machine mode configuration data structure pointer (MCONFIGPTR) stores the physical address corresponding to the configuration data structure. When the value of this register is 0, it means that no such data structure exists.
The bit length of this register is 64 bits, and the read/write permission of the register is machine mode read-only, i.e. both non-machine mode access and machine mode write operation access will result in an illegal instruction exception.
<br>Offset:0xF15  Total Reset Value:0x0

<span id = "cpu0_jump6">MSTATUS</span><br>
The Machine Mode Processor Status Register (MSTATUS) stores the status and control information of the processor in machine mode, including global interrupt valid bits, exception reserved interrupt valid bits, exception reserved privileged mode bits, etc.
<br>Offset:0x300  Total Reset Value:0x0000_0022_0000_1900

| Bits  | Access | Name     | Description | Reset |
|-------|--------|----------|-------------|-------|
| 63    | R/W    | SD       | SD-floating point, vector and extended cell dirty state sum bits.<br>When SD=1, it means that the floating point or vector or extension unit is in dirty state.<br>When SD=0, it means that the floating point and vector and expansion cells are not in the dirty state. | 0x0   |
| 62:36 | R      | RESERVED | RESERVED    | 0x0   |
| 35:34 | R      | SXL      | register bit width.<br>means that the bit width of the register is 64bit in the S state. | 0x2   |
| 33:32 | R      | UXL      |  means that the bit width of the register is 64bit in the U state.  | 0x2   |
| 31:25 | R      | RESERVED | RESERVED    | 0x0   |
| 24:23 | R      | RESERVED | RESERVED    | 0x0   |
| 22    | R/W    | TSR      | trap sret.<br>When TSR=1, the super user mode executes the sret instruction and generates an illegal instruction exception.<br>When TSR=0, the sret command is allowed to be executed in superuser mode. | 0x0   |
| 21    | R/W    | TW       | Timeout Waiting.<br>When TW=1, the super user mode executes the low power instruction wfi, generating an illegal instruction exception.<br>When TW=0, the super user mode executes the low power command wfi. | 0x0   |
| 20    | R/W    | TVM      | Trap Virtual Memory.<br>When TVM=1, super user mode reads and writes satp control registers and executes sfence instruction, generating illegal instruction exception.<br>When TVM=0, the super user mode can read and write satp control registers and execute the sfence instruction. | 0x0   |
| 19    | R/W    | MXR      |  Allow load requests to access memory space marked as executable.<br>When MXR=1, the load request is allowed to access the virtual memory space marked as executable or readable.<br>When MXR=0, the load request is allowed to access only the virtual memory space marked as readable. | 0x0   |
| 18    | R/W    | SUM      | Allows access to U-state virtual memory space in superuser mode.<br>When SUM=1, load, store, and fetch requests in superuser mode can access the virtual memory space marked as user state.<br>When SUM=0, load, store, and fetch requests in superuser mode do not have access to virtual memory space marked as user state. | 0x0   |
| 17    | R/W    | MPRV     | Modified Privilege Mode.<br>When MPRV=1, load and store requests are executed according to the privileged state in the MPP.<br>When MPRV=0, load and store requests are executed according to the privileged mode the processor is currently in.   | 0x0   |
| 16:15 | R/W    | XS       | Expansion cell status bit   | 0x0   |
| 14:13 | R/W    | FS       | Floating point unit status bits.<br>Based on the floating point status bits, you can determine whether the floating point related registers need to be saved when the context is switched.<br>When FS is 2'b00, the floating point unit is off, and accessing the floating point related registers at this time will generate an exception.<br>When FS is 2'b01, the floating-point unit is in the initialized state.<br>When FS is 2'b10, the floating-point unit is in the clean state.<br>When FS is 2'b11, the floating point unit is in the dirty state, indicating that the floating point register and control register have been modified. | 0x0   |
| 12:11 | R/W    | MPP      | Machine mode reserved privileged status bits.<br>This bit is used to save the privileged state of the processor before the machine mode enters the exception service procedure.<br>When MPP is 2'b00, it indicates that the processor is in user mode before entering the exception service procedure.<br>When the MPP is 2'b01, it indicates that the processor is in superuser mode before entering the exception service procedure.<br>When MPP is 2'b11, the processor is in machine mode before entering the exception service procedure; this bit will be reset to 2'b11. | 0x3   |
| 10:9  | R/W    | VS       | vector unit status bits.<br>Based on the vector status bits, you can determine whether the vector-related registers need to be saved when the context is switched.<br>When VS is 2'b00, the vector unit is off, and accessing the vector-related registers at this time will generate an exception.<br>When VS is 2'b01, the vector unit is in the initialized state.<br>When VS is 2'b10, the vector unit is in the clean state.<br>When VS is 2'b11, the vector unit is in the dirty state, indicating that the vector register and vector control register have been modified.<br>The VS bit is valid only when the vector execution unit is configured and is constant to 0 when not configured. | 0x1   |
| 8     | R/W    | SPP      | Superuser mode retains privileged status bits.<br>This bit is used to save the privileged state of the processor before it enters the exception service procedure in superuser mode.<br>When SPP is 2'b00, it indicates that the processor is in user mode before entering the exception service procedure.<br>When SPP is 2'b01, the processor is in super user mode before entering the exception service program; this bit will be reset to 2'b01. | 0x0   |
| 7     | R/W    | MPIE     | Machine mode reserved interrupt enable bit.<br>This bit is used to hold the value of the MIE bit before the processor responds to an interrupt in machine mode.<br>This bit is cleared by reset and is set to 1 when the processor exits the interrupt exception service routine. | 0x0   |
| 6     | R      | RESERVED | RESERVED    | 0x0   |
| 5     | R/W    | SPIE     | Super User Mode Reserved Interrupt Enable Bit.<br>This bit is used to store the value of the SIE bit before the processor responds to an interrupt in superuser mode. This bit is cleared by reset and is set to 1 when the processor exits the interrupt service program.   | 0x0   |
| 4     | R      | RESERVED | RESERVED    | 0x0   |
| 3     | R/W    | MIE      | Machine mode interrupt enable bit.<br> When MIE is 0, the machine mode interrupt is invalid.<br>When MIE is 1, the machine mode interrupt is active.<br>This bit is cleared by reset and is cleared when the processor responds to an interrupt in machine mode; it is set to the value of MPIE when the processor exits the interrupt service program. | 0x0   |
| 2     | R      | RESERVED | RESERVED    | 0x0   |
| 1     | R/W    | SIE      | Super User Mode Interrupt Enable bit.<br>When the SIE is 0, the superuser interrupt is invalid.<br>When the SIE is 1, the superuser interrupt is active. | 0x0   |
| 0     | R      | RESERVED | RESERVED    | 0x0   |

<span id = "cpu0_jump7">MISA</span><br>
The Machine Mode Processor Instruction Set Characteristics Register (MISA) stores the instruction set architectural characteristics supported by the processor.
The bit length of this register is 64 bits, and the read/write permission of the register is machine-mode read/write, i.e., any non-machine mode access will result in an illegal instruction exception.
<br>Offset:0x301  Total Reset Value:0x8000_0000_00b4_112f

<span id = "cpu0_jump8">MEDELEG</span><br>
The Machine Mode Exception Degradation Control Register (MEDELEG) can degrade exceptions that occur in Super User and User modes to Super User mode responses.
The MEDELEG low 16 bits correspond to the exception vector table, and you can choose which exceptions to demote to the superuser mode response.
The bit length of this register is 64 bits, and the read/write permission of the register is machine-mode read/write, i.e., any non-machine mode access will result in an illegal instruction exception.
<br>Offset:0x302  Total Reset Value:0x0

<span id = "cpu0_jump9">MIDELEG</span><br>
The Machine Mode Interrupt Degradation Control Register (MIDELEG) can degrade a super user mode interrupt to a super user mode response.
<br>Offset:0x303  Total Reset Value:0x0000_0000_0000_0000

| Bits  | Access | Name        | Description | Reset |
|-------|--------|-------------|-------------|-------|
| 63:18 | R      | RESERVED    | RESERVED    | 0x0   |
| 17    | R/W    | MOIE_DELLEG |             | 0x0   |
| 16    | R/W    | MCIE_DELEG  |             | 0x0   |
| 15:10 | R      | RESERVED    | RESERVED    | 0x0   |
| 9     | R/W    | SEIE_DELLEG |             | 0x0   |
| 8:6   | R      | RESERVED    | RESERVED    | 0x0   |
| 5     | R/W    | STIE_DELEG  |             | 0x0   |
| 4:2   | R      | RESERVED    | RESERVED    | 0x0   |
| 1     | R/W    | SSIE_DELLEG |             | 0x0   |
| 0     | R      | RESERVED    | RESERVED    | 0x0   |

<span id = "cpu0_jump10">MIE</span><br>
The machine mode interrupt enable control register (MIE) is used to control the enable and mask of different interrupt types. The bit length of this register is 64 bits and the read/write permission of the register is machine mode readable and writable, i.e. any non-machine mode access will result in an illegal instruction exception.
<br>Offset:0x304  Total Reset Value:0x0000_0000_0000_0000

| Bits  | Access | Name     | Description | Reset |
|-------|--------|----------|-------------|-------|
| 63:18 | R      | RESERVED | RESERVED    | 0x0   |
| 17    | R/W    | MOIE     | Machine mode event counter overflow interrupt enable bit.<br>When MOIE is 0, the machine mode counter overflow interrupt is invalid.<br>When MOIE is 1, the machine mode counter overflow interrupt is valid. | 0x0   |
| 16    | R/W    | MCIE     | Machine mode ECC interrupt enable bit.<br>When MCIE is 0, the machine mode ECC interrupt is invalid.<br>When MCIE is 1, the machine mode ECC interrupt is active.                                             | 0x0   |
| 15:12 | R      | RESERVED | RESERVED    | 0x0   |
| 11    | R/W    | MEIE     | Machine mode external interrupt enable bit.<br>When MEIE is 0, the machine mode external interrupt is invalid.<br>When MEIE is 1, the machine mode external interrupt is valid.                               | 0x0   |
| 10    | R      | RESERVED | RESERVED    | 0x0   |
| 9     | R/W    | SEIE     | Super User Mode External Interrupt Enable bit.<br>When SEIE is 0, the super user mode external interrupt is invalid.<br>When SEIE is 1, the Super User Mode external interrupt is valid.                      | 0x0   |
| 8     | R      | RESERVED | RESERVED    | 0x0   |
| 7     | R/W    | MTIE     | Machine Mode Timer Interrupt Enable bit.<br>When MTIE is 0, the machine mode timer interrupt is invalid.<br>When MTIE is 1, the machine mode timer interrupt is active.                                       | 0x0   |
| 6     | R      | RESERVED | RESERVED    | 0x0   |
| 5     | R/W    | STIE     | Super User Mode Timer Interrupt Enable bit.<br>When STIE is 0, the Super User Mode timer interrupt is invalid.<br>When STIE is 1, the Super User Mode Timer external interrupt is valid.                      | 0x0   |
| 4     | R      | RESERVED | RESERVED    | 0x0   |
| 3     | R/W    | MSIE     | Machine mode software interrupt enable bit.<br>When MSIE is 0, the machine mode software interrupt is invalid.<br>When MSIE is 1, the machine mode software interrupt is active.                              | 0x0   |
| 2     | R      | RESERVED | RESERVED    | 0x0   |
| 1     | R/W    | SSIE     | Super User Mode Software Interrupt Enable bit.<br>When SEIE is 0, the Super User Mode software external interrupt is invalid.<br>When SEIE is 1, the Super User Mode software external interrupt is valid.    | 0x0   |
| 0     | R      | RESERVED | RESERVED    | 0x0   |

<span id = "cpu0_jump11">MTVEC</span><br>
he machine mode vector base address register (MTVEC) is used to configure the entry address of the exception service program.
The bit length of this register is 64 bits, and the read/write permission of the register is machine-mode read/write, i.e., any non-machine mode access will result in an illegal instruction exception.
<br>Offset:0x305  Total Reset Value:0x0000_0000_0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| 63:2 | R/W    | base | vector base address bits.<br>The vector base address bit indicates the high 62 bits of the exception service program entry address, which is stitched 2'b00 to obtain the exception service program entry address. This bit will be cleared by reset.              | 0x0   |
| 1:0  | R/W    | mode | vector entry mode bit.<br>When MODE[1:0] is 2'b00, both exceptions and interrupts use the BASE address as the exception entry address.<br>When MODE[1:0] is 2'b01, the exception uses the BASE address as the entry address and the interrupt uses BASE + 4*cause. |0x0   |

<span id = "cpu0_jump12">MCOUNTEREN
Machine mode counter access authorization register.
<br>Offset:0x306  Total Reset Value:0x

<span id = "cpu0_jump13">MSCRATCH
The Machine Mode Exception Temporary Data Backup Register (MSCRATCH) is used by the processor to backup temporary data in the exception service routine. It is generally used to store the entry pointer value of the machine mode local context space.
<br>Offset:0x340  Total Reset Value:0x0

<span id = "cpu0_jump14">MEPC</span><br>
The Machine Mode Exception Hold Program Counter (MEPC) is used to store the program counter value (i.e., the PC value) when a program exits from an exception service routine.
<br>Offset:0x341  Total Reset Value:0x0

<span id = "cpu0_jump15">MCAUSE</span><br>
The Machine Mode Exception Event Vector Register (MCAUSE) is used to store the vector number of the exception event that triggered the exception and is used to process the corresponding event in the exception service program.
<br>Offset:0x342  Total Reset Value:0x0000_0000_0000_0000

| Bits | Access | Name           | Description  | Reset |
|------|--------|----------------|--------------|-------|
| 63   | R/W    | interrupt      | Interrupt flag bit.<br>When the Interrupt bit is 0, it means that the source of the triggered exception is not an interrupt, and the Exception Code is resolved according to the exception.<br>When the Interrupt bit is 1, it means that the source of the exception is an interrupt and the Exception Code is resolved according to the interrupt. | 0x0   |
| 62:5 | R      | RESERVED       | RESERVED     | 0x0   |
| 4:0  | R/W    | Exception code | Exception vector number bit.<br>When the processor enters an exception, the exception vector bits are updated to the corresponding values of the exception source.               | 0x0   |

<span id = "cpu0_jump17">MIP</span><br>
The Machine Mode Interrupt Waiting Status Register (MIP) is used to store the processor's interrupt waiting status. When the processor has a situation where an interrupt cannot be responded to immediately, the corresponding bit in the MIP register will be set. Write the MSIP and SSIP registers in CLINT to start the corresponding interrupt, and after the interrupt is valid, the corresponding bit in MIP can be used as MSIP bit.and SSIP bit for querying.
The bit length of this register is 64 bits, and the read/write permission of the register is machine-mode read/write, i.e., any non-machine mode access will result in an illegal instruction exception.
<br>Offset:0x344  Total Reset Value:0x0000_0000_0000_0000

| Bits  | Access | Name     | Description                   | Reset |
|-------|--------|----------|-------------------------------|-------|
| 63:18 | R      | RESERVED | RESERVED                      | 0x0   |
| 17    | R/W    | MOIP     | Machine mode event counter overflow interrupt wait bit.<br>When MOIP is 0, the processor currently has no machine mode counter overflow interrupts in the waiting state.<br>When MOIP is 1, the processor currently has a machine mode counter overflow interrupt in the wait state. | 0x0   |
| 16    | R/W    | MCIP     | Machine mode ECC interrupt wait bit.<br>When MCIP is 0, the processor currently has no machine mode ECC interrupts in the waiting state.<br>When MCIP is 1, the processor currently has a machine mode ECC interrupt in the waiting state.                                           | 0x0   |
| 15:12 | R      | RESERVED | RESERVED                      | 0x0   |
| 11    | R/W    | MEIP     |  External Interrupt Waiting Bit.<br>When MEIP is 0, the processor currently has no machine mode external interrupts in the waiting state.<br>When MEIP is 1, the processor currently has a machine mode external interrupt in the waiting state.                                     | 0x0   |
| 10    | R      | RESERVED | RESERVED                      | 0x0   |
| 9     | R/W    | SEIP     | Super User Mode External Interrupt Waiting Bit.<br>When SEIP is 0, the processor currently has no super user mode external interrupts in the waiting state.<br>When SEIP is 1, the processor currently has a super user mode external interrupt in the wait state.                   | 0x0   |
| 8     | R      | RESERVED | RESERVED                      | 0x0   |
| 7     | R/W    | MTIP     | Machine mode timer interrupt wait bit.<br>When MTIP is 0, the processor currently has no machine mode timer interrupts in the waiting state.<br>When MTIP is 1, the processor currently has a machine mode timer interrupt in the waiting state.                                     | 0x0   |
| 6     | R      | RESERVED | RESERVED                      | 0x0   |
| 5     | R/W    | STIP     | Super User Mode Timer Interrupt Wait bit.<br>When STIP is 0, the processor currently has no super user mode timer interrupts in the waiting state.<br>When STIP is 1, the processor currently has a super user mode timer interrupt in the waiting state.                            | 0x0   |
| 4     | R      | RESERVED | RESERVED                      | 0x0   |
| 3     | R      | MSIP     | Machine mode software interrupt wait bit.<br>When MSIP is 0, the processor currently has no machine mode software interrupts in the waiting state.<br>When MSIP is 1, the processor currently has a machine mode software interrupt in the waiting state. This bit is read-only.     | 0x0   |
| 2     | R      | RESERVED | RESERVED                      | 0x0   |
| 1     | R      | SSIP     | Super User Mode Software Interrupt Waiting Bit.<br>When SSIP is 0, the processor currently has no superuser mode software interrupts in the waiting state.<br>When SSIP is 1, the processor currently has a superuser mode software interrupt in the waiting state.                  | 0x0   |
| 0     | R      | RESERVED | RESERVED                      | 0x0   |

<span id = "cpu0_jump18">MENVCFG</span><br>
The machine mode environment configuration register (MENVCFG) is used to control the features in the execution environment when it is below machine mode.
<br>Offset:0x30A  Total Reset Value:0x0000_0000_0000_0000

| Bits | Access | Name     | Description | Reset |
|------|--------|----------|----------|-------|
| 63   | R/W    | STCE     |  Super User Mode Timer Interrupt Compare Value Register (STIMECMP) function enable bit.<br>•When  STCE  is  0  When STCE is 0, CLINT  The Super User Mode Timer interrupt is generated when the Super User Mode Timer Compare Value Register High/Low (STIMECMPH/STIMECMPL) in the interrupt controller is less than or equal to the system timer.<br>STIMECMPH/STIMECMPL are memory address mapping registers.<br>•When STCE is 1, the Super User Mode Timer Interrupt Compare Value Register (STIMECMP) is less than or equal to the System Timer to generate a Super User Mode Timer Interrupt. STIMECMP is the CSR register. | 0x0   |
| 62:1 | R      | RESERVED | RESERVED   | 0x0   |
| 0    | R/W    | FIOM     | IO fence contains memory access.<br>For the RV standard definition, with menvcfg.FIOM = 1, IO sync requests below machine mode need to also include memory RW sync.<br>Note: All fence synchronization to IO in the Xantra C908 will include RW synchronization, so it is no longer controlled by this bit. Regardless of the value of this bit, the IO<br>The fence sync will include the RW sync.     | 0x0   |

<span id = "cpu0_jump19">PMPCFG0~PMPCFG14</span><br>
The Machine Mode Physical Memory Protection Configuration Register (PMPCFG) is used to configure the access rights, address matching mode of physical memory.
<br>Offset:0x3A0~0x3AE  Total Reset Value:0x0000_0000_0000_0000

| Bits  | Access | Name       | Description       | Reset |
|-------|--------|------------|-------------------|-------|
| 63:56 | R/W    | entry7_cfg | The physical memory protection setting register provides permission settings for PMP table entries.  | 0x0   |
| 55:48 | R/W    | entry6_cfg | The physical memory protection setting register provides permission settings for PMP table entries.  | 0x0   |
| 47:40 | R/W    | entry5_cfg | The physical memory protection setting register provides permission settings for PMP table entries.  | 0x0   |
| 39:32 | R/W    | entry4_cfg | The physical memory protection setting register provides permission settings for PMP table entries.  | 0x0   |
| 31:24 | R/W    | entry3_cfg | The physical memory protection setting register provides permission settings for PMP table entries.  | 0x0   |
| 23:16 | R/W    | entry2_cfg | The physical memory protection setting register provides permission settings for PMP table entries.  | 0x0   |
| 15:8  | R/W    | entry1_cfg | The physical memory protection setting register provides permission settings for PMP table entries.  | 0x0   |
| 7:0   | R/W    | entry0_cfg | The physical memory protection setting register provides permission settings for PMP table entries.  | 0x0   |

<span id = "cpu0_jump22">PMPADDR0~PMPADDR63</span><br>
The machine mode physical memory address register (PMPADDR) is used to configure the address interval of each table entry of physical memory.<br>Offset:0x3B0~0x3EF  Total Reset Value:0x0000_0000_0000_0000

| Bits  | Access | Name     | Description                  | Reset |
|-------|--------|----------|------------------------------|-------|
| 63:38 | R      | RESERVED | RESERVED                     | 0x0   |
| 37:9  | R/W    |          | RISC-V stipulates that the PMP address register stores [39:2] bits of the physical address. Because the C908 PMP table entry granularity supports at least 4KB<br>Bit [8:0] will not be used for address authentication logic. | 0x0   |
| 8:0   | R      | RESERVED | RESERVED                     | 0x0   |

<span id = "cpu0_jump24">MCYCLE</span><br>
The machine mode cycle counter (MCYCLE) is used to store the number of cycles that the processor has executed. When the processor is in an execution state (i.e., not in a low-power state), the MCYCLE register is self-incrementing at each execution cycle.
<br>Offset:0xB00  Total Reset Value:0x0000_0000_0000_0000

<span id = "cpu0_jump25">MINSTRET</span><br>
The Machine Mode Retired Instruction Counter (MINSTRET) is used to store the number of instructions that the processor has retired. The MINSTRET register will self-increment the count for each instruction as it is retired.
<br>Offset:0xB02  Total Reset Value:0x0000_0000_0000_0000

<span id = "cpu0_jump26">MHPMCOUNTER3~MHPMCOUNTER31</span><br>
The machine mode event counter (MHPMCOUNTERn) is used to count events.
<br>Offset:0xB02~B1F  Total Reset Value:0x0000_0000_0000_0000

<span id = "cpu0_jump28">COUNTINHIBIT</span><br>
The machine mode inhibit count register (mcountinhibit) can disable the machine mode counter counting. When performance analysis is not required, turn off the counter to reduce the power consumption of the processor.
<br>Offset:0x320  Total Reset Value:0x0000_0000_0000_0000

| Bits | Access | Name     | Description                      | Reset |
|------|--------|----------|----------------------------------|-------|
| 31:3 | R/W    | MHPMn    | The mhpmcounter register prohibits counting bits:<br>0: Normal count<br>1: Suppress counting | 0x0   |
| 2    | R/W    | MIR      | The minstret register prohibits counting:<br>0: Normal count<br>1: Suppress counting         | 0x0   |
| 1    | R      | RESERVED | RESERVED                         | 0x0   |
| 0    | R/W    | MCY      | The mcycle register prohibits counting bits:<br>0: Normal count<br>1: Suppress counting      | 0x0   |

<span id = "cpu0_jump29">MHPMEVENT3~MHPMEVENT31</span><br>
The machine mode counter configuration register (MHPMEVENTn) is used to give the events selected for the machine mode event counter, mhpmevent3-31 and mhpmcounter3-31 correspond one to the other.
<br>Offset:0x323~0x33F  Total Reset Value:0x0000_0000_0000_0000

| Bits | Access | Name        | Description           | Reset |
|------|--------|-------------|-----------------------|-------|
| 63:0 | R/W    | event index | Index of performance monitoring events:<br>0: No event;<br>0x1~0xB4: performance monitoring events realized by hardware, see Table  for details;<br>>0xB4: Undefined performance monitoring event of hardware, used for software custom event. | 0x0   |

<span id = "cpu0_jump31">TSELECT</span><br>
The debug/trace trigger selection register (TSELECT) is used to select one of multiple triggers for the next read/write of that trigger's register.
<br>Offset:0x7A0  Total Reset Value:0x0000_0000_0000_0000

| Bits | Access | Name     | Description        | Reset |
|------|--------|----------|--------------------|-------|
| 63:4 | R      | RESERVED | RESERVED           | 0x0   |
| 3:0  | R/W    | SELECT   | Debug/Trace Trigger Selection.<br>Records the debug/trace trigger number that is currently selected. For example, to configure trigger number 2, SELECT writes 0x2. | 0x0   |

<span id = "cpu0_jump32">TDATA1</span><br>
Debug/trace trigger data register 1.
<br>Offset:0x7A1  Total Reset Value:0x0000_0000_0000_0000

| Bits  | Access | Name   | Description | Reset   |
|-------|--------|--------|-------------|---------|
| 63:60 | R/W    | TYPE   | debug/trace trigger type selection.<br>TYPE = 2, indicating that the current trigger type is mcontrol.<br>TYPE = 3, indicating that the current trigger type is icount.<br>TYPE = 4, indicating that the current trigger type is itrigger.<br>TYPE = 5, indicating that the current trigger type is etrigger. c908 supports two types of triggers.<br>1.mcontrol trigger, with the TYPE field hardwired to 0x2.<br>2.itrigger/etrigger/icount configurable triggers, with the TYPE field configurable as 0x3, 0x4, 0x5 and a reset value of 0x5. | 0x2/0x5 |
| 59    | R/W    | DEMODE | Controls write access to debug/trace trigger data register 123 (TDATA1/TDATA2/TDATA3).<br>When DEMODE is 0, debug mode and machine mode can be written to the debug/trace trigger data register.<br>When DEMODE is 1, only debug mode can write to the debug/trace trigger data register.                               | 0x0     |
| 58:0  | R/W    | DATA   | debug/trace trigger register 1 control.<br>The specific meaning of the DATA field is determined by the TYPE (see section 5.2 of the RISC-V debug spec v0.13.2 for a detailed description).               | 0x0     |

<span id = "cpu0_jump33">TDATA2</span><br>
Debug/trace trigger data register 2.
<br>Offset:0x7A2  Total Reset Value:0x0000_0000_0000_0000

| Bits | Access | Name | Description     | Reset |
|------|--------|------------------------|-------|
| 63:0 | R/W    | DATA | Debug/Trace Trigger Data Register 2 Data.<br>Used to set the trigger value, the exact meaning of which is determined by the TYPE field in TDATA1. | 0x0   |

<span id = "cpu0_jump34">TDATA3</span><br>
Debug/trace trigger data register 3.
<br>Offset:0x7A3  Total Reset Value:0x0000_0000_0000_0000

| Bits  | Access | Name     | Description | Reset |
|-------|--------|----------|-------------|-------|
| 63:51 | R/W    | MVALUE   |  Used to set the value of the machine mode content you wish to match.         | 0x0   |
| 50    | R/W    | MSELECT  |  When MSELECT is 0: Close the trigger machine pattern content matching        | 0x0   |
| 49:36 | R      | RESERVED |  When MSELECT is 1: This trigger can match the processor information when the machine mode content register (MCONTEXT) is equal to the trigger machine mode content match data (MVALUE).  | 0x0   |
| 35:2  | R/W    | SVALUE   |  Used to set the value of the superuser mode content that you want to match.  | 0x0   |
| 1:0   | R/W    | SSELECT  | When SSELECT is 0: Close the trigger super user mode content matching<br>When SSELECT is 1: This trigger can match the processor information when the Super User Mode Content Register (SCONTEXT) is equal to the trigger Super User Mode Content Matching Data (SVALUE).                 | 0x0   |

<span id = "cpu0_jump35">TINFO</span><br>
Debug/trace trigger data register 3.
<br>Offset:0x7A4  Total Reset Value:0x0000_0000_0000_0004

| Bits  | Access | Name     | Description | Reset             |
|-------|--------|----------|-------------|-------------------|
| 63:16 | R      | RESERVED | RESERVED    | 0x0               |
| 15:0  | R/W    | INFO     | A bit[n] of 1 means that the TYPE field of this trigger TDATA1 can be configured to n. The C908 supports two types of triggers.<br>1.mcontrol trigger, INFO is hardwired to 0x100, indicating that the TYPE field of TDATA1 can only be 2.<br>2.itrigger/etrigger/icount configurable trigger, INFO is hardwired to 0x111000, indicating that the TYPE field can be configured to 0x3, 0x4, 0x5. | 0x100 or 0x111000 |

<span id = "cpu0_jump36">TCONTROL</span><br>
Debug/Trace Trigger Control Register.
<br>Offset:0x7A5  Total Reset Value:0x0000_0000_0000_0000

| Bits | Access | Name     | Description  | Reset |
|------|--------|----------|--------------|-------|
| 63:9 | R      | RESERVED | RESERVED     | 0x0   |
| 8:7  | R/W    | MPTE     | When MTE is 0: the trigger behaviour is such that the trigger generating the breakpoint exception cannot be triggered in machine mode.<br>When MTE is 1: The trigger can be triggered in machine mode.<br>The hardware sets MTE to 0 when entering the machine mode exception/interrupt handler; when returning from the machine mode exception/interrupt handler, the hardware sets<br>MTE is set to the value of MPTE.  | 0x0   |
| 6:4  | R      | RESERVED | RESERVED     | 0x0   |
| 3    | R/W    | MTE      | When entering the machine mode exception/interrupt handler, the hardware stores the value of the MTE into the MPTE | 0x0   |
| 2:0  | R      | RESERVED | RESERVED     | 0x0   |

<span id = "cpu0_jump37">MCONTEXT</span><br>
Machine mode content register.
<br>Offset:0x7A8  Total Reset Value:0x0000_0000_0000_0000

| Bits | Access | Name     | Description    | Reset |
|------|--------|----------|----------------|-------|
| 63:0 | R/W    | MCONTEXT | The machine mode software can write a specific context that combines the debug/trace trigger data register 3 (TDATA3) in the MSELECT and<br>MVALUE, which controls the trigger to be triggered only in a specific machine mode context. | 0x0   |

<span id = "cpu0_jump38">DCSR</span><br>
Machine mode content register.
<br>Offset:0x7B0  Total Reset Value:0x4000_0000

| Bits  | Access | Name      | Description | Reset |
|-------|--------|-----------|------------|-------|
| 31:28 | R/W    | XDEBUGVER | 0: No commissioning system<br>4: There is a debugging system, debugging system support riscv debug spec v0.13.2<br>15: With debug system, debug system does not support riscv debug spec v0.13.2 | 0x4   |
| 27:16 | R      | RESERVED  | RESERVED                 | 0x0   |
| 15    | R/W    | EBREAKM   | 0: Machine mode execution of the ebreak instruction generates a breakpoint exception<br>1: Execute the ebreak command in machine mode to enter debug mode    | 0x0   |
| 14    | R      | RESERVED  | RESERVED                 | 0x0   |
| 13    | R/W    | EBREAKS   | 0: The ebreak instruction in superuser mode generates a breakpoint exception.<br>1：Execute ebreak command in super user mode to enter debug mode            | 0x0   |
| 12    | R/W    | EBREAKU   | 0: The execution of the ebreak instruction in user mode generates a breakpoint exception<br>1: Execute the ebreak command in user mode to enter debug mode   | 0x0   |
| 11    | R/W    | STEPIE    | 0: No interrupt response during single-step debugging<br>1: Respond to interrupt during single-step debugging.   | 0x0   |
| 10    | R/W    | STOPCOUNT | 0: The performance monitoring counter counts normally in debug mode<br>1: Performance monitoring counters do not count in debug mode,including MCYCLE nuclear MINSTRET . | 0x0   |
| 9     | R/W    | STOPTIME  | 0: The processor core's private clock counter counts normally in debug mode<br>1: The private clock counter of the processor core in debug mode does not count | 0x0   |
| 8:6   | R/W    | CAUSE     | 1: Indicates that the reason for entering debug mode is the execution of the ebreak instruction<br>2: Indicates that the reason for entering debug mode is trigger triggering<br>3: Indicates that the reason for entering debug mode is to synchronize debug requests<br>4: Indicates that the reason for entering debug mode is a single-step debug request<br>5: Indicates that the reason for entering debug mode is to reset the debug request | 0x0   |
| 5     | R      | RESERVED  | RESERVED                 | 0x0   |
| 4     | R/W    | MPRVEN    | 0: MPRV field in MSTATUS register is disabled in debug mode<br>1: The MPRV field in the MSTATUS register is valid in debug mode, and the processor handles the address translation and protection of access instructions according to the MPRV core MPP setting                 | 0x0   |
| 3     | R/W    | NMIP      | 0: indicates that no NMI interrupts exist in the processor<br>1: indicates an NMI interrupt in the processor | 0x0   |
| 2     | R/W    | STEP      | 0: No single-step debugging<br>1: Initiate single-step debugging mode  | 0x0   |
| 1:0   | R/W    | PRV       | When entering debug mode, the privileged mode of the processor is stored in the PRV; after exiting debug mode, the privileged mode of the processor is set according to the PRV field  | 0x0   |

<span id = "cpu0_jump39">DPC</span><br>
Debug mode program counter.
<br>Offset:0x7B1  Total Reset Value:0x0000_0000_0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| 63:0 | R/W    | DPC  |  When entering debug mode, the hardware writes the address of the next instruction to the DPC; when exiting debug mode, the processor starts to take the finger from the address saved in the DPC for execution. | 0x0   |

<span id = "cpu0_jump40">DSCRATCH0</span><br>
Debug Mode Temporary Data Backup Register 0.
<br>Offset:0x7B2  Total Reset Value:0x0000_0000_0000_0000

| Bits | Access | Name      | Description | Reset |
|------|--------|-----------|-------------|-------|
| 63:0 | R/W    | DSCRATCH0 | Hardware for debugging the data exchange between the system and the processor core. | 0x0   |

<span id = "cpu0_jump41">DSCRATCH1</span><br>
Debug Mode Temporary Data Backup Register 1.
<br>Offset:0x7B3  Total Reset Value:0x0000_0000_0000_0000

| Bits | Access | Name      | Description | Reset |
|------|--------|-----------|-------------|-------|
| 63:0 | R/W    | DSCRATCH1 | Hardware for debugging the data exchange between the system and the processor core. | 0x0   |

<span id = "cpu0_jump50">SSTATUS</span><br>
The Super User Mode Processor Status Register (SSTATUS) stores the status and control information of the processor in Super User Mode, including global interrupt valid bits, exception reserved interrupt valid bits, exception reserved privileged mode bits, etc. It is part of the MSTATUS mapping.
<br>Offset:0x100  Total Reset Value:0x0000_0022_0000_1900
Please refer to the Machine Mode Processor Status Register (MSTATUS) for more information.

<span id = "cpu0_jump51">SIE</span><br>
The Super User Mode Interrupt Enable Control Register (SIE) is used to control the enable and mask of different interrupt types and is a partial mapping of the MIE. The bit length of this register is 64 bits, and the read/write permission of the register is super user mode readable, and the write permission in super user mode is determined by the mideleg of the corresponding bit, and user mode access will result in illegal instruction exception.
<br>Offset:0x104  Total Reset Value:0x0000_0000_0000_0000
Please refer to the Machine Mode Interrupt Enable Control Register (MIE) for more information.

<span id = "cpu0_jump52">STVEC</span><br>
The Super User Mode Vector Base Address Register (STVEC) is used to configure the entry address of the exception service program.
The bit length of this register is 64 bits, the register read and write permission is super user mode can read and write, user mode access will lead to illegal instruction exception.
<br>Offset:0x105  Total Reset Value:0x0000_0000_0000_0000
Please refer to the Machine Mode Vector Base Address Register (MTVEC) for more information.

<span id = "cpu0_jump53">SCOUNTEREN</span><br>
The super user mode counter access authorization register (scounteren) is used to authorize whether the user mode can access the user mode counter.
<br>Offset:0x106  Total Reset Value:0x0000_0000_0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| 31:3 | R/W    | HPMn | Hpmcountern register U-mode access bit:<br>Illegal instruction exception will occur when 0: U-mode accesses h pmcounter<br>1: When the corresponding bit of mcounteren is 1, the U-mode can normally access the hpmcoun term,<br>Otherwise, an illegal instruction exception will occur             | 0x0   |
| 2    | R/W    | IR   | Instret register U-mode access bit:<br><br>0: Illegal instruction exception will occur when U-mode accesses instret register<br><br>1: When the corresponding bit of mcount eren is 1, U-mode can normally access the ins tret register. No<br><br>Then an illegal instruction exception will occur | 0x0   |
| 1    | R/W    | TM   | Time register U-mode access bit:<br><br>0: Illegal instruction exception will occur when U-mo de accesses the time register<br>1: When the corresponding bit of mco unteren is 1, U-mode can normally access the time register, otherwise<br>Illegal instruction exception will occur               | 0x0   |
| 0    | R/W    | CY   | cycle register U-mode access bit:<br>0: Illegal instruction exception will occur when U-mod e accesses the cycle register<br>1: When the corresponding bit of mcou teren is 1, the U-mode can normally access the cycle register, otherwise an illegal instruction exception will occur             | 0x0   |

<span id = "cpu0_jump54">SENVCFG</span><br>
The Super User Mode Environment Configuration Register (SENVCFG) is used to control the features in the execution environment when it is below Super User Mode.
The bit length of this register is 64 bits, the register read and write permission is super user mode can read and write, user mode access will lead to illegal instruction exception.
<br>Offset:0x10A  Total Reset Value:0x0000_0000_0000_0000

| Bits | Access | Name     | Description  | Reset |
|------|--------|----------|--------------|-------|
| 63:1 | R      | RESERVED | RESERVED     | 0x0   |
| 0    | R/W    | FIOM     | The fence synchronization to IO will include RW synchronization regardless of the value of this bit.<br>Note: All fence syncs to IO in the GenTek 908 will include RW syncs, so they are no longer controlled by this bit. For the definition of the RV standard, the<br>When senvcfg.FIOM = 1, IO sync requests below superuser mode need to also include memory RW sync. | 0x0   |

<span id = "cpu0_jump55">SSCRATCH</span><br>
The Super User Mode Exception Temporary Data Backup Register (SSCRATCH) is used by the processor to backup temporary data in the exception service routine. It is generally used to store the entry pointer value of the Super User Mode local context space.
The bit length of this register is 64 bits, and the read/write permission of the register is super user mode read/write, user mode access will cause illegal instruction exception.
<br>Offset:0x140  Total Reset Value:0x0

<span id = "cpu0_jump56">SEPC</span><br>
The Super User Mode Exception Hold Program Counter (SEPC) is used to store the program counter value (i.e., PC value) when a program exits from an exception service routine. the C920 supports 16-bit wide instructions, and the SEPC value is aligned 16 bits wide with the lowest bit being zero.
The bit length of this register is 64 bits, and the read/write permission of the register is super user mode read/write, user mode access will cause illegal instruction exception.
<br>Offset:0x141  Total Reset Value:0x0

<span id = "cpu0_jump57">SCAUSE</span><br>
The Super User Mode Exception Event Vector Register (SCAUSE) is used to store the vector number of the exception event that triggered the exception and is used to process the corresponding event in the exception service program.
The bit length of this register is 64 bits, the register read and write permission is super user mode can read and write, user mode access will lead to illegal instruction exception.
<br>Offset:0x142  Total Reset Value:0x0

<span id = "cpu0_jump59">SIP</span><br>
The Super User Mode Interrupt Waiting Status Register (SIP) is used to store the processor's interrupt waiting status. The corresponding bit in the SIP register is set when the processor has an interrupt that cannot be responded to immediately.
The bit length of this register is 64 bits, and the read/write permission of the register is readable in super user mode, and the write permission is determined by the mideleg of the corresponding bit, and any user mode access will result in an illegal instruction exception.
<br>Offset:0x144  Total Reset Value:0x0000_0000_0000_0000_0000
Please refer to the MIP for more information.

<span id = "cpu0_jump60">STIMECMP</span><br>
The Super User Mode Timer Interrupt Comparison Value Register (STIMECMP) is used to store the timer comparison value. The value of STIMECMP is compared with the current value of the system timer to determine if a Super User Mode Timer interrupt is generated. No interrupt is generated when STIMECMP is greater than the system timer value; a super user mode timer interrupt is generated when STIMECMP is less than or equal to the system timer value and the STCE field of the Machine Mode Environment Configuration Register (MENVCFG) is 1. Software can clear the Super User Mode Timer interrupt caused by STIMECMP by rewriting the value of STIMECMP.
The bit width of this register is 64 bits. Read and write privileges are available in super user mode when the STCE field of the Machine Mode Environment Configuration Register (MENVCFG) is 1 and the TM field of the Machine Mode Counter Access Authorization Register (MCOUNTEREN) is 1. Otherwise, it results in an illegal instruction exception. User mode access causes an illegal instruction exception.
<br>Offset:0x14D  Total Reset Value:0xffff_ffff_ffff_ffff

| Bits | Access | Name     | Description                                            | Reset              |
|------|--------|----------|--------------------------------------------------------|--------------------|
| 63:0 | R/W    | STIMECMP | Super User Mode Timer Interrupt Compare Value Register | 0xffffffffffffffff |

<span id = "cpu0_jump61">SATP</span><br>
The Super User Mode Address Translation Register (SATP) is used to control the mode switching, hardware backfill base address and process number of the MMU unit. The bit length of this register is 64 bits, and the read/write access to the register is super user mode readable and writeable; user mode access will result in an illegal instruction exception.
<br>Offset:0x180  Total Reset Value:0x0000_0000_0000_0000_0000

| Bits  | Access | Name | Description                 | Reset |
|-------|--------|------|-----------------------------|-------|
| 63:60 | R/W    | MODE | The Mode field indicates the virtual address translation mode.<br>0:Bare<br>1-7:Reserved<br>8:Sv39<br>9:Sv48<br>10:Sv57 Reserved for page-based 57-bit virtual addressing<br>11:Sv64 Reserved for page-based 64-bit virtual addressing<br>12-13:Reserved for standard use<br>14-15:Designated for custom use |       |
| 59:44 | R/W    | ASID | Current process number      |       |
| 43:0  | R/W    | PPN  | Hardware backfill root PPN  |       |

<span id = "cpu0_jump62">SCONTEXT</span><br>
Super User Mode Content Register
<br>Offset:0x5A8  Total Reset Value:0x0

| Bits | Access | Name     | Description | Reset |
|------|--------|----------|-------------|-------|
| 63:0 | R/W    | SCONTEXT | The superuser mode software can write specific contexts in combination with the debug/trace trigger data register 3 (TDATD3) for SSELECT and<br>SVALUE, you can control the trigger to be triggered only in a specific superuser mode context. |   |

<span id = "cpu0_jump70">FFLAGS</span><br>
The Floating Point Exception Accumulation Status Register (FFLAGS) is an exception accumulation field mapping of the Floating Point Control Status Register (FCSR), refer to the Floating Point Control Status Register (FCSR) for more information.
<br>Offset:0x001  Total Reset Value:0b00000

<span id = "cpu0_jump71">FRM</span><br>
The Floating Point Dynamic Rounding Register (FRM) is a mapping of the rounding mode fields of the Floating Point Control Status Register (FCSR), see Floating Point Control Status Register (FCSR) for more information.
<br>Offset:0x002  Total Reset Value:0b000

<span id = "cpu0_jump72">FCSR</span><br>
The Floating Point Control Status Register (FCSR) is used to record the exception accumulation and rounding mode control of the floating point. The bit length of this register is 64 bits and the register can be read or written in any mode.
<br>Offset:0x003  Total Reset Value:0x0000_0000_0000_0000

| Bits  | Access | Name        | Description | Reset |
|-------|--------|-------------|-------------|-------|
| 63:11 | R      | RESERVED    | RESERVED    | 0x0   |
| 10:9  | R/W    | VXRM        | Vector rounding mode bits.<br>The mapping of VXRM to the corresponding bits. | 0x0   |
| 8     | R/W    | vXSAT       | Vector overflow flag bit.<br>the mapping of the corresponding bit of VXSAT.  | 0x0   |
| 7:5   | R/W    | RM(FRM)     | rounding mode.<br>When RM=0, the RNE rounding mode rounds to the nearest even number.<br>When RM=1, RTZ rounding mode, rounding to 0.<br>When RM=2, RDN rounding mode, rounding to negative infinity.<br>When RM=3, RUP rounding mode, rounding to positive infinity.<br>When RM=4, the RMM rounding mode, rounds to the nearest.              | 0x0   |
| 4     | R/W    | NV(FFLAGS4) | Invalid operand exception.<br>When NV=0, no invalid operand exception is thrown.<br>When NV=1, an invalid operand exception is thrown. | 0x0   |
| 3     | R/W    | DZ(FFLAGS3) | except 0 Exception.<br>When DZ=0, no divide by 0 exception is thrown.<br>When DZ=1, a divide by 0 exception is generated.              | 0x0   |
| 2     | R/W    | OF(FFLAGS2) | overflow anomaly.<br>When OF=0, no overflow exception is thrown.<br>When OF=1, an overflow exception is generated.                     | 0x0   |
| 1     | R/W    | UF(FFLAGS1) | underflow anomaly.<br>When UF=0, no underflow exception is thrown.<br>When UF=1, an underflow exception is generated.                  | 0x0   |
| 0     | R/W    | NX(FFLAGS0) | Non-precision anomalies.<br>When NX=0, no non-exact exception is generated.<br>When NX=1, a non-exact exception is generated.          |       |

<span id = "cpu0_jump73">CYCLE</span><br>
The user mode cycle counter (CYCLE) is used to store the number of cycles that have been executed by the processor when the processor is in the execution state (i.e., non-low power state)
The CYCLE register is then self-incrementing in count each execution cycle.
The cycle counter is 64-bit, and the cycle counter is reset to zero.
<br>Offset:0xC00  Total Reset Value:0x0

| Bits | Access | Name  | Description   | Reset |
|------|--------|-------|---------------|-------|
| 63:0 | R      | CYCLE | cycle counter | 0x0   |

<span id = "cpu0_jump74">TIME</span><br>
The user mode time counter (TIME) is a read-only mapping of MTIME.
<br>Offset:0xC01  Total Reset Value:0x0

| Bits | Access | Name  | Description | Reset |
|------|--------|-------|-------------|-------|
| 63:0 | R      | TIME  | timer       | 0x0   |

<span id = "cpu0_jump75">INSTRET
The user mode retired instruction counter (MINSTRET) is used to store the number of instructions that the processor has retired. The MINSTRET register will self-increment the count for each instruction as it is retired.
<br>Offset:0xC02  Total Reset Value:0x0

| Bits | Access | Name    | Description                  | Reset |
|------|--------|---------|------------------------------|-------|
| 63:0 | R      | INSTRET | instructions-retired counter | 0x0   |

<span id = "cpu0_jump76">HPMCOUNTER3~HPMCOUNTER31</span><br>
The user mode event counter (HPMCOUNTERn) is a mapping of the machine mode event counter (MHPMCOUNTERn)
<br>Offset:0xC03~0xC1F  Total Reset Value:0x0

| Bits | Access | Name        | Description                    | Reset |
|------|--------|-------------|--------------------------------|-------|
| 63:0 | R      | HPMCOUNTERn | performance-monitoring counter | 0x0   |

<span id = "cpu0_jump83">VSTART</span><br>
The vector start position register specifies the starting element position when executing vector instructions, and VSTART will be cleared after each vector instruction is executed.
<br>Offset:0x008  Total Reset Value:0x0

<span id = "cpu0_jump84">VXSAT</span><br>
The fixed-point overflow flag bit register indicates whether a fixed-point instruction produces an overflow result.
<br>Offset:0x009  Total Reset Value:0x0

<span id = "cpu0_jump85">VXRM</span><br>
The fixed-point rounding mode register specifies the rounding mode to be used for fixed-point instructions.
<br>Offset:0x00A  Total Reset Value:0x0

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| 63:2 |        | Base |             | 0x0   |
| 1:0  | R/W    | RM   | Fixed-point rounding mode.<br>When RM=0, the RNU rounding mode, rounds to large numbers.<br>When RM=1, the RNE rounding mode rounds to an even number.<br>When RM=2, the RDN rounding mode, rounding to zero.<br>When RM=3, the ROD rounding mode rounds to odd numbers. | 0x0   |

<span id = "cpu0_jump87">VL</span><br>
The vector length register specifies the range in which the vector instruction updates the destination register. The vector instruction updates the elements in the destination register whose element number is less than VL and clears the elements in the destination register whose element number is greater than or equal to VL. In particular, when VSTART>=VL or VL is 0, all elements of the destination register are not updated.
This register is a read-only register in any mode, but the vsetvli, vsetvl, and fault-only-first instructions can update the value of this register.
<br>Offset:0xC20  Total Reset Value:0x0

<span id = "cpu0_jump88">VTYPE</span><br>
The VTYPE register specifies the data type of the vector register set and the element composition of the vector register.
<br>Offset:0xC21  Total Reset Value:0x0000_0000_0000_0000

| Bits | Access | Name     | Description | Reset |
|------|--------|----------|-------------|-------|
| 63   | R      | VILL     | Illegal operation flag bit.<br>This position starts when the vsetvli/vsetvl instruction updates the VTYPE register with a value not supported by the C920, otherwise it is 0. When this position starts, execution of the vector instruction generates an illegal instruction exception. | 0x0   |
| 62:7 | R      | RESERVED | RESERVED   | 0x0   |
| 6:5  | R      | VEDIV    | EDIV extended enable bit.         | 0x0   |
| 4:2  | R/W    | VSEW     | vector element bit width setting bit.<br>000:Elemental bit width 8<br>001:Elemental bit width 16<br>010:Elemental bit width 32<br>011:Elemental bit width 64                   | 0x0   |
| 1:0  | R/W    | VLMUL    | Vector register grouping setting bit.<br>00:LMUL 1<br>01:LMUL 2<br>10:LMUL 4<br>11:LMUL 8                            | 0x0   |

<span id = "cpu0_jump89">VLENB</span><br>
The VLENB register indicates the vector bit width of the processor, in bytes.
The vector bit width of the C908 is 128 bits (i.e., VLEN = 128), so VLENB = 128/8 = 16.
<br>Offset:0xC22  Total Reset Value:0x10

#### 3.1.4.2 Extended Control Register

<span id = "cpu0_jump90">MXSTATUS</span><br>
The Machine Mode Extended Status Register (MXSTATUS) stores the privileged mode the processor is currently in and the C908 extended function switch bits.
The bit length of this register is 64 bits, and the read/write permission of the register is machine-mode read/write, i.e., any non-machine mode access will result in an illegal instruction exception.
<br>Offset:0x7C0  Total Reset Value:0x0000_0000_8000_8000

| Bits  | Access | Name       | Description | Reset |
|-------|--------|------------|-------------|-------|
| 63:32 | R      | RESERVED   | RESERVED      | 0x0   |
| 31:30 | R/W    | PM         | Processor is in privileged mode<br>When PM=2'b00, it indicates that the processor is currently running in user mode.<br>When PM=2'b01, it indicates that the processor is currently running in super user mode.<br>When PM=2'b11, it indicates that the processor is currently running in machine mode. (Machine mode after Reset) | 0x1   |
| 29:23 | R      | RESERVED   | RESERVED      | 0x0   |
| 22    | R/W    | THEADISAEE | Enabling Extended Instruction Set.<br>When THEADISAEE is 0, an illegal instruction exception is thrown when using the C908 extended instruction set. When THEADISAEE is 1, the C908 extended instruction set can be used.                       | 0x0   |
| 21    | R/W    | MAEE       | Extension MMU Address Attributes.<br>When MAEE is 0, the MMU address attribute is not extended.<br>When MAEE is 1, the address attribute bit is extended in the pte of the MMU and the user can configure the address attribute of the page.    | 0x0   |
| 20    | R      | RESERVED   | RESERVED      | 0x0   |
| 19    | R/W    | INSDE      | Disable Icache snoop Dcache function.<br>When INSDE is 0, the Icache will snoop Dcache when it is missing. when INSDE is 1, the Icache will not snoop Dcache when it is missing.  | 0x0   |
| 18    | R/W    | MHRD       | Close hardware backfill.<br>When MHRD is 0, the hardware will perform a hardware backfill when the TLB is missing. When MHRD is 1, the hardware does not perform a hardware backfill when the TLB is missing.            | 0x0   |
| 17    | R/W    | CLINTEE    | Clint Timer/Software Interrupt Super User Extended Enable Bit.<br>When CLINTEE is 0, superuser software interrupts and timer interrupts initiated by CLINT are not responded to. When CLINTEE is 1, superuser software interrupts and timer interrupts initiated by CLINT can be responded to.       | 0x0   |
| 16    | R/W    |  UCME      | U state executes the extended cache instruction.<br>When UCME is 0, the user mode cannot execute extended cache operation instructions and generates an illegal instruction exception. When UCME is 1, user mode can execute extended cache operation instructions.           | 0x0   |
| 15    | R/W    | MM         | Non-aligned access enable bit<br>When MM is 0, non-aligned accesses are not supported and non-aligned accesses will generate non-aligned exceptions.<br>When MM is 1, non-aligned accesses are supported and hardware handles non-aligned accesses. (C908 default value is 1) | 0x1   |
| 14    | R/W    | PMP4K      | PMP minimum granularity control bit<br>The C908 currently only supports PMP with a minimum granularity of 4K, which is not affected by this bit.               | 0x0   |
| 13    | R/W    | PMDM       | Machine Mode Performance Monitoring Count enable bit.<br>When PMDM is 0, performance counter counting is allowed in machine mode. When PMDM is 1, performance counter counting is disabled in machine mode.              | 0x0   |
| 12    | R      | RESERVED   | RESERVED      | 0x0   |
| 11    | R/W    | PMDS       | Super User Mode Performance Monitoring Count enable bit.<br>When PMDS is 0, performance counter counting is allowed in Super User mode. When PMDS is 1, performance counter counting is disabled in Super User mode.     | 0x0   |
| 10    | R/W    | PMDU       | User mode performance monitoring count enable bit.<br>When PMDU is 0, performance counter counting is allowed in user mode. When PMDU is 1, performance counter counting is disabled in user mode.                       | 0x0   |
| 9:8   | R      | RESERVED   | RESERVED      | 0x0   |
| 7:0   | R      | RESERVED   | RESERVED      | 0x0   |

<span id = "cpu0_jump91">MHCR</span><br>
The Machine Mode Hardware Configuration Register (MHCR) is used to configure the processor, including performance and features.
The bit length of this register is 64 bits, and the read/write permission of the register is machine-mode read/write, i.e., any non-machine mode access will result in an illegal instruction exception.
<br>Offset:0x7C1  Total Reset Value:0x0000_0000_0000_0000

| Bits  | Access | Name    | Description | Reset |
|-------|--------|---------|-------------|-------|
| 63:19 |        | RESERVE | RESERVE                     | 0x0   |
| 18    | R/W    | SCK     | System to processor clock ratio.<br>This bit is used to indicate the clock ratio between the system and the processor, which is calculated as: Clock ratio = SCK+1, with the corresponding pin on the CPU. SCK is set at reset<br>It is configured at the time of the change and cannot be changed later. | 0x0   |
| 17:13 |        | RESERVE | RESERVE                     | 0x0   |
| 12    | R/W    | LOBTB   | First level branch target prediction enable bit.<br>When L0BTB=0, the first level branch target prediction is off. When L0BTB=1, the first level branch target prediction is on.                | 0x0   |
| 11:9  |        | RESERVE | RESERVE                     | 0x0   |
| 8     | R/W    | WBR     | Write Burst Transmit Enable Bit.<br>When WBR=0, write burst transfer is not supported. When WBR=1, write burst transfer is supported.<br>C908 Default is 1 and cannot be set.                   | 0x0   |
| 7     | R/W    | IBPE    | Indirect Branch Jump Predictive Jump Enable bit.<br>When IBPE=0, Indirect Branch Jump Prediction is off. When IBPE=1, indirect branch jump prediction is on.            | 0x0   |
| 6     | R/W    | BTB     | Branch Target Prediction enable bit.<br>When BTB=0, branch target prediction is off. When BTB=1, branch target prediction is on.      | 0x0   |
| 5     | R/W    | BPE     | Allow Predictive Jump setting bit.<br>When BPE=0, the predictive jump is off. When BPE=1, predictive jumping is on.                   | 0x0   |
| 4     | R/W    | RS      | address return stack setting bit.<br>When RS=0, the return stack is closed. When RS=1, the return stack is on.                        | 0x0   |
| 3     | R/W    | WB      | Cache write back setting bit.<br>When WB=0, the data cache is in write straight mode. When WB=1, the data cache is in write back mode. c908 only supports write back mode, WB is fixed to 1.    | 0x0   |
| 2     | R/W    | WA      | Cache Write Allocation setting bit.<br>When WA=0, the data cache is in write non-allocate mode. When WA=1, the data cache is in write allocate mode.     | 0x0   |
| 1     | R/W    | DE      | Dcache enable bit.<br>When DE=0, Dcache is off. When DE=1, Dcache is on.         | 0x0   |
| 0     | R/W    | IE      | Icache enable bit.<br>When IE=0, Icache is off. When IE=1, Icache is on.         | 0x0   |

<span id = "cpu0_jump92">MCOR</span><br>
The Machine Mode Hardware Operation Register (MCOR) is used to perform related operations on the cache and branch prediction components.
The bit length of this register is 64 bits, and the read/write permission of the register is machine-mode read/write, i.e., any non-machine mode access will result in an illegal instruction exception.
<br>Offset:0x7C2  Total Reset Value:0x0000_0000_0000_0000

| Bits  | Access | Name     | Description | Reset |
|-------|--------|----------|-------------|-------|
| 63:19 |        | RESERVED | RESERVED    | 0x0   |
| 18    |        | IBP_INV  | IBP Invalid setting bit.<br>When IBP_INV=0, the data predicted by the indirect jump branch is not invalidated. When IBP_INV=1, the data predicted by the indirect jump branch is invalidated.<br>All the above invalidation operations and clear dirty expression operations are set high when writing and clear 0 when the operation is completed. | 0x0   |
| 17    |        | BTB_INV  | BTB Invalid setting bit.<br>When BTB_INV=0, the data in the branch target buffer is not invalidated. When BTB_INV=1, the data in the branch target buffer is invalidated.       | 0x0   |
| 16    |        | BHT_INV  | BHT Invalid setting bit.<br>When BHT_INV=0, the data in the branch history table is not invalidated. When BHT_INV=1, the data in the branch history table is invalidated.       | 0x0   |
| 15:6  |        | RESERVED | RESERVED    | 0x0   |
| 5     |        | CLR      | Cache dirty performance clear setting bit.<br>When CLR=0, table entries that are marked as dirty by the cache are not written off-chip. When CLR=1, table entries that are marked as dirty by the cache are written off-chip.             | 0x0   |
| 4     |        | INV      | Cache Invalidation Setting Bit.<br>When INV=0, the cache is not invalidated. When INV=1, the cache is invalidated.         | 0x0   |
| 3:2   |        | RESERVED | RESERVED    | 0x0   |
| 1:0   |        | CACHESEL | Cache selection bit.<br>When CACHE_SEL=2'b01, the instruction cache is selected. When CACHE_SEL=2'b10, the data cache is selected.<br>When CACHE_SEL=2'b11, the instruction and data cache is selected.           | 0x0   |

<span id = "cpu0_jump93">MCCR2</span><br>
The Machine Mode L2Cache Control Register (MCCR2) is used to configure the access latency of each memory in the shared L2 cache, L2 cache valid/invalid, instruction prefetch capability and TLB prefetch enable, and ECC checksum enable.
The bit length of this register is 64 bits, and the read/write permission of the register is machine-mode read/write, i.e., any non-machine mode access will result in an illegal instruction exception.
<br>Offset:0x7C3  Total Reset Value:0x0000_0000_0000_0000

| Bits  | Access | Name     | Description | Reset |
|-------|--------|----------|-------------|-------|
| 63:32 |        | RESERVED | RESERVED            | 0x0   |
| 31    | R/W    | TPRF     | L2Cache TLB Prefetch Enable.<br>When TPRF is 0, the L2Cache TLB prefetching function is off; when TPRF is 1, the L2Cache TLB prefetching function is on.        | 0x0   |
| 30:29 | R/W    | IPRF     | L2Cache command prefetch capability.<br>ndicated fetch means the number of cache lines prefetched when requesting access to an L2Cache miss.<br><br><br>When IPRF is 0, L2Cache command prefetching is disabled; when IPRF is 1, 1 cache line is prefetched.<br>When the IPRF is 2, 2 cache lines are prefetched; when the IPRF is 3, 3 cache lines are prefetched.                | 0x0   |
| 28:26 |        | RESERVED | RESERVED            | 0x0   |
| 25    | R/W    | TSETUP   | L2 CACHE TAG RAM setup configuration bits.<br>When TSETUP is 0, the TAG RAM does not require an additional setup cycle; when TSETUP is 1, the TAG RAM requires an additional 1 setup cycle.                    | 0x0   |
| 24:22 | R/W    | TLTNCY   | L2Cache TAG RAM access cycle configuration bits.<br>When TLTNCY is 0, the TAG RAM access period is 1; when TLTNCY is 1, the TAG RAM access period is 2; when TLTNCY is 2, the TAG RAM access period is 3; when TLTNCY is 3, the TAG RAM access period is 4; when TLTNCY is 4, the TAG RAM access period is 5.        | 0x0   |
| 21:20 |        | RESERVED | RESERVED            | 0x0   |
| 19    | R/W    | DSETUP   | L2Cache DATA RAM setup configuration bits.<br>When DSETUP is 0, the DATA RAM does not require an additional setup cycle; when DSETUP is 1, the DATA RAM requires an additional setup cycle.                    | 0x0   |
| 18:16 | R/W    | DLTNCY   | L2Cache DATA RAM access cycle configuration bit.<br>When DLTNCY=0, the DATA RAM access period is 1. When DLTNCY=1, the DATA RAM access period is 2. When DLTNCY is 2, the DATA RAM access period is 3. When DLTNCY is 3, the DATA RAM access period is 4. When DLTNCY is 4, the DATA RAM access period is 5. When DLTNCY is 5, the DATA RAM access period is 6. When DLTNCY is 6, the DATA RAM access period is 7. When DLTNCY is 7, the DATA RAM access period is 8. | 0x0   |
| 15:4  |        | RESERVED | RESERVED            | 0x0   |
| 3     | R/W    | L2EN     | L2Cache enable bit.<br>When L2EN=0, L2Cache is turned off.<br>When L2EN=1, L2Cache is turned on. (C908 fixed to 1)            | 0x0   |
| 2     |        | RESERVED | RESERVED            | 0x0   |
| 1     | R/W    | ECCEN    | ECC enable bit.<br>When ECCEN=0, L2Cache ECC is off. <br>When ECCEN=1, L2Cache ECC is on.       | 0x0   |
| 0     | R/W    | RFE      | Data Access Read Assignment Enable bit.<br>When RFE=0, the L2Cache is not backfilled when the data access L2Cache is missing. when RFE=1, the L2Cache is backfilled when the data access L2Cache is missing.                                 | 0x0   |

<span id = "cpu0_jump94">MCER2</span><br>
The Machine Mode L2 Cache ECC Control Register (MCER2) is used to configure the L2 Cache ECC. The L2 cache supports configurable ECC for 1-bit error correctable and 2-bit error detectable functionality. When a 2-bit error is detected, the hardware automatically sets the ERR_VLD bit of the MCER2 register and the location information of the error for software to query. Software can clear the ERR_VLD bit by writing a 0, but cannot set it to 1.
The bit length of this register is 64 bits, and the read/write permission of the register is machine-mode read/write, i.e., any non-machine mode access will result in an illegal instruction exception.
<br>Offset:0x7C4  Total Reset Value:0x0000_0000_0000_0000

| Bits  | Access | Name      | Description | Reset |
|-------|--------|-----------|-------------|-------|
| 63    | R/W    | ERR_VLD   | L2 CACHE Checksum error bit.<br>When ERR_VLD is 0, no abnormalities occur in L2 CACHE.<br>When ERR_VLD is 1, there is an ECC error or a parity error in L2 CACHE. The software can clear this error bit in the exception service routine, but it cannot be set high. | 0x0   |
| 62    | R/W    | ECC_FATAL | L2 CACHE Fatal error bit.<br>When ECC_FATAL is 0, L2 CACHE does not have 2-bit ECC errors. When ECC_FATAL is 1, a 2-bit ECC error occurs in L2 CACHE.      | 0x0   |
| 61    | R      | RESERVED  | RESERVED      | 0x0   |
| 60:56 | R/W    | FIX_CNT   | Number of ECC Errors fixed.<br>Records the number of ECC Errors that have been fixed.            | 0x0   |
| 55    | R      | RESERVED  | RESERVED      | 0x0   |
| 54:53 | R/W    | RAMID     | SRAM ID number where the ECC error occurred.<br>Record the SRAM ID number where the ECC error occurred. id=0: L2 CACHE TAG RAM id=1: L2 CACHE DATA RAM id=2: L2 CACHE DIRTY RAM                                 | 0x0   |
| 52:25 | R      | RESERVED  | RESERVED      | 0x0   |
| 24:21 | R/W    | ERR_WAY   | L2 CACHE checksum error road<br>location information: Records the road location of the first 2-bit checksum error in L2 CACHE.     | 0x0   |
| 20:3  | R/W    | ERR_INDEX | L2 CACHE checksum error index information.<br>Record the index location of the first 2-bit checksum error in L2 CACHE.             | 0x0   |
| 2:0   | R      | RESERVED  | RESERVED      | 0x0   |

<span id = "cpu0_jump95">MHINT</span><br>
The Machine Mode Implicit Operation Register (MHINT) is used for cache multi-function switching control.
The bit length of this register is 64 bits, and the read/write permission of the register is machine-mode read/write, i.e., any non-machine mode access will result in an illegal instruction exception.
<br>Offset:0x7C5  Total Reset Value:0x0000_0000_0000_0000

| Bits  | Access | Name              | Description | Reset |
|-------|--------|-------------------|-------------|-------|
| 63:24 |        | RESERVED          | RESERVED    | 0x0   |
| 23    | R/W    | FENCEI_BROAD_DIS  | fence.i Operation broadcast cancellation bit.<br>When FENCEI_BROAD_DIS is 0, the fence.i instruction operation is broadcast to other cores; when FENCEI_BROAD_DIS is 1, the fence.i instruction operation is not broadcast.<br>The bit is not present in the single-core case.     | 0x0   |
| 22    | R/W    | FENCERW_BROAD_DIS | fence Operation broadcast cancellation bit.<br>When FENCERW_BROAD_DIS is 0, the fence instruction operation is broadcast to other cores; when FENCERW_BROAD_DIS is 1, the fence instruction operation is not broadcast.<br>The bit is not present in the single-core case.         | 0x0   |
| 21    | R/W    | TLB_BROAD_DIS     | TLB fence Operation broadcast cancellation bit.<br>When TLB_BROAD_DIS is 0, the sfence.vma instruction operation is broadcast to other cores; when TLB_BROAD_DIS is 1, the sfence.vma instruction operation is not broadcast.<br>The bit is not present in the single-core case.                                 | 0x0   |
| 20    | R/W    | L2STPLD           | L2 Cache Store Prefetch enable bit.<br>When L2STPLD is 0, L2 CACHE store prefetching is off; when L2STPLD is 1, L2 CACHE store prefetching is on.               | 0x0   |
| 19    | R/W    | ECC               | L1 CACHE ECC checksum enable bit.<br>When ECC is 0, L1Cache checksum is off; when ECC is 1, L1Cache checksum is on.                          | 0x0   |
| 18    | R/W    | NO_SPEC           | SPEC FAIL Predictive function enable bit.<br>When NO_SPEC is 0, spec fail prediction is off; when NO_SPEC is 1, spec fail prediction is on.                     | 0x0   |
| 17:16 | R/W    | L2_DIS            | L2CACHE Number of prefetch cache lines.<br>When L2_DIS is 0, 8 cache lines are prefetched; when L2_DIS is 1, 16 cache lines are prefetched; when L2_DIS is 2, 32 cache lines are prefetched; when L2_DIS is 3, 64 cache lines are prefetched.<br>The L2Cache prefetching is based on the L1Cache prefetching.    | 0x0   |
| 15    | R/W    | L2PLD             | L2CACHE Prefetch enable bit.<br>When L2PLD is 0, L2CACHE prefetching is off; when L2PLD is 1, L2CACHE prefetching is on.                     | 0x0   |
| 14:13 |        | RESERVED          | RESERVED   | 0x0   |
| 12    | R/W    | D_DIS             | DCACHE Number of prefetched cache lines.<br>When DPLD is 0, 2 cache lines are prefetched. When DPLD is 1, 4 cache lines are prefetched. When DPLD is 2, 8 cache lines are prefetched. When DPLD is 3, 16 cache lines are prefetched. The default is 0.      | 0x0   |
| 11    | R/W    | SRE               | Single Retirement Mode Bits.<br>When SRE is 0, Single Retirement mode is off; when SRE is 1, Single Retirement mode is on.                   | 0x0   |
| 10    | R/W    | IWPE              | ICACHE Road Prediction Enable bit.<br>When IWPE is 0, ICACHE road prediction is off; when IWPE is 1, ICACHE road prediction is on.           | 0x0   |
| 9     | R/W    | LPE               | Cyclic acceleration enable bit.<br>When LPE is 0, cycling is turned off. When LPE is 1, cyclic acceleration is on.                           | 0x0   |
| 8     |        | RESERVED          | RESERVED   | 0x0   |
| 7:6   | R/W    | IPLD              | ICACHE Prefetch enable bit.<br>When IPLD is 0, ICCACHE prefetching is off. When IPLD is 1, ICACHE prefetching is on.                         | 0x0   |
| 5     |        | RESERVED          | RESERVED   | 0x0   |
| 4:3   | R/W    | AMR               | L1 Cache Write Allocation Policy Auto-Adjust Enable bit.<br>When the AMR is 0, the write allocation policy is determined by the page attribute WA of the access address.<br>When the AMR is 1, the L1 Cache is no longer written to the subsequent consecutive addresses when there are 3 consecutive cache line storage operations. when the AMR is 2, the L1 Cache is no longer written to the subsequent consecutive addresses when there are 15 consecutive cache line storage operations. when the AMR is 3, the L1 Cache is no longer written to the subsequent consecutive addresses when there are 63 consecutive cache line storage operations. | 0x0   |
| 2     | R/W    | DPLD              | DCACHE Prefetch enable bit.<br>When DPLD is 0, DCACHE prefetching is off; when DPLD is 1, DCACHE prefetching is on.                          | 0x0   |
| 1:0   |        | RESERVED          | RESERVED   | 0x0   |

<span id = "cpu0_jump96">MRVBR</span><br>
The Machine Mode Reset Register (MRVBR) is used to hold the base address of the reset exception vector. Each C908 core has a separate MRVBR register. The bit length of this register is 64 bits, and the read/write access to the register is machine mode read-only, meaning that any non-machine mode access will result in an illegal instruction exception.
<br>Offset:0x7C7  Total Reset Value:0x0000_0000_0000_0000

| Bits  | Access | Name     | Description                     | Reset |
|-------|--------|----------|---------------------------------|-------|
| 63:10 | R/W    |          | Reset vector base-Reset base address.<br>The reset base address of the control core. | 0x0   |
| 9:0   |        | RESERVED | RESERVED                        | 0x0   |

<span id = "cpu0_jump97">MCER</span><br>
The Machine Mode L1 Cache ECC Control Register (MCER) is used to configure the L1 Cache ECC. The first-level cache supports configurable ECC for 1-bit error correctability and 2-bit error detectability. When an error of 2 bits or more is detected, the hardware automatically sets the ERR_FATAL bit of the MCER register and the location information of the error for software query, and the software can clear the ERR_FATAL bit by writing a 0, but cannot set it to 1.
The bit length of this register is 64 bits, and the read/write permission of the register is machine-mode read/write, i.e., any non-machine mode access will result in an illegal instruction exception.
<br>Offset:0x7C8  Total Reset Value:0x0000_0000_0000_0000

| Bits  | Access | Name      | Description | Reset |
|-------|--------|-----------|------------|-------|
| 63    | R/W    | ECC_ERR   | ECC message valid bit.<br>When ERR_VLD is high, the L1 CACHE ECC message is invalid when ECC_ERR is 0.<br>When ERR_VLD is high, the L1 CACHE ECC message is valid when ECC_ERR is 1.                | 0x0   |
| 62    | R/W    | BUS_ERR   | Bus exception valid bit.<br>When ERR_VLD is high, when BUS_ERR is 0, indicating that no ld bus exception has occurred.<br>When ERR_VLD is high, when BUS_ERR is 1, it indicates an ld bus exception.               | 0x0   |
| 61:32 |        | RESERVED  | RESERVED     | 0x0   |
| 31    | R/W    | ERR_VLD   | Asynchronous exception valid bit.<br>When ERR_VLD is 0, it means that no bus exception or ECC err was generated.<br>When ERR_VLD is 1, it means that a bus exception is generated or an ECC err occurs.            | 0x0   |
| 30    | R/W    | ERR_FATAL | L1 CACHE Checksum error bit.<br>(a) When ERR_FATAL is 0, the hardware can repair the ERR.<br>When ERR_FATAL is 1, it means that an ECC error of more than 2 bits has occurred and this bit can only be cleared by software.                | 0x0   |
| 29:24 | R/W    | FIX_CNT   |  Fixed ERROR Counting Bits.<br> | 0x0   |
| 23:21 | R/W    | RAMID     | RAM with an ECC FATAL error.<br>L1 ICACHE TAG RAM checksum error when RAMID is 0.<br>L1 ICACHE DATA RAM checksum error when RAMID is 1.<br>L1 DCACHE TAG RAM checksum error when RAMID is 2.<br>L1 DCACHE DATA RAM checksum error when RAMID is 3.<br>JTLB TAG RAM checksum error when RAMID is 4.<br>When RAMID is 5, JTLB DATA RAM checksum error. | 0x0   |
| 20:19 |        | RESERVED  | RESERVED     | 0x0   |
| 18:17 | R/W    | ERR_WAY   | The location of the way when the ECC FATAL error first occurs.<br>Records the location of the road when the first ECC FATAL ERROR occurs in the error RAM, and does not update this information until the first error is handled by the software and occurs again.                              | 0x0   |
| 16:0  | R/W    | ERR_INDEX | Location of the index at which the first ECC FATAL error occurred.<br>Records the index location of the first occurrence of an ECC FATAL ERROR in the error RAM, and does not update this information for further errors until the first error is handled by the software.                      | 0x0   |

<span id = "cpu0_jump98">MCOUNTERWEN</span><br>
The Machine Mode Reset Register (MRVBR) is used to hold the base address of the reset exception vector. Each C908 core has a separate MRVBR register. The bit length of this register is 64 bits, and the read/write access to the register is machine mode read-only, meaning that any non-machine mode access will result in an illegal instruction exception.
<br>Offset:0x7C9  Total Reset Value:0x0000_0000_0000_0000

| Bits  | Access | Name       | Description | Reset |
|-------|--------|------------|-------------|-------|
| 63:31 |        | RESERVED   | RESERVED              | 0x0   |
| 31:3  | R/W    | HPM31~HPM3 | When mcounterwen.bit[n] is 1, the corresponding shpmcounter is allowed to be written in superuser mode.<br>When mcounterwen.bit[n] is 0, the corresponding shpmcounter is not allowed to be written in superuser mode, otherwise an illegal instruction exception is thrown. | 0x0   |
| 2     |        | IR         |                       | 0x0   |
| 1     |        | TW         |                       | 0x0   |
| 0     |        | CY         |                       | 0x0   |

<span id = "cpu0_jump99">MCOUNTERINTEN</span><br>
Machine mode event interrupt enable register (MCOUNTERINTEN), used to enable interrupt generation on overflow on each event count.
The bit length of this register is 64 bits, and the read/write permission of the register is machine-mode read/write, i.e., any non-machine mode access will result in an illegal instruction exception.
<br>Offset:0x7CA  Total Reset Value:0x0000_0000_0000_0000
When mcounterinten.bit[n] is 1, the interrupt is triggered when the overflow on the corresponding mhpmcounter. When mcounterinten.bit[n] is 0, no interrupt is triggered when mhpmcounter overflows.

<span id = "cpu0_jump100">MCOUNTEROF</span><br>
Machine mode event overflow annotation register (MCOUNTEROF) to indicate whether an overflow has occurred for each event count.
The bit length of this register is 64 bits, and the read/write permission of the register is machine-mode read/write, i.e., any non-machine mode access will result in an illegal instruction exception.
<br>Offset:0x7CB  Total Reset Value:0x0000_0000_0000_0000

| Bits  | Access | Name       | Description | Reset |
|-------|--------|------------|-------------|-------|
| 63:32 |        | RESERVED   | RESERVED               | 0x0   |
| 31:3  |        | HPM30~HPM3 | When mcounterof.bit[n] is 1, the corresponding mhpmcounter has overflowed. When mcounterof.bit[n] is 0, the corresponding mhpmcounter is not overflowed. | 0x0   |
| 2     |        | IR         |         | 0x0   |
| 1     |        | TW         |         | 0x0   |
| 0     |        | CY         |         | 0x0   |

<span id = "cpu0_jump102">MHPMSR/MHPMER</span><br>
MHPMSR and MHPMER together perform the trigger monitoring task for performance monitoring. Both registers are 64 bits wide and hold the PC values of the start and stop counts respectively. The processor will use the virtual address as the match, or the physical address if the MMU is not enabled or is in M mode.
When MHPMCR.TME is 2'b01, it is TRIGGER/STOP mode: the program runs to the PC specified by MHPMSR and the counter starts counting until the program runs to the termination trigger register (MHPMER) to end the count.
When MHPMCR.TME is 2'b10, it is START/END mode: the counter triggers and counts when the program running PC is within the range of the start trigger register (MHPMSR) and the end trigger register (MHPMER), and all counters stop counting once the instruction retirement address is not in the range.
Compared to TRIGGER/STOP mode, START/END mode has stricter conditions for counting, i.e., when a subroutine call occurs in a program segment that causes an instruction to run outside of START and END, it will cause the counter to stop.
<br>Offset:0x7F1/0x7F2  Total Reset Value:0x

<span id = "cpu0_jump104">MZONEID</span><br>
Processor ZONE ID register.
<br>Offset:0x7C7  Total Reset Value:0x0000_0000_0000_0000

| Bits | Access | Name     | Description | Reset |
|------|--------|----------|-------------|-------|
| 63:4 |        | RESERVED | RESERVED            | 0x0   |
| 3:0  | R/W    | ZoneID   | The processor can configure the ZoneID number that it is currently in. Different ZoneIDs correspond to different permissions. | 0x0   |

<span id = "cpu0_jump105">MLLCPID</span><br>
Processor Last Level Cache partition ID register.
<br>Offset:0x7F6  Total Reset Value:0x0000_0000_0000_0000

| Bits | Access | Name     | Description | Reset |
|------|--------|----------|-------------|-------|
| 63:3 |        | RESERVED | RESERVED                        | 0x0   |
| 2:0  | R/W    | PARTID   | processor last-level cache partition access ID.<br>The field access is MRW, which determines the cache way group available to the current processor by matching the PARTID in the last level cache. | 0x0   |

<span id = "cpu0_jump106">ML2WP</span><br>
Processor ZONE ID register.
<br>Offset:0x7F7  Total Reset Value:0x0000_0000_0000_0000

| Bits  | Access | Name     | Description | Reset |
|-------|--------|----------|-------------|-------|
| 63:56 |        | RESERVED | RESERVED    | 0x0   |
| 55:48 | R/W    | group3   | group 3 has access to the ID.<br>Contains 8 ids. When the bit corresponding to the processor MLLCPID number is 1, it means that this processor can access the cache way of group3. | 0x0   |
| 47:40 |        | RESERVED | RESERVED    | 0x0   |
| 39:32 | R/W    | group2   | group 2 has access to the ID.<br>contains 8 ids, when the bit corresponding to the processor MLLCPID number is 1, it means that this processor can access the cache way of group2. | 0x0   |
| 31:24 |        | RESERVED | RESERVED    | 0x0   |
| 23:16 | R/W    | group1   | group 1 has access to the ID.<br>Contains 8 ids. When the bit corresponding to the processor MLLCPID number is 1, it means that this processor can access the cache way of group1. | 0x0   |
| 15:8  |        | RESERVED | RESERVED    | 0x0   |
| 7:0   | R/W    | group0   | group 0 has access to the ID.<br>Contains 8 ids. When the bit corresponding to the processor MLLCPID number is 1, it means that this processor can access the cache way of group0. | 0x0   |

<span id = "cpu0_jump107">MCINS</span><br>
The Machine Mode Cache Instruction Register (MCINS) is used to initiate read requests to the L1 or L2 cache.
The bit length of this register is 64 bits, and the read/write permission of the register is machine-mode read/write, i.e., any non-machine mode access will result in an illegal instruction exception.
<br>Offset:0x7D2  Total Reset Value:0x0000_0000_0000_0000

| Bits | Access | Name     | Description     | Reset |
|------|--------|----------|-----------------|-------|
| 63:1 |        | RESERVED | RESERVED        | 0x0   |
| 0    |        | R        | Cache Read Access.<br>When R is 0, no Cache read request is initiated.<br>When R is 1, a Cache read request is initiated. | 0x0   |

<span id = "cpu0_jump108">MCINDEX</span><br>
The Machine Mode Cache Access Index Register (MCINDEX) is used to configure the Cache location information accessed by read requests.
The bit length of this register is 64 bits, and the read/write permission of the register is machine-mode read/write, i.e., any non-machine mode access will result in an illegal instruction exception.
<br>Offset:0x7D3  Total Reset Value:0x0000_0000_0000_0000

| Bits  | Access | Name     | Description | Reset |
|-------|--------|----------|-------------|-------|
| 63:32 |        | RESERVED | RESERVED    | 0x0   |
| 31:28 |        | RID      | RAM flag bit.<br>Indicates the RAM information to be accessed.<br>When the RID is 0, it means that the ICACHE TAG RAM is accessed.<br>When the RID is 1, it means that the ICACHE DATA RAM is accessed.<br>When the RID is 2, it means that the DCACHE TAG RAM is accessed.<br>When the RID is 3, it means that the DCACHE DATA RAM is accessed.<br>When RID is 4, it means that the L2CACHE TAG RAM is accessed.<br>When RID is 5, it means that the L2CACHE DATA RAM is accessed.<br>When RID is 6, it means that the L2CACHE ECC RAM is accessed.<br>When the RID is 7, it means that the ICACHE DATA ECC RAM is accessed.<br>When the RID is 8, it means that the DCACHE ST TAG ECC RAM is accessed.<br>When the RID is 9, it means that the DCACHE DATA ECC RAM is accessed.<br>When RID is 10, it means that the L2CACHE TAG ECC RAM is accessed.<br>When RID is 11, it means that the L2CACHE DATA ECC RAM is accessed.<br>When the RID is 12, it means that the DCACHE LD TAG RAM is accessed.<br>When RID is 13, it means that the DCACHE LD TAG ECC RAM is accessed. | 0x0   |
| 27:25 |        | RESERVED | RESERVED    | 0x0   |
| 24:21 |        | WAY      | Cache Road Information.<br>Indicates the road location information for RAM access.       | 0x0   |
| 20:0  |        | INDEX    | Cache Index.<br>Indicates the index location information for RAM access.  | 0x0   |

<span id = "cpu0_jump109">MCDATA0/1</span><br>
The Machine Mode Cache Data Register (MCDATA0/1) is used to record the data read from the L1 or L2 cache.
The bit length of this register is 64 bits, and the read/write permission of the register is machine-mode read/write, i.e., any non-machine mode access will result in an illegal instruction exception.
<br>Offset:0x7D4~0x7D5  Total Reset Value:0x0000_0000_0000_0000

| Bits | Access | Name | Description                      | Reset |
|------|--------|------|----------------------------------|-------|
| 63:0 | R/W    | DATA | Machine Mode Cache Data Register | 0x0   |

<span id = "cpu0_jump111">MEICR</span><br>
The Machine Mode L1Cache Hardware Error Injection Register (MEICR) is used to inject ECC errors into the L1cache.
The bit length of this register is 64 bits, and the read/write permission of the register is machine-mode read/write, i.e., any non-machine mode access will result in an illegal instruction exception.
<br>Offset:0x7D6  Total Reset Value:0x0000_0000_0000_0000

| Bits  | Access | Name      | Description | Reset |
|-------|--------|-----------|-------------|-------|
| 63:32 |        | RESERVED  | RESERVED    | 0x0   |
| 31:29 |        | RAMID     | ECC RAM Index.<br>When RAMID is 0, ICACHE TAG RAM is injected; when RAMID is 1, ICACHE DATA RAM is injected; when RAMID is 2, DCACHE TAG RAM is injected; when RAMID is 3, DCACHE DATA RAM is injected.<br>When RAMID is 4, JTLB TAG RAM is injected; when RAMID is 5, JTLB DATA RAM is injected. | 0x0   |
| 28:2  |        | RESERVED  | RESERVED    | 0x0   |
| 1     |        | FATAL_INJ | ECC ERROR Injection selection bit.<br>When FATAL_INJ is 1, 2bit error is injected; when FATAL_INJ is 0, 1bit error is injected.                  | 0x0   |
| 0     |        | INJ_EN    | ECC error Inject enable bit.<br>When INJ_EN is 1, L1cache ECC error injection is on; when INJ_EN is 0, L1cache ECC error injection is off.       | 0x0   |

<span id = "cpu0_jump112">MEICR2</span><br>
The Machine Mode L2Cache Hardware Error Injection Register (MEICR2) is used to inject ECC errors into the L2cache.
The bit length of this register is 64 bits, and the read/write permission of the register is machine-mode read/write, i.e., any non-machine mode access will result in an illegal instruction exception.
<br>Offset:0x7D7  Total Reset Value:0x0000_0000_0000_0000

| Bits  | Access | Name      | Description      | Reset |
|-------|--------|-----------|------------------|-------|
| 63:32 |        | RESERVED  | RESERVED         | 0x0   |
| 31:29 | R/W    | L2_RAMID  | ECC RAM Index.<br>When RAMID is 0, L2 CACHE TAG RAM is injected; when RAMID is 1, L2 CACHE DATA RAM is injected; when RAMID is 2, L2 CACHE DIRTY RAM is injected. | 0x0   |
| 28:2  |        | RESERVED  | RESERVED         | 0x0   |
| 1     | R/W    | FATAL_INJ | ECC ERROR Injection selection bit.<br>When FATAL_INJ is 1, 2bit error is injected; when FATAL_INJ is 0, 1bit error is injected.     | 0x0   |
| 0     | R/W    | L2_INJ_EN | L2 ECC ERROR Inject enable bit.<br>When L2_INJ_EN is 1, L2Cache ECC error injection is on; when L2_INJ_EN is 0, L2Cache ECC error injection is off.               | 0x0   |

<span id = "cpu0_jump113">MBEADDR</span><br>
L1 LD BUS ERR address register.
<br>Offset:0x7C7  Total Reset Value:0x0000_0000_0000_0000

| Bits | Access | Name    | Description                  | Reset |
|------|--------|---------|------------------------------|-------|
| 63:0 |        | MBEADDR | L1 LD BUS ERR address register.<br>This register stores the bus exception physical address when the processor has an ld bus exception. | 0x0   |

<span id = "cpu0_jump114">MCPUID</span><br>
The Machine Mode Processor Model Register (MCPUID) stores the processor model information, as defined in the C-SKY Product ID Definition Specification (Version 4.0). Its reset value is determined by the product itself.
<br>Offset:0xFC0  Total Reset Value:0914_0b0d

<span id = "cpu0_jump115">MAPBADDR</span><br>
On-chip bus base address register.
This register reflects the base address of the processor's on-chip registers (CLINT, PLIC). The value of this register is determined by hardware integration.
<br>Offset:0xFC1  Total Reset Value:0x

<span id = "cpu0_jump116">MSMPR</span><br>
The listen enable register controls whether the core can handle listen requests. Each core independently configures whether the core can handle listen requests, and the top-level consistency bus controls the sending of listen requests based on the listen status of each core. The read/write permission is machine mode read/write.
The width of this register is 64 bits, only bit 0 is defined, the rest is Reserved.
<br>Offset:0x7F3  Total Reset Value:0x0000_0000_0000_0000

| Bits | Access | Name     | Description | Reset |
|------|--------|----------|-------------|-------|
| 63:1 |        | RESERVED | RESERVED    | 0x0   |
| 0    |        | SMPEN    | core listen enable bit.<br>When SMPEN is 1'b0, the core is not able to process listen requests and the top-level mask sends listen requests to the core. (Reset value)<br>When SMPEN is 1'b1, the core is able to process listen requests and the top layer sends listen requests to the core | 0x0   |

<span id = "cpu0_jump117">MHALTCAUSE</span><br>
Genro debug reason register.
<br>Offset:0xFE0  Total Reset Value:0x0000_0000_0000_0000

| Bits | Access | Name       | Description | Reset |
|------|--------|------------|-------------|-------|
| 63:4 |        | RESERVED   | RESERVED    | 0x0   |
| 3:0  | R/W    | MHALTCAUSE | Indicates the reason for entering debug mode.<br>When MHALTCAUSE is 1: indicates that the reason for entering debug mode is the execution of the ebreak instruction<br>When MHALTCAUSE is 2: indicates that the reason for entering debug mode is trigger triggering<br>When MHALTCAUSE is 3: indicates that the reason for entering debug mode is a synchronous debug request<br>When MHALTCAUSE is 4: indicates that the reason for entering debug mode is a single-step debug request<br>When MHALTCAUSE is 5: indicates that the reason for entering debug mode is to reset the debug request<br>When MHALTCAUSE is 8: indicates that the reason for entering debug mode is an asynchronous debug request | 0x0   |

<span id = "cpu0_jump118">MDBGINFO</span><br>
Genro debug information register.
<br>Offset:0xFE1  Total Reset Value:0x0000_0000_0000_0000

| Bits | Access | Name     | Description            | Reset |
|------|--------|----------|------------------------|-------|
| 63:0 |        | MDBGINFO | Used to record debug information of processor cores during asynchronous debugging. | 0x0   |

<span id = "cpu0_jump119">MPCFIFO</span><br>
Genro branch target address record register.
<br>Offset:0xFE2  Total Reset Value:0x0000_0000_0000_0000

| Bits | Access | Name    | Description                 | Reset |
|------|--------|---------|-----------------------------|-------|
| 63:0 |        | MPCFIFO | Record the target address of the branch/jump instruction. | 0x0   |

<span id = "cpu0_jump120">MDBGINFO2</span><br>
Genro debug information register 2.
<br>Offset:0xFE3  Total Reset Value:0x0000_0000_0000_0000

| Bits | Access | Name      | Description             | Reset |
|------|--------|-----------|-------------------------|-------|
| 63:0 |        | MDBGINFO2 | Used to record debug information of CIU and L2-Cache during asynchronous debugging. | 0x0   |

<span id = "cpu0_jump131">SHCR</span><br>
The Super User Mode Hardware Control Register (SHCR) is a mapping of the Machine Mode Hardware Control Register (MHCR), refer to the Machine Mode Hardware Configuration Register (MHCR) for more information .
The bit length of this register is 64 bits, and the read/write permission of the register is super user mode readable; user mode access will result in an illegal instruction exception.
<br>Offset:0x5C1  Total Reset Value:108

<span id = "cpu0_jump132">SCER2</span><br>
The Super User Mode L2Cache ECC register (SCER2) is a mapping of the Machine Mode L2Cache ECC register (MCER2), please refer to the Machine Mode L2 Cache ECC Control Register (MCER2) for more information.
The bit length of this register is 64 bits, and the read/write permission of the register is super user mode readable; user mode access will result in an illegal instruction exception.
<br>Offset:0x5C2  Total Reset Value:0x0

<span id = "cpu0_jump133">SCER</span><br>
The Super User Mode L1Cache ECC register (SCER) is a mapping of the Machine Mode L1Cache ECC register (MCER), refer to the Machine Mode L1 Cache ECC register (MCER) for more information.
The bit length of this register is 64 bits, and the read/write permission of the register is super user mode readable; user mode access will result in an illegal instruction exception.
<br>Offset:0x5C3  Total Reset Value:0x0

<span id = "cpu0_jump134">SCOUNTERINTEN</span><br>
The Super User Mode Overflow Interrupt Enable Register (SCOUNTERINTEN) is an event overflow interrupt enable register (MCOUNTER-) in machine mode.
(INTEN) is mapped, please refer to the Machine Mode Event Interrupt Enable Register (MCOUNTERINTEN) for more information.
The bit length of this register is 64 bits, and the read/write permission of the register is super user-mode readable; user-mode access will result in an illegal instruction exception. When mcounterwen.bit[n] is 1, scounterinten.bit[n] determines whether an interrupt is generated when the corresponding shpmcounter overflows.
<br>Offset:0x5C4  Total Reset Value:0x0

<span id = "cpu0_jump135">SCOUNTEROF</span><br>
The Super User Mode Event Overflow Labeling Register (SCOUNTEROF) is a mapping of the Machine Mode Event Overflow Labeling Register (MCOUNTEROF), refer to the Machine Mode Event Overflow Labeling Register (MCOUNTEROF) for more information.
<br>Offset:0x5C5  Total Reset Value:0x

<span id = "cpu0_jump137">SHPMCR</span><br>
Super User Performance Monitoring Control Register.
<br>Offset:0x5C9  Total Reset Value:0x0000_0000_0000_0000

| Bits  | Access | Name     | Description | Reset |
|-------|--------|----------|-------------|-------|
| 63    | R      | TS       |             | 0x0   |
| 62:14 |        | RESERVED | RESERVED    | 0x0   |
| 13    | R      | PMDM     | Machine mode performance monitoring count enable bit, mapped for the mxstatus.pmdm bit.<br>When PMDM is 0, the performance counter is allowed to count in machine mode.<br>When PMDM is 1, performance counter counting is disabled in machine mode. | 0x0   |
| 12    |        | RESERVED | RESERVED    | 0x0   |
| 11    |        | PMDS     |             | 0x0   |
| 10    |        | PMDU     |             | 0x0   |
| 9:2   |        | RESERVED | RESERVED    | 0x0   |
| 1:0   |        | TIME     |             | 0x0   |

<span id = "cpu0_jump138">SHPMSR/SHPMER</span><br>
SHPMSR/SHPMER is the mapping of MHPMSR/MHPMER, when MHPMCR.sce is high, super user mode can control the start and stop of triggering through this set of registers. The processor will use the virtual address as the match, or the physical address if the MMU is not enabled or is in M mode.
<br>Offset:0x5C9~0x5CA  Total Reset Value:0x

<span id = "cpu0_jump140">SLLCPID</span><br>
When mxstatus.bit[SPCE] is 1, the superuser state can configure the patition access id number of the L2 cache by configuring SLLCPID.
<br>Offset:0x5CC  Total Reset Value:0x

<span id = "cpu0_jump141">SL2WP</span><br>
When mxstatus.bit[SPCE] is 1, the superuser state can configure patition access to the L2 cache by configuring SL2WP.
<br>Offset:0x5CD  Total Reset Value:0x

<span id = "cpu0_jump142">SBEADDR</span><br>
The field definition and function of this register are the same as MBEADDR.
<br>Offset:0x5CE  Total Reset Value:0x0

<span id = "cpu0_jump143">SCYCLE</span><br>
The Super User Mode Cycle Counter (SCYCLE) is used to store the number of cycles the processor has executed. When the processor is in an execution state (i.e., not in a low-power state), the SCYCLE register is self-incrementing at each execution cycle.
The cycle counter is 64-bit, and the cycle counter is reset to zero. Please refer to Event Counter for more information.
<br>Offset:0x5E0  Total Reset Value:0x0000_0000_0000_0000

<span id = "cpu0_jump144">SHPMCOUNTER3~SHPMCOUNTER31</span><br>
The Super User Mode Event Counter (SHPMCOUNTERn) is a mapping of the Machine Mode Event Counter (MHPMCOUNTERn).
<br>Offset:0x5FF  Total Reset Value:0x0
SHPMCOUNTERn is the corresponding machine mode Mapping of event counters.

<span id = "cpu0_jump145">SMIR</span><br>
The bit length of this register is 64 bits and the read/write permission of the register is super user mode readable, user mode access will result in an illegal instruction exception.
<br>Offset:0x9C0  Total Reset Value:0x0000_0000_0000_0000

| Bits  | Access | Name     | Description | Reset |
|-------|--------|----------|-------------|-------|
| 63:32 |        | RESERVED | RESERVED    | 0x0   |
| 31    | R/W    | P        | Probe Failure.<br>0: TLBP query matching hit.<br>1: The TLBP query failed. | 0x0   |
| 30    | R/W    | Tfatal   | Probe multiple.<br>Whether multiple matches occur when the TLBP instruction is executed.<br>0: No multiple matches.<br>1: Multiple matches occurred.                 | 0x0   |
| 29:16 |        | RESERVED | RESERVED    | 0x0   |
| 15    | R/W    | Iutlb    | Instruction Micro TLB.<br>Represents a query instruction uTLB. | 0x0   |
| 14    | R/W    | Dutlb    | Data Micro TLB.<br>Represents a query instruction dTLB. | 0x0   |
| 13:10 |        | RESERVED | RESERVED    | 0x0   |
| 9:0   | R/W    | Index    | TLB Index.<br>512 entry configuration: Index [8:7] is the way index, and Index [6:0] is the set/entry index; （4 way，128 entries）<br>1024 entry configuration: Index [9:8] is the way index, and Index [7:0] is the set/entry index; （4 way，256 entries） | 0x0   |

<span id = "cpu0_jump146">SMEL</span><br>
The bit length of this register is 64 bits and the read/write permission of the register is super user mode readable, user mode access will cause illegal instruction exception.
<br>Offset:0x9C1  Total Reset Value:0x

| Bits  | Access | Name     | Description | Reset |
|-------|--------|----------|------------------------------|-------|
| 63    | R/W    | SO       | The main content of SMEL is the same as that of page table. See page table format for relevant bit definitions. |       |
| 62    | R/W    | C        | The main content of SMEL is the same as that of page table. See page table format for relevant bit definitions. |       |
| 61    | R/W    | B        | The main content of SMEL is the same as that of page table. See page table format for relevant bit definitions. |       |
| 60    | R/W    | SH       | The main content of SMEL is the same as that of page table. See page table format for relevant bit definitions. |       |
| 59    | R/W    | SEC      | The main content of SMEL is the same as that of page table. See page table format for relevant bit definitions. |       |
| 58    |        | RESERVED | RESERVED    |       |
| 57:55 | R/W    | PMP      | PMP         |       |
| 54:38 |        | RESERVED | RESERVED    |       |
| 37:10 | R/W    | PPN      | PPN         |       |
| 9:8   | R/W    | RSW      | RSW         |       |
| 7     | R/W    | D        | D           |       |
| 6     | R/W    | A        | A           |       |
| 5     | R/W    | G        | G           |       |
| 4     | R/W    | U        | U           |       |
| 3     | R/W    | X        | X           |       |
| 2     | R/W    | W        | W           |       |
| 1     | R/W    | R        | R           |       |
| 0     | R/W    | V        | V           |       |

<span id = "cpu0_jump147">SMEH</span><br>
The bit length of this register is 64 bits and the read/write permission of the register is super user mode readable, user mode access will cause illegal instruction exception.
The SMEH register is used to save the virtual address information accessed by TLB. The hardware is updated when the TLB is read, and the software writes the TLB table entry in advance
write in.
<br>Offset:0x9C2  Total Reset Value:0x

| Bits     | Access | Name     | Description                | Reset |
|----------|--------|----------|----------------------------|-------|
| 63       | R/W    | 512G     | Under SV48, it indicates that the page size is 512G.     |       |
| 62:59    | R/W    | ZID      | In the TEE configuration, it represents the ZoneID corresponding to the page. This field is updated by the hardware when the TLB is read, and written by the software before the TLB table entry is written by the software. |       |
| 58:46/55 |        | RESERVED | RESERVED   |       |
| 45/54:19 | R/W    | VPN      | Virtual page frame number. This field is updated by the hardware during TLB reading, and is pre written by the software before the software writes TLB table entries.   |       |
| 18:16    | R/W    | PageSize | Page size, Onehot from low to high means 4K, 2M, 1G page size.<br>The hardware of this field is updated during TLB reading, and it is pre written by the software before the software writes TLB table entries.              |       |
| 15:0     | R/W    | ASID     | Address space identification.                         |       |

<span id = "cpu0_jump148">SMCIR</span><br>
The bit length of this register is 64 bits and the read/write permission of the register is super user mode readable, user mode access will cause illegal instruction exception. For more information, please refer to virtual_mem_manage_smcir.
<br>Offset:0x9C3  Total Reset Value:0x

| Bits  | Access | Name     | Description           | Reset |
|-------|--------|----------|-----------------------|-------|
| 63:32 |        | RESERVED | RESERVED              |       |
| 31    | R/W    | TLBP     | TLB Query.<br>Query the TLB according to the EntryHi register.<br>When the query hits, update the Index register with the serial number of the TLB.                    |       |
| 30    | R/W    | TLBR     | TLB Read.<br>Read the values of the corresponding TLB table entries according to the Index register index, and use these values to update the SMEH and SMEL registers. |       |
| 29    | R/W    | TLBWI    | TLB index write.<br>Write the registers SMEH and SMEL into the corresponding TLB table entries according to the index value of the Index register.                     |       |
| 28    | R/W    | TLBWR    | TLB random write.<br>Write the registers SMEH and SMEL into the TLB corresponding table entries according to the index value of Random register.                       |       |
| 27    | R/W    | TLBIASID | TLB is invalid according to ASID.<br>All TLB table entries matching the ASID are invalid.                         |       |
| 26    | R/W    | TLBIALL  | TLB initialization.<br>Invalidate all TLB table entries and initialize them.        |       |
| 25    | R/W    | TLBII    | The TLB is invalid according to the index.<br>According to the index value of the Index register, the corresponding TLB table entry is invalid.                        |       |
| 24:16 |        | RESERVED | RESERVED              |       |
| 15:0  | R/W    | TLBASID  | ASID.<br>The TLBIASID operation uses this ASID for matching.                 |       |

<span id = "cpu0_jump150">FXCR</span><br>
The user mode floating point expansion control register (FXCR) is used for the floating point expansion function switch and the floating point exception accumulation bit.
<br>Offset:0x9C3  Total Reset Value:0x0000_0000_0000_0000

| Bits  | Access | Name     | Description                          | Reset |
|-------|--------|----------|--------------------------------------|-------|
| 63:27 |        | RESERVED | RESERVED                             | 0x0   |
| 26:24 | R/W    | RM       | rounding mode.<br>The mapping of the FCSR to the corresponding bits.   | 0x0   |
| 23    | R/W    | DQNaN    | Output QNaN mode bits.<br>When DQNaN is 0, the output QNaN value is calculated as the default fixed value.<br>When DQNaN is 1, the calculated output QNaN value is consistent with the IEEE754 standard. | 0x0   |
| 22:6  |        | RESERVED | RESERVED                             | 0x0   |
| 5     | R/W    | FE       | Floating point anomaly accumulation bit.<br>This bit will be set to 1 when any of the floating point exceptions occur. | 0x0   |
| 4     | R/W    | NV       | Invalid operand exception.<br>The mapping of the FCSR to the corresponding bits.               | 0x0   |
| 3     | R/W    | DZ       | except 0 Exception.<br>The mapping of the FCSR to the corresponding bits.                      | 0x0   |
| 2     | R/W    | OF       | overflow anomaly.<br>The mapping of the FCSR to the corresponding bits.                        | 0x0   |
| 1     | R/W    | UF       | underflow anomaly.<br>The mapping of the FCSR to the corresponding bits.                       | 0x0   |
| 0     | R/W    | NX       | Non-precision anomalies.<br>The mapping of the FCSR to the corresponding bits.                 | 0x0   |

#### 3.1.4.3 CLIC Register

<span id = "cpu0_jump160">MSIP0</span><br>
Machine mode software interrupt waiting bit.
<br>Offset:0x4000000  Total Reset Value:0x0000_0000

| Bits | Access | Name     | Description  | Reset |
|------|--------|----------|-------------|-------|
| 31:1 |        | RESERVED | RESERVED         | 0x0   |
| 0    | R/W    | MSIP     | Machine mode software interrupt waiting bit.<br>This bit indicates the interrupt status of the machine mode software interrupt.<br>When the MSIP is at position 1, there is currently a valid machine mode software interrupt request.<br>When the MSIP is at 0, there is currently no valid machine mode software interrupt request. | 0x0   |

<span id = "cpu0_jump162">MSIPN</span><br>
Machine mode software interrupt waiting bit.
<br>Offset:0x4000000+4*n  Total Reset Value:0x0000_0000

| Bits | Access | Name     | Description | Reset |
|------|--------|----------|-------------|-------|
| 31:1 |        | RESERVED | RESERVED    | 0x0   |
| 0    | R/W    | MSIP     | Machine mode software interrupt waiting bit.<br>This bit indicates the interrupt status of the machine mode software interrupt.<br>When the MSIP is at position 1, there is currently a valid machine mode software interrupt request.<br>When the MSIP is at 0, there is currently no valid machine mode software interrupt request. | 0x0   |

<span id = "cpu0_jump163">MTIMECMPL0</span><br>
Machine Mode Timer Interrupt Comparison Value Register (Low).
<br>Offset:0x4004000  Total Reset Value:0xffff_ffff

<span id = "cpu0_jump164">MTIMECMP0</span><br>
Machine Mode Timer Interrupt Comparison Value Register (High).
<br>Offset:0x4004004  Total Reset Value:0xffff_ffff

| Bits  | Access | Name      | Description                         | Reset  |
|-------|--------|-----------|-------------------------------------|--------|
| 63:32 | R/W    | MTIMECMPH | Timer comparison value high 32 bits | 0xffff |
| 31:0  | R/W    | MTIMECMPL | Timer comparison value low 32 bits  | 0xffff |

<span id = "cpu0_jump169">MTIME</span><br>
Machine Mode Clock Timer(low).
<br>Offset:0x400bff8  Total Reset Value:0x0000_0000

<span id = "cpu0_jump170">MTIMEH</span><br>
Machine Mode Clock Timer(High).
<br>Offset:0x400bffc  Total Reset Value:0x0000_0000

| Bits  | Access | Name   | Description              | Reset |
|-------|--------|--------|--------------------------|-------|
| 63:32 | R/W    | MTIMEH | Clock timer high 32 bits | 0x0   |
| 31:0  | R/W    | MTIMEL | Clock timer low 32 bits  | 0x0   |

<span id = "cpu0_jump171">SSIP0</span><br>
Core 0 super user mode software interruption.
<br>Offset:0x400c000  Total Reset Value:0x0000_0000
Refer to machine mode for super user mode.

#### 3.1.4.4 PLIC Register

<span id = "cpu0_jump179">PLIC_PRIO1</span><br>
Interrupt source 1 priority configuration register.
<br>Offset:0x0000004  Total Reset Value:0x0

| Bits | Access | Name     | Description | Reset |
|------|--------|----------|-------------|-------|
| 31:5 |        | RESERVED | RESERVED    | 0x0   |
| 4:0  | R/W    | PRIO     | The lower 5 bits of the priority configuration register are writable and support 32 priorities of different levels. The priority setting is 0, which means the interrupt is invalid.<br>The priority of machine mode interrupt is unconditionally higher than that of superuser mode interrupt. When the modes are the same, priority 1 is the lowest priority and priority 31 is the highest. When the priorities are the same, further compare the interrupt source IDs. The ones with smaller IDs have higher priorities. | 0x0   |

<span id = "cpu0_jump182">PLIC_IP0</span><br>
Interruption No. 1~31Interrupt Wait Register.
<br>Offset:0x0001000  Total Reset Value:0x0

| Bits | Access | Name          | Description | Reset |
|------|--------|---------------|-------------|-------|
| 31   | R/W    | IP ID(32x+31) | This bit indicates the interrupt waiting status of the corresponding interrupt source.<br>– When the IP bit is 1, it indicates that the external interrupt source currently has interrupts waiting for response. This bit can be set to 1 by memory storage instruction. This position 1 will also be set after the sampling logic of the corresponding interrupt source samples to the effective level or pulse interrupt.<br>When the IP bit is 0, it indicates that the external interrupt source is not waiting for a response interrupt. This bit can be cleared to 0 by memory storage instruction. When the interrupt is responded, PLIC will clear the corresponding IP bit. | 0x0   |
| 30   | R/W    | IP ID(32x+30) | Same as the first line  | 0x0   |
| 29:2 | R/W    | ...           | ...                     | 0x0   |
| 1    | R/W    | IP ID(32x+1)  | Same as the first line  | 0x0   |
| 0    | R/W    | IP ID(32x)    | Same as the first line  | 0x0   |

<span id = "cpu0_jump184">PLIC_H0_MIE0</span><br>
Core 0 1~31 machine mode interrupt enable register.
<br>Offset:0x0002000  Total Reset Value:0x0

| Bits | Access | Name          | Description                   | Reset |
|------|--------|---------------|-------------------------------|-------|
| 31   | R/W    | IE ID(32x+31) | This bit indicates the interrupt enable status of the corresponding interrupt source.<br>When the IE bit is 1, it indicates that the interrupt is enabled for the target.<br>When the IE bit is 0, it indicates that the interrupt shields the target. | 0x0   |
| 30   | R/W    | IE ID(32x+30) | Same as the first line        | 0x0   |
| 29:2 | R/W    | ...           | ...                           | 0x0   |
| 1    | R/W    | IE ID(32x+1)  | Same as the first line        | 0x0   |
| 0    | R/W    | IE ID(32x)    | Same as the first line        | 0x0   |

<span id = "cpu0_jump186">PLIC_CTRL</span><br>
PLIC authority control register.
<br>Offset:0x01FFFFC  Total Reset Value:0x0

| Bits | Access | Name  | Description | Reset |
|------|--------|-------|-------------|-------|
| 31:1 |        | RES   | RES         | 0x0   |
| 0    | R/W    | S_PER | Access control bit:<br>At S_When PER is 0, only machine mode has access to all the registers of PLIC. Super user mode has no access to PLIC permission control register, interrupt priority configuration register, interrupt waiting register and interrupt enable register. Only super user mode interrupt threshold register and super user mode interrupt response/completion register can be accessed. Normal user mode does not have access to any PLIC registers.<br>At S_ When PER is 1, the machine mode has all permissions. Super user mode has all the PLIC register permissions except for the PLIC permission control register. Normal user mode does not have access to any PLIC registers. | 0x0   |

<span id = "cpu0_jump187">PLIC_H0_MTH</span><br>
Core 0 machine mode interrupt threshold register.
<br>Offset:0x0200000  Total Reset Value:0x0

| Bits | Access | Name          | Description | Reset |
|------|--------|---------------|-------------|-------|
| 31:5 |        | RES           | RES         | 0x0   |
| 4:0  | R/W    | PRIOTHRESHOLD | Priority threshold:<br>Indicates the interrupt threshold for the current interrupt target. The threshold value is set to 0, indicating that all interrupts are allowed. | 0x0   |

<span id = "cpu0_jump188">PLIC_H0_MCL</span><br>
Core 0 machine mode interrupt response/completion register.
<br>Offset:0x0200004  Total Reset Value:0x0

| Bits  | Access | Name     | Description  | Reset |
|-------|--------|----------|--------------|-------|
| 31:10 |        | RES      | RES          | 0x0   |
| 9:0   | R/W    | CLAIM_ID | Interrupt request ID:<br>Reading the register: returns the ID value currently stored in the register. The read operation indicates that the interrupt of the corresponding ID has started processing. PLIC starts interrupt response processing.<br>Write operation on this register: indicates that the interrupt corresponding to the ID of the write value has been processed, and this write operation will not update the interrupt response/completion register. PLIC starts interrupt completion processing. | 0x0   |

<span id = "cpu0_jump189">PLIC_H0_STHL</span><br>
Core 0 superuser mode interrupt threshold register.
<br>Offset:0x0201000  Total Reset Value:0x0

| Bits | Access | Name          | Description | Reset |
|------|--------|---------------|-------------|-------|
| 31:5 |        | RES           | RES         | 0x0   |
| 4:0  | R/W    | PRIOTHRESHOLD | Priority threshold:<br>Indicates the interrupt threshold for the current interrupt target. The threshold value is set to 0, indicating that all interrupts are allowed. | 0x0   |

<span id = "cpu0_jump190">PLIC_H0_SCLA</span><br>
Core 0 super user mode interrupt response/completion register.
<br>Offset:0x0201004  Total Reset Value:0x0

| Bits  | Access | Name     | Description  | Reset |
|-------|--------|----------|--------------|-------|
| 31:10 |        | RES      | RES          | 0x0   |
| 9:0   | R/W    | CLAIM_ID | Interrupt request ID:<br>Reading the register: returns the ID value currently stored in the register. The read operation indicates that the interrupt of the corresponding ID has started processing. PLIC starts interrupt response processing.<br>Write operation on this register: indicates that the interrupt corresponding to the ID of the write value has been processed, and this write operation will not update the interrupt response/completion register. PLIC starts interrupt completion processing. | 0x0   |

## 3.2 cpu1 subsystem

### 3.2.1 Overview

&#8195; &#8195;cpu1_subsystem is used to AI services, Multimedia services and run RT-SMART.

### 3.2.2 Function Description

#### 3.2.2.1 Logical Block Diagram

[Figure 3-2-1](#Figure_3-2-1) Logical block diagram of the cpu1 subsystem
<a id=Figure_3-2-1></a>

![](./pictures/images/cpu1.png)

#### 3.2.2.2 Features

The cpu1_subsystem uses the T-head C908 processor, which has the following features:
1.Supports maximum 1.6 GHz working frequency.
2.Cpu contains floating-point units (FPUs),128bits vpu with RVV1.0.
3.L1 cache contains 32 KB instruction cache (I-cache) and 32 KB data cache (D-cache).
4.Integrates with 256 KB L2 cache.
5.Supports memory management unit (MMU).
6.Integrates with the interrupt controller (PLIC), which can process 208 interrupt external sources.
7.Supports the Joint Test Action Group (JTAG) debugging interface.
8.Supports WFI.
9.Supports T-head TEE(T-head Security extension).

### 3.2.3 Register Summary

Table 3-2-1 Summary of cpu1_sys registers
The registers of cpu1_sys are the same as those of cpu0_sys.

### 3.2.4 Register Description

The registers of cpu1_sys are the same as those of cpu0_sys.
