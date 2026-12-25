# 5 Memory Interfaces

## 5.1 DDRC

### 5.1.1 Overview

&emsp;&emsp; The DDRC support LPDDR3 and LPDDR4 SDRAMs, the controller is a high performance memory controller including scheduler and port arbiter,the PHY which embedded microprocessor based training is mainly phy independent, and the PUB in the phy is mainly for training, BIST, configuration registers, etc. The system block diagram as below.

[Figure 5-1-1](#Figure_5-1-1) ddr system diagram
<a id=Figure_5-1-1></a>

![](./pictures/DDR/DDR_P1.png)

&emsp;&emsp;For the PHY, it have below advantages:

- Compatible with JEDEC standard LPDDR4 or LPDDR3 SDRAM
- PHY independent, embedded microprocessor based training
- mbedded DFT and 2D eye-mapping diagnostic capability
- Up to 4 trained states / frequencies –<5us switching time
- Delay lines for DQS centering, write leveling, per bit deskew
- PHY Utility Block (soft IP component) for training, BIST, configuration registers, etc.
- I/O cells embedded in the hard IPs

### 5.1.2 Features

- 16-bit per channel LPDDR4, two channels
- 32-bit per channel LPDDR3 supported
- DDR PHY Interface (DFI) support for easy integration with industry standard DFI 3.1-compliant
- Scalable 1:1/1:2 frequency ratio architecture. We setting 1:2 frequency ratio.
- For LPDDR3 configurations, direct software request control or programmable internal control for ZQ short calibration cycles
- For LPDDR3 configurations, support for ZQ long calibration after self-refresh exit
- For LPDDR4 configurations, direct software request control or programmable internal control for ZQ calibration cycles
- For LPDDR4 configurations, support for ZQ calibration after SR-Powerdown exit
- Dynamic scheduling to optimize bandwidth and latency
- For maximum SDRAM efficiency, commands are executed out-of-order:
- Hardware configurable and software programmable Quality of Service (QoS) support:
- Configurable maximum SDRAM data-bus width (denoted as “full data-bus width”)
- Programmable support for all of the following SDRAM data-bus widths: Full data-bus width or Half of the full data-bus width
- Supports max to 2 ranks
- Control options to avoid starvation of lower priorities
- Guaranteed coherency for write-after-read (WAR) and read-after-write (RAW) hazards (always on the HIF interface and on the AXI interface only if appropriate hardware configuration parameter and software register are set)
- Write combine to allow multiple writes to the same address to be combined into a single write to SDRAM; supported for same starting address
- Supports automatic SDRAM power-down entry and exit caused by lack of transaction arrival for a programmable time
- Supports automatic Clock Stop (LPDDR3/LPDDR4) entry and exit caused by lack transaction arrival
- Supports automatic uMCTL2 low power mode operation caused by lack of transaction arrival for a rogrammable time through the Hardware Low Power Interface
- Support for dynamically changing clock frequency while in self-refresh
- Shadow timing registers provided to allow fast frequency changing
- Flexible address mapper logic to allow application specific mapping of row, column, bank, and rank bits
- Leverages out of order requests with CAM to maximize throughput
- APB interface for the uMCTL2 software accessible registers
- 5 host ports using AMBA AXI
- Automatic periodic retraining through PHY MASTER Interface
- Support for:
    1. (LPDDR3, LPDDR4) Command Bus eye training relative to CK
    2. Write Leveling to compensate for CK-DQS timing skew
    3. Write Training: DQS to DQ
     Two modes of training are available in LPDDR4:
      - Command-based FIFO WR/RD with user patterns
      - An internal DQS clock tree oscillator, to determine the need for, and the magnitude of, required periodic training
    4. Data bus VREFDQ training
    5. Read training( DQ bit deskew training using DRAM mode registers and DQS to DQ eye centering training using DRAM array )
- LVSTL IO calibration and ODT calibration
- Support for a SW controllable DQ bit and AC bit swizzling
- Test support:
  1. At-speed loopback testing on both the address and data channels
  2. Delay line BIST
  3. MUX-scan ATPG (stuck-at SCAN)
  4. RX and TX asynchronous paths support a maximum bit rate of 400 Mb/s (200MHz)
  5. PLL lock test
  6. ZQ calibration test
- JTAG register interface for easy test access
- Firmware-based 2D eye mapping diagnostic tool allows measuring 2D eye for every bit of the bus at both DRAM and host receivers
- Direct override programming available for all VREF, ODT, drive strength, and timing delays to facilitate debug and characterization

### 5.1.3 Function description

#### 5.1.3.1 block diagram

  &emsp;&emsp;the ddr solution is a combination of hard and soft IP that is used to provide a physical interface to JEDEC standard LPDDR3/LPDDR4 SDRAM memories. This solution provides logical support for all JEDEC DRAM devices compatible with the system design and PHY hard macro components.
&emsp;&emsp;The following figure shows how the solution is used in a typical SDRAM system.

[Figure 5-1-2](#Figure_5-1-2) system overview
<a id=Figure_5-1-2></a>

![](./pictures/DDR/DDR_P2.png)

#### 5.1.3.2 address mapping

&emsp;&emsp;the ddrc converts this system address to a physical address. It maps the system address to the SDRAM rank, bank, row, and column addresses,
![](./pictures/DDR/DDR_P3.png)
&emsp;&emsp;The address mapper maps HIF word addresses to SDRAM addresses by selecting the HIF address bit that maps to each and every applicable SDRAM address bit. While it is possible to map HIF address bits to a SDRAM address in any desired manner, the full available address space is accessible only when no two SDRAM address bits are determined by the same HIF address bit. Each SDRAM address bit has an associated register vector to determine its source. Registers ADDRMAPx (x = 0 to 11) are used to program the address mapper.
The HIF address bit number is determined by adding the internal base of the ADDRMAPx (x = 0 to 11) register to the programmed value for that register, as described in the following equation:
 &emsp;&emsp;HIF address bit number = [internal base] + [register value]
 &emsp;&emsp;For example, for ADDRMAP3.addrmap_col_b7, the internal base is 7. When full data bus is in use, column bit 7 is determined by the following equation: 7 + [register value]
If this register is programmed to 2, the HIF address bit can be calculated by using the following equation:
[HIF address bit number] = 7 + 2 = 9
In other words, the column address bit 7 sent to SDRAM would always be equal to hif_cmd_addr[9] of the corresponding HIF source address.
the figure of System Address to Physical Address Mapping
![](./pictures/DDR/DDR_P4.png)

Note:

- All of the column bits shift up 1 bit when only half of the data bus is in use. In this case, you need to look at ADDRMAP3.addrmap_col_b6 instead to determine the value of column address bit 7.
- All of the column bits shift up 2 bits when only a quarter of the data bus is in use. In this case, you need to look at ADDRMAP2.addrmap_col_b5 instead to determine the value of column address bit 7.
- The addressing for column bits is independent of MEMC_BURST_LENGTH. The column bits do not shift up by an additional 1 bit when uMCTL2 is configured for BL8 mode (MEMC_BURST_LENGTH = 8).
Similarly, the column bits do not shift up by an additional 2 bits when the uMCTL2 is configured for BL16 mode (MEMC_BURST_LENGTH = 16).
- For Arbiter configurations (UMCTL2_INCL_ARB = 1) with MEMC_BURST_LENGTH = 16, Full bus width
(MSTR.data_bus_width = 00) and BL16 (MSTR.burst_rdwr = 1000), it is recommended to
program ADDRMAP2.addrmap_col_b3 = 0.
- For Arbiter configurations (UMCTL2_INCL_ARB = 1) with MEMC_BURST_LENGTH = 16, it is required
to program ADDRMAP2.addrmap_col_b2 = 0
- For Arbiter configurations (UMCTL2_INCL_ARB = 1) with MEMC_BURST_LENGTH = 8, it is required
to program ADDRMAP2.addrmap_col_b2 = 0
- If LPDDR2 or LPDDR3, SDRAM column address [0] does not exist and hence, is not addressable. If UMCTL2_INCL_ARB = 1, this is automatically the case. Otherwise, the HIF master must generate hif_cmd_addr[0] = 0 if MEMC_BURST_LENGTH = 4 and Full Bus Width
- In LPDDR4, SDRAM column address [1:0] does not exist and hence is not addressable. If UMCTL2_INCL_ARB = 1, this is automatically the case. Otherwise, if MEMC_BURST_LENGTH = 16 and Full Bus Width, the HIF master must generate hif_cmd_addr[1:0] = 00 for Reads. For Writes or RMW,
hif_cmd_addr[1] = 1 is allowed but hif_cmd_addr[0] = 0 is required.
- The register ADDRMAP5.addrmap_row_b2_10 can map multiple HIF address bits (if the value set is lesser than 15). If set to 15, then ADDRMAP9, ADDRMAP10, and ADDRMAP11 registers are used, which provide individual mapping for the HIF address bits (rows 2 to 10).
- For any address bits which cannot be in use in all cases, all bits of the associated address map register must be set to 1 when the associated SDRAM address bit is not in use.

#### 5.1.3.3 arbitration mechanism

&emsp;&emsp;The Port Arbiter (PA) block arbitrates command requests from up to 16 AXI/AHB ports to the HIF of the DDR Controller (DDRC). PA is comprised of multiple tiers of arbitration stages which include:

- Read/write arbitration (when UMCTL2_DUAL_HIF is set to ’0’)
- 2-priority level arbitration based on port aging and expired-VPR/expired-VPW commands (timeout  priority0)
- 2-priority level arbitration for read requests based on DDRC read priorities (HPR/LPR-VPR)
- 32-priority level arbitration based on internal port aging or 16-priority level arbitration based external AXI QoS inputs (selectable by hardware parameter)
- Round-robin arbitration to resolve ports having the same priority after passing all stages of arbitration

##### 5.1.3.3.1 Read/Write Arbitration

 This is the first level of arbitration where all requests to the ports are observed and a decision is made based on:

- Read (LPR-VPR, HPR) and write credits
- Timeout/Expired-VPR/Expired-VPW (Priority0)
The main goal of the read/write arbiter is to combine reads and writes together as long as the selected direction has available credits and the timeout has not occurred for any port of the opposite direction. If all conditions are equal, reads are prioritized over writes. Maximize direction switches to improve the memory bus efficiency.
The algorithm can be summarized as:
- While executing reads:
&emsp;  ❑ Stay on the reads as long as there is a timed-out read port or expired-VPR (which are both Priority0 conditions) with available credit, else
&emsp; ❑ Switch to writes if there is a timed-out write port or expired-VPW (Priority0) with available credit, else
&emsp;  ❑ Switch to writes when there is no read credit left and there is a pending write with available credit.
- While executing writes:
&emsp; ❑ Stay on the writes as long as there is a timed-out write port or expired-VPW (Priority0) with available credit, else
&emsp; ❑ Switch to reads if there is a timed-out read port or expired-VPR (which are both Priority0 conditions)
with available credit, else
&emsp; ❑ Switch to reads if there is an HPR read port with available credit, else-
&emsp; ❑ Switch to reads when there is no write credit left and there is a pending read with available credit.

##### 5.1.3.3.2 Port timeout

&emsp; &emsp; The aging counters per port, per direction (read/write) count down the time when a port is requesting but not granted. The timeout condition occurs when a port aging counter becomes 0 and the port becomes the highest priority requester (Priority0) to the Port Arbiter. Registers PCFGR_n.rd_port_priority and PCFGW_n.wr_port_priority (see UMCTL2_MP Registers page 1170) determine the initial value of the counters. The aging feature and the timeout can be enabled by PCFGR_n.rd_port_aging_en and PCFGW_n.wr_port_aging_en registers.

##### 5.1.3.3.3 DDRC Read Priorities and Write Priorities for Ports

 &emsp; &emsp;The read channel of a port can be set to operate as HPR (High Priority Reads), LPR (Low Priority Reads) or VPR (Variable Priority Reads). The write channel of a port can be set as NPW (Normal Priority Writes) or VPW (Variable Priority Writes). Priority mapping is done through the arqos and awqos input based on the PCFGQOS0_n and PCFGWQOS0_n configuration registers.
  &emsp; &emsp;The PA gives higher priority to an HPR read port than an LPR/VPR read port. NPW and VPW have the same initial priority. If any port is set to issue an HPR, SCHED.lpr_num_entries register must be programmed to a suitable value to reserve locations in the high priority queue of the read CAM. VPR that are not expired are treated as LPR from the arbiter point of view. If a VPR transaction expires in the XPI, it has higher priority than HPR or writes. VPW that are not expired are treated as NPW from the arbiter point of view. If a VPW transaction expires in the XPI, it has higher priority than normal writes. When multiple VPR/VPW commands expire simultaneously, the PA executes them in round-robin order to the DDRC.

##### 5.1.3.3.4 Round-Robin Arbitration

 &emsp; &emsp;After passing all tiers of arbitration, a tie is resolved by the final round-robin arbitration stage. The round-robin pointer starts from a port which has the lowest port index and after a grant, the pointer is moved to the first active requester after the one which has just received the grant. When page match feature is enabled, the PA locks on a port and grants to that port. However, the pointer of the round-robin arbiter continues to the subsequent  ports, but, they are not granted in that round. They are granted in the subsequent rounds.

##### 5.1.3.3.5 Page match

 &emsp; &emsp; Page Match feature is the ability of Port Arbiter (PA) locking on a port when there are consecutive transactions to the same rank, bank, and row (same page). The grouping increases the DDR efficiency of the controller by adaptively choosing the back-to-back DDRC transactions to be granted at a time from a given port.

#### 5.1.3.4 power saving

##### 5.1.3.4.1 SDRAM Power Saving

  SDRAM Power Saving Features are list as below:

- Self-refresh (except LPDDR4)
    there are three methods to make the dram enter into self-refresh
    1) automatic enter into Self Refresh through configure PWRCTL. selfref_en
    2) software method enter into self-refresh through configure PWRCTL.selfref_sw
    3) hardware handshake interface((csysreq_ddrc/csysack_ddrc) with cactive_in_ddrc =0) enter into self-refresh
- Self-refresh power down (LPDDR4 only)
     same as above
- Deep power-down
    through configure PWRCTL.deeppowerdown_en enter into Deep power-down.

##### 5.1.3.4.2 Fast frequency change

&emsp; &emsp;The uMCTL2 supports Fast Frequency Change, using up to four sets of timing registers. The alternative sets of timing registers can be found in UMCTL2_REGS_FREQ1, UMCTL2_REGS_FREQ2, and UMCTL2_REGS_FREQ3 registers.
&emsp; &emsp;Hardware Fast Frequency Change (HWFFC) functionality in uMCTL2 is intended to support clock frequency change procedure without the software intervention. HWFFC can support up to four sets of timing registers.
&emsp; &emsp;The following is a simplified HWFFC procedure that uMCTL2 performs automatically:

1. Blocks all the AXI ports from taking further commands and data
2. Optionally drains commands from the controller or stops sending further transactions to SDRAMs
3. Puts all the SDRAMs into self-refresh without powerdown (LPDDR4 only)
4. Programs several mode registers (MR) in all the SDRAMs as necessary
5. Puts all the SDRAMs into self-refresh (or SR-Powerdown when LPDDR4)
6. Interacts with PHY by using DFI frequency change protocol
7. Exits all the SDRAMs from self-refresh (or SR-Powerdown when LPDDR4)
8. Programs several mode registers (MR) in all the SDRAMs as necessary
9. Exits all the SDRAMs from self-refresh without powerdown (LPDDR4 only)
Note:

- During step (6), when csysack_ddrc becomes 0, clock frequency can be changed to a new target frequency.
- The HWFFC process can be managed by a hardware low-power controller This interface is extended by the addition of three signals:
csysmode_ddrc/ csysdiscamdrain_ddrc /csysfrequency_ddrc
- When the signal csysreq_ddrc is de-asserted, 1 on csysmode_ddrc indicates that a frequency change of the core_ddrc_core_clk is required. The input signal csysdiscamdrain_ddrc indicates whether the controller must be drained before the frequency change takes place. The signal csysfrequency_ddrc indicates which set of timing registers is used after the change of frequency. These signals must be held constant while csysreq_ddrc is de-asserted.
- When either HWFFCCTL.hwffc_en is 0 or both MSTR.lpddr4 are 0, even if the signal csysreq_ddrc is de-asserted and csysmode_ddrc is 1, then the uMCTL2 does not initiate HWFFC procedure.

##### 5.1.3.4.3 Phy low power modes

&emsp; &emsp;The PHY power states can be grouped into two categories: Active (Mission Mode) and Standby. The PHY provides a mix of low power states with varying exit latencies so that memory controller / SoC can dynamically take advantage of memory system idle windows.
![](./pictures/DDR/DDR_P5.png)

##### 5.1.3.4.4 IO retention mode

The standby power state has the following properties:

- This is the lowest possible power state for the PHY.
- In this power state, the DRAM may either be in self-refresh, or in Reset.
- The core VDD and VAA power supplies can be powered down in this state. If the core VDD power supply is shut off, power consumption is predominantly determined by the device leakage on VDDQ and the number of active CKE lanes.
- The state of CKE and MEMRESET pins will be pReserved at their last values when the core VDD is shut off. VDDQ must remain valid for the value of the pins to be pReserved.
- The Standby power state is entered via a Frequency Change sequence, using the dfi_init_start and dfi_freq[4:0] interface.

### 5.1.4 operation mode

#### 5.1.4.1 initiazation flow

1. Follow the PHYs power up procedure See PUB databook for details
2. Program the DWC_ddr_umctl2 registers
3. De-assert reset signal core_ddrc_rstn
4. Disable self-refresh, power down and assertion of dfi_dram_clk_disable by setting RFSHCTL3.dis_auto_refresh=1, PWRCTL.powerdown_en = 0, PWRCTL.selfref_en = 0, and PWRCTL.en_dfi_dram_clk_disable =0
5. Set SWCTL.sw_done to ‘0’
6. Set DFIMISC.dfi_init_complete_en to ‘0’  (0x1 (DfiInitCompleteEn):  The dfi_init_complete signal can be used to trigger SDRAM initialisation)
7. Set SWCTL.sw_done to ‘1’
8. Start PHY initialization and training by accessing relevant PUB registers CSR/IMEM/DMEM/micro controller
9. Poll the PUB register APBONLY.UctShadowRegs[0]=1’b0
10. Read the PUB Register APBONLY.UctWriteOnlyShadow for training status
11. Write the PUB Register APBONLY.DctWriteProt = 0
12. Poll the PUB register APBONLY.UctShadowRegs[0]=1’b1
13. Write the PUB Register APBONLY.DctWriteProt= 1
14. Poll the PUB register MASTER.CalBusy=0  (could be ignored about this step)
15. Set SWCTL.sw_done to ‘0’
16. Set DFIMISC.dfi_init_start to ‘1’
17. Set SWCTL.sw_done to ‘1’
18. Poll DFISTAT.dfi_init_complete=1
19. Set SWCTL.sw_done to ‘0’
20. Set DFIMISC.dfi_init_start to ‘0’
21. The following registers may need to be updated after training has completed:
&emsp; &emsp; - ■ RANKCTL.diff_rank_wr_gap
&emsp; &emsp; - ■ RANKCTL.diff_rank_rd_gap
&emsp; &emsp; - ■ DRAMTMG2.rd2wr
&emsp; &emsp; - ■ DRAMTMG2.wr2rd
&emsp; &emsp; - ■ DRAMTMG9.wr2rd_s
&emsp; &emsp; - ■ RANKCTL.diff_rank_wr_gap_msb
&emsp; &emsp; - ■ RANKCTL.diff_rank_rd_gap_msb
&emsp; &emsp; - ■ RANKCTL1.wr2rd_dr
&emsp; &emsp; - ■ DFITMG1.dfi_t_wrdata_delay
Also, the following registers related to VREF setting may need to be updated after 2D Training has completed:
&emsp; &emsp; -■ INIT7.mr6
&emsp; &emsp;- ■ INIT6.mr5
22. Set DFIMISC.dfi_init_complete_en to 1
23. Set PWRCTL.selfref_sw to ‘0’
24. Set SWCTL.sw_done to ‘1’
25. Wait for DWC_ddr_umctl2 to move to normal operating mode by monitoring STAT.operating_mode signal
26. Set back registers in step 4 to the original values if desired

#### 5.1.4.2 DFS flow

For LPDDR3, there are no HWFFC function, Pls refer 6.3.3.6 in uMctl2 databook. They are pure software flow.
Changing Clock Frequencies Through the DFI Frequency Change Interface When UMCTL2_-FAST_FREQUENCY_CHANGE = 1

The process of changing clock frequencies using UMCTL2_REGS_FREQ1/2/3 timing register set is as follows:

1. Program UMCTL2_REGS_FREQ1/2/3, whichever you prefer, timing register set with the timing
settings required for the alternative clock frequency.
2. Write ’0’ to PCTRL_n.port_en. This blocks AXI ports from taking any transaction (blocks traffic on AXI ports).
3. Poll PSTAT.rd_port_busy_n = 0 and PSTAT.wr_port_busy_n = 0. Wait until all AXI ports are idle
(the uMCTL2 controller must be idle).
4. Write ’0’ to SBRCTL.scrub_en. Disable SBR, required only if SBR instantiated.
5. Poll SBRSTAT.scrub_busy = 0. Indicates that there are no outstanding SBR read commands (required only if SBR instantiated).
6. Set DERATEEN.derate_mr4_pause_fc = 1, if DERATEEN.derate_eanble = 1 and the read
latency (RL) value must change after frequency change (LPDDR2/3/4 only).
7. Set DBG1.dis_hif = 1 so that no new commands are accepted by the uMCTL2.
8. Poll DBGCAM.wr_data_pipeline_empty and DBGCAM.rd_data_pipeline_empty1, to ensure
all outstanding commands have been sent on the DFI.
9. Poll DBGCAM.dbg_wr_q_empty and DBGCAM.dbg_rd_q_empty to ensure that write and read databuffers are empty.
(MRCTRL0.mr_*/MRCTRL1.mr_*).
10. Program DFILPCF0.dfi_lp_en_sr1 = 0. Poll DFISTAT.dfi_lp_ack = 0.
11. Wait until STAT.operating_mode[1:0]!=11 indicating that the DWC_ddr_umctl2 controller is in not self-refresh mode.
12. Assert PWRCTL.selfref_sw for the DWC_ddr_umctl2 controller to enter the self-refresh mode.
13. Wait until STAT.operating_mode[1:0] = 11 indicating that the DWC_ddr_umctl2 controller is in self-refresh mode. Ensure transition to self-refresh is due to software by checking that STAT.selfref_type[1:0]=2'b10.
14. Set DBG1.dis_dq=1 so that no CAM commands are de-queued. This allows step 16 to occur without any Read/Write command executing with incorrect MR values
15. Poll DBGCAM.wr_data_pipeline_empty and DBGCAM.rd_data_pipeline_empty1, to ensure
all outstanding commands have been sent on the DFI.
16. Set DFIMISC.dfi_init_complete_en to 0. It ensures that the uMCTL2 initialization state machine
is not reset if the PHY must perform some initialization after frequency change.
17. Program DFIMISC.dfi_frequency as required. Refer to PHY databook for more details.
18. Set DFIMISC.dfi_init_start to 1. PHY performs internal sequences to cleanly stop pipelines,
protect CKE/MEMCLK/MEMRESET and prepare for clock frequency change.
19. The PHY de-asserts dfi_init_complete. The controller polls DFISTAT.dfi_init_complete=0.
20. Change the clock frequency to the DWC_ddr_umctl2 controller ensuring there are no glitches.
21. Program MSTR2.target_frequency=2'b01 and MSTR.frequency_mode=1'b1 to select
UMCTL2_REGS_FREQ1 registers.
22. Toggle RFSHCTL3.refresh_update_level to allow the new refresh-related register values to propagate to the refresh logic.
23. Set DFIMISC.dfi_init_start to 0. The PHY performs internal sequences to relock PLLs and calibrate ZQ/Delay-Lines.
24. The PHY asserts dfi_init_complete.The controller polls DFISTAT.dfi_init_complete=1.
25. Request the DWC_ddr_umctl2 controller to exit self-refresh by de-asserting PWRCTL.selfref_sw. Wait until STAT.operating_mode[1:0]!=11 indicating that the DWC_ddr_umctl2 controller is no longer in self-refresh mode.
26. Restore value DFILPCF0.dfi_lp_en_sr prior to self-refresh entry.
27. If necessary due to timing values changing due to frequency change, perform MRS/MRW commands through the Mode Register Read/Write signals (MRCTRL0.mr_*/MRCTRL1.mr_*) to update MR register settings of the DRAM.

#### 5.1.4.3 retention flow

##### 5.1.4.3.1 IO Retention Enter flow

The following is the full process to enter LP3/IO Retention

1. Write ‘0’ to PCTRL_n.port_en to blocks AXI ports from taking anymore transactions
2. Poll PSTAT.rd_port_busy_n = 0 Poll PSTAT.wr_port_busy_n = 0 Waits unit all AXI ports are idle
3. Write ’0’ to SBRCTL.scrub_en Disables SBR, only required if SBR instantiated
4. Poll SBRSTAT.scrub_busy = 0 Indicates that there are no outstanding SBR read commands, only required if SBR instantiated.
5. Write ’1’ to PWRCTL.selfref_sw Causes system to move to Self Refresh state For LPDDR4, PWRCTL.stay_in_selfref must be set to ’0’ to enter Self Refresh Power down.
6. Poll STAT.selfref_type= 2’b10 Poll STAT.selfref_state = 2'b10 (LPDDR4 only) Waits until Self Refresh state is entered If DDR4 retry is enabled by CRCPARCTL1.crc_parity_retry_enable and software intervention is enabled by CRCPARCTL1.alert_wait_for_sw. Also monitor CRCPARSTAT.dfi_alert_err_int and CRCPARSTAT.dfi_alert_err_fatl_int during the polling STAT.selfref_type. If one or more of them are asserted before the polling is done, complete the retry procedure prior to the subsequent steps. For LPDDR4, wait until Self Refresh Power Down state is entered.
7. Transition the PHY to the LP3/IO Retention state by using a DFI Frequency Change operation.
8. Set the PwrOkIn signal to 0. This enables the data retention feature on the CKE and MEMRESET pins These pins hold the current values.
  &emsp; &emsp; - Remaining PHY input signals must be valid, inactive states for at least 10 ns after the PwrOkIN deasserting edge.
  &emsp; &emsp; - The PHY input clocks are not required to toggle after the de-asserting edge of PwerOkIN
9. turn off the core VDD and VAA supplies. These supplies can be turned off in any order. The VDDQ power supply must remain active during LP3/IO Retention.
10. All PHY input values are now don’t cares and can go to X in simulation.

Note:

1) In step1 to step6, it could be entered into self-refresh(or self refresh power down in LPDDR4) by ddrc hardware low power interface handshake. sysctl 3.5.2 chapter.
2) The number of registers that must be saved prior to LP3/IO Retention entry and restored post LP3/IO Retention Exit varies based upon the DDR standard and the training steps run.
PhyInit can be used to generate an initialization sequence that automatically includes saving retention registers based on PHY configuration and protocol.
3) Except note2), The following registers in controller may need to be saved before enter into data retention and reloaded after training has completed
&emsp; &emsp; RANKCTL.diff_rank_wr_gap
&emsp; &emsp; RANKCTL.diff_rank_rd_gap
&emsp; &emsp; DRAMTMG2.rd2wr
&emsp; &emsp; DRAMTMG2.wr2rd
&emsp; &emsp; DRAMTMG9.wr2rd_s
&emsp; &emsp; RANKCTL.diff_rank_wr_gap_msb
&emsp; &emsp; RANKCTL.diff_rank_rd_gap_msb
&emsp; &emsp; RANKCTL1.wr2rd_dr
&emsp; &emsp; DFITMG1.dfi_t_wrdata_delay
Also, the following registers related to VREF setting may need to be updated after 2D Training has completed:
&emsp; &emsp; INIT7.mr6
&emsp; &emsp; INIT6.mr5
4) Prior to the LP3/IO Retention Enter procedure, the values of the PHY configuration and trained registers must be saved as part of the PHY initialization process

##### 5.1.4.3.2 IO Retention exit

&emsp; &emsp;The process to exit LP3/IO Retention is similar to the initialization sequence. For DDRPHY, PhyInit can be used to automatically generate a detailed retention exit sequence for a given configuration and DRAM protocol.

1. The VDDQ power supply will already be active; restore the core VDD and VAA power supplies
2. Enable power and reset controller/PHY by driving core_ddrc_rstn = 1'b0, areset_n = 1'b0, presetn = 1'b0
3. Re-enable clocks if clocks were disabled after power removal
4. Remove APB reset, presetn = 1’b1, and re-reprogram the registers to pre-power removal values
5. Program INIT0.skip_dram_init = 2’b11 Skips the DRAM init routine and starts up in self-refresh mode
6. Programs PWRCTL.selfref_sw = 1’b1 Keeps the controller in self-refresh mode
7. Program DFIMISC.dfi_init_complete_en to 1’b0 PHY initialization needs to be rerun so set to ’0’ until initialization complete
8. Remove the controller reset core_ddrc_rstn = 1’b1 aresetn_n = 1’b1
9. Run PHY initialization/training as required, including removing the IOs from retention mode Synopsys legacy PHYs may require more steps. Refer to the relevant PHY Databook for more information.

    - Restore all PHY registers
    - Initialize the PHY to mission mode through a DFI initialization request.
  The detail, pls refer 6.4.3.3 in PUB databook.

10. Program DFIMISC.dfi_init_complete_en to 1’b1 Indicates to controller that PHY has completed re-training/initialization
11. Program PWRCTL.selfref_sw = 1’b0 trigger self-refresh exit
12. Poll STAT.selfref_type = 2’b00 Wait until self-refresh state is exited
13. Poll STAT.operating_mode for Normal Mode entry
14. Write PCTRL.port_en = 1 AXI ports are no longer blocked from taking transactions

### 5.1.5 register info

for controller registers, please refer chapter 5 in the uMctl2 databook.
for phy registers,please refer the chapter 12 in the pub databook.

## 5.2 Sram

### 5.2.1 Overview

&#8195; &#8195; The shared 2MB sram provides access to CPU/KPU/decompression and other modules.
 Key features:

- Two independent 128bit AXI4 Slave buses. Burst supports incremental, fixed, and wrap. The maximum burst length is 16. Exclusive transmission is not supported. The maximum outstanding read and write are 16 respectively.
- The 2MB sram is divided into two groups. The first group is shared by KPU0 port, axi slave0, axi slave1, and decompression module. When decompression does not work, KPU0 has the highest priority, followed by axi slave0/axi slave1
The other group of KPU1 ports, axi slave 0, and axi slave 1 are shared. KPU1 has the highest priority.
- The decompression module shares 768KB SRAM to cache the decompression process data.

### 5.2.2 Block Diagram

[Figure 5-2-1](#Figure_5-2-1) sram block diagram
<a id=Figure_5-2-1></a>

![](./pictures/SRAM/sram.png)

### 5.2.3 Function Description

#### 5.2.3.1 Sram space access description

##### 5.2.3.1.1 Decompression module does not work

![](./pictures/SRAM/sram1.png)
&#8195; &#8195; A total of 2MB sram is divided into 16 sram blocks, Mem 0~15. Mem 0~7 is accessed by KPU port 0, and Mem 8~15 is accessed by KPU port 1. In order to make the kpu0 port and kpu1 port work in parallel, the address spaces Mem0~7 and Mem8~15 odd and even addresses seen from the bus side are spliced.
For example, as shown in the figure above, the 16 bytes of the offset address 0x0 are in Mem0, and the 16 bytes of the offset address 0x10 are in Mem8
The 16 bytes of offset address 0x20 are in Mem0, and the 16 bytes of offset address 0x30 are in Mem8.
Mem0 and Mem8 are a pair, Mem1 and Mem9 are a pair, and each pair of sram takes up 256KB of space.

##### 5.2.3.1.2 Decompression working mode

![](./pictures/SRAM/sram2.png)
&#8195; &#8195; When decompressing, 6 sram (yellow part) are occupied. In order not to affect the continuity of other addresses, Mem0/Mem1/Mem2/Mem8/Mem9/Mem10 is used as the decompression module.
When these srams are decompressed,Mem9/Mem10 (green sram) as input buffer, Mem0/Mem1/Mem2/Mem8 (red sram) as output buffer.
The rest of the block space mapping is still an interleaving mechanism, regardless of whether the decompression works.

#### 5.2.3.2 Sram Arbitration Access Description

&#8195; &#8195; 16 sram independent arbitration. When kpu0/1, axi0/1, and decomp access different memory blocks at the same time, they can be accessed at the same time.The arbitration policy when accessing at the same time is as follows:

- When decompressing, Mem0/Mem1/Mem2/Mem8/Mem9/Mem10 are used as bus buffers because decompressing.These blocks have the highest decompression priority, followed by axi0, and axi1.
- When decompressing non working or non decompressed memory blocks KPU has the highest priority, followed by axi0 and axi1.

#### 5.2.3.3  Function description

1) Decompression
(configure the decompression enable register (decomp_ctrl_en))
Occupy Mem0/Mem1/Mem2/Mem8/Mem9/Mem10, decompress access space
DMA reads sram address
output Block0 0x8020_0000~0x8021_ffff
output Block1 0x8022_0000~0x8023_ffff
output Block2 0x8024_0000~0x8025_ffff
output Block3 0x8026_0000~0x8027_ffff
DMA write sram address
Input Block0 0x8028_0000~0x8029_ffff
Input Block1 0x802a_0000~0x802b_ffff
Space accessible by two Axi slave ports 0x802c_0000 ~ 0x803f_ffff
2) When KPU and decompression work at the same time
 The six 128KB sram and kpu used for decompression should be avoided.
 That is, the kpu can use 0x802c_0000 ~ 0x803f_ Ffff space.
3) KPU continuous access
If KPU accesses the sram continuously and uninterruptedly, in this scenario, in order to access the same sram as the axis slave and cause a hang, the software needs to avoid the kpu and sram accessing the same 128kb sram.

## 5.3 Flash Memory Controller

### 5.3.1 Overview

#### 5.3.1.1 General Description

&#8195; &#8195; The flash memory controller (FMC) provides memory controller interfaces for connecting to external SPI NAND flash or SPI NOR flash memories to access data.

#### 5.3.1.2 Features

- Supports the SPI NOR flash and SPI NAND flash
- Supports the read and write operations in internal DMA mode for the SPI NAND flash and the SPI NOR flash.
- Support Enhanced (Dual/Quad/Octal) SPI features:
  - Programmble address,instruction,wait cycles,and data frame size
  - Dual Data Rate(DDR) support
  - Read Data Strobe support for DDR transfer
- Data item size(4 to 32bits)-Item size of each data transfer under control of the programmer
- Execute In Place(XIP) mode support:
  - AHB address is mapped to SPI NOR flash address directly
  - Read and write SPI NOR flash directly
- Read and write SPI NAND flash need to operate according to the NAND flash operation requirement
- Except XIP mode, all operations need to operate according to the flash operation requirement
- Programmable delay on the sample time of received serial data bit(rxd)
- Programmable clock bit rate
- The latency of strb can be adjusted

### 5.3.2 Function Desrciption

#### 5.3.2.1 Interface

&#8195; &#8195; The FMC supports five types of SPIs, including the standard SPI, dual-output/dual-input SPI, quad-output/quad-input SPI, dual I/O SPI, and quad I/O SPI. The standard SPI, dual I/O SPI, and quad I/O SPI support the STR and DDR modes.

**Standard SPI**
The standard SPI is connected to a 1-bit data input line and a 1-bit data output line. Figure 5-3-1 shows the write timing of the standard SPI.
[Figure 5-3-1](#Figure_5-3-1) Write Operation in Standard SPI Format
<a id=Figure_5-3-1></a>

![](./pictures/chapter/5/5-3-1.jpg)

Figure 5-3-2 shows the read timing of the standard SPI.
[Figure 5-3-2](#Figure_5-3-2) Read timing of the standard SPI
<a id=Figure_5-3-2></a>

![](./pictures/chapter/5/5-3-2.jpeg)

Note the following:

- For these, SPI_CTRLR0.TRANS_TYPE field must be set to 00.
- The value of N will be: 7 if CTRLR0.SPI_FRF is set to 11, 3 if CTRLR0.SPI_FRF is set to 10, and 1 if CTRLR0.SPI_FRF is set to 01.

**Enhanced(Dual/Quad/Octal) SPI**
Figure 5-3-3 and Figure 5-3-4 show Instruction transmitted in standard and address transmitted in Enhanced SPI format.
[Figure 5-3-3](#Figure_5-3-3) Write Operation
<a id=Figure_5-3-3></a>

![](./pictures/chapter/5/5-3-3.jpg)
<a id=Figure_5-3-4></a>

![](./pictures/chapter/5/5-3-4.jpeg)
[Figure 5-3-4](#Figure_5-3-4) Read Operation
Figure 5-3-4 Read Operation

Note the following:

- For this, SPI_CTRLR0.TRANS_TYPE field should be set to 01.
- The value of N will be: 7 if CTRLR0.SPI_FRF is set to 11, 3 if CTRLR0.SPI_FRF is set to 10, and 1 if CTRLR0.SPI_FRF is set to 01.

Figure 5-3-5 and Figure 5-3-6 show Instruction and Address both transmitted in Enhanced SPI format.
[Figure 5-3-5](#Figure_5-3-5) Write Operation
<a id=Figure_5-3-5></a>
![](./pictures/chapter/5/5-3-5.jpeg)
<a id=Figure_5-3-6></a>

![](./pictures/chapter/5/5-3-6.jpeg)
[Figure 5-3-6](#Figure_5-3-6) Read Operation

Note the following:

- For this, SPI_CTRLR0.TRANS_TYPE field must be set to 10.
- Figures show the timing diagram in which instruction and address are transmitted in SPI format specified in the CTRLR0.SPI_FRF field.
- The value of N will be: 7 if CTRLR0.SPI_FRF is set to 11, 3 if CTRLR0.SPI_FRF is set to 10, and 1 if CTRLR0.SPI_FRF is set to 01.

Figure 5-3-7 shows Instruction only transfer in enhanced SPI format.
[Figure 5-3-7](#Figure_5-3-7) Instruction only transfer in enhanced SPI format
<a id=Figure_5-3-7></a>

![](./pictures/chapter/5/5-3-7.jpg)

#### 5.3.2.2  Operations in Internal DMA Mode

&#8195; &#8195; The FMC internal DMA feature is responsible for data transfer from an internal memory (or on chip memory) to an external SPI device, and vice versa. The FMC uses AXI master interface on one side and SPI interface on the other, which acts as a source or a destination depending on the programming.

#### 5.3.2.3 RXD Sample Delay

&#8195; &#8195; Additional logic can be included in the design in order to delay the default sample time of the rxd signal. This additional logic can help to increase the maximum achievable frequency on the serial bus.
The FMC uses RX_SAMPLE_DLY register to change the sampling point of rxd signal.

- If RX_SAMPLE_DLY field of the SE register is set to 0, then SPI delays the sampling point by the programmed number of ssi_clk cycles.
- If RX_SAMPLE_DLY field of the SE register is set to 1, then SPI delays sampling point by programmed number of ssi_clk cycles + 0.5 * (ssi_clk period). Thus, the sampling is done on negative edge of ssi_clk signal as described in the figure Figure 5-3-8.
<a id=Figure_5-3-8></a>

![](./pictures/chapter/2/2-46.png)
Figure 5-3-8 Effects of Round-Trip Routing Delays on the sclk_out Signal
The slave uses the sclk_out signal from the master as a strobe in order to drive rxd signal data onto the serial bus. Routing and sampling delays on the sclk_out signal by the slave device can mean that the rxd bit has not stabilized to the correct value before the master samples the rxd signal. Figure 5-3-8 shows an example of how a routing delay on the rxd signal can result in an incorrect rxd value at the default time when the master samples the port.
Note:

- If RX_SAMPLE_DLY field of the SE register is set to 0, then the FMC delays the sampling point by the programmed number of ssi_clk cycles.
- If RX_SAMPLE_DLY field of the SE register is set to 1, then the FMC delays sampling point by programmed number of ssi_clk cycles + 0.5 * (ssi_clk period). Thus, the sampling is done on negative edge of ssi_clk signal.
- RX_SAMPLE_DLY field of the SE register is available only if SSIC_HAS_RX_SAMPLE_DELAY configuration parameter is set to 2 (Value Use Both Positive and Negative Edges).

#### 5.3.2.4 Dual Data-Rate (DDR) Support

&#8195; &#8195; For improved throughput, the dual data-rate transfer can be used for reading or writing to the memories. The DDR mode supports the following modes:

- Mode 0 - When the default serial clock phase and default serial clock polarity are not enabled (SCPH = 0 & SCPOL = 0)
- Mode 3 - When the default serial clock phase and default serial clock polarity are enabled (SCPH = 1 & SCPOL = 1)
DDR commands enable data to be transferred on both edges of clock. Following are the different types of DDR commands:
- Address and data are transmitted (or received in case of data) in DDR format, while instruction is transmitted in standard format.
- Instruction, address, and data are all transmitted or received in DDR format.
The SPI_DDR_EN (SPI_CTRLR0[16]) bit is used to determine if the Address and data have to be transferred in DDR mode and INST_DDR_EN (SPI_CTRLR0[17]) bit is used to determine if Instruction must be transferred in DDR format. These bits are only valid when the CTRLR0.SPI_FRF bit is set to be in Dual, Quad or Octal mode.
Figure 5-3-9 describes a DDR write transfer where instruction, address and data all are transferred in DDR format.
![](./pictures/chapter/2/2-79.png)
Figure 5-3-9 DDR Transfer with Instruction, Address and Data Transmitted in DDR Format

#### 5.3.2.5 Clock Ratios

&#8195; &#8195; The frequency of sclk_out signal can be derived from the following equation.
Fsclk_out = Fssi_clk/SCKDV
Where, SCKDV is a programmable register holding any even value in the range 0 – 65,534. If SCKDV = 0, sclk_out is disabled. When in DDR mode, SCKDV needs to be greater than or equal to 2.
The sclk_out line only toggles when an active transfer is in progress. At all other time, it is held in inactive state, as define by the serial protocol under which it operates.Figure 5-3-10 illustrates the maximum ratio between sclk_out signal and ssi_clk signal.
![](./pictures/chapter/2/2-35.png)
Figure 5-3-10 Maximum sclk_out/ssi_clk Ratio

#### 5.3.2.6 Read Data Strobe Signal

&#8195; &#8195; To achieve high frequency, data strobe signaling is used in read operations. The FMC provides the SSIC_HAS_RXDS configurable parameter to include the data strobe signal.
When SSIC_HAS_RXDS is set to 1, the SPI_CTRLR0field of the SPI_RXDS_EN register needs to be programed to 1 to sample incoming data with respect to the read data strobe signal, as shown in Figure 2-83. If the SPI_CTRLR0.SPI_RXDS_EN signal is not set to 1, the data is sampled based on the existing logic. It is expected that the device uses the incoming clock and feeds it back to The FMC as a data strobe. The FMC transmits only sufficient amount of clock cycles to complete the transfer. If the number of data frames expected is four, The FMC transmits only four clocks as shown in Figure 5-3-11.
![](./pictures/chapter/2/2-83.png)
Figure 5-3-11 Example of a Transfer Using Read Data Strobe Signal

#### 5.3.2.7 eXecute In Place (XIP) Mode

&#8195; &#8195; SPI provides a function to directly perform memory read operation from AHB transaction. This is called execute in place mode. The
XIP mode can be enabled in SPI by selecting the configuration parameter SSIC_XIP_EN or SSIC_XIP_WRITE_EN (for write). This includes an extra sideband signal xip_en on an AHB interface. This signal level decides if the AHB transfers are register read-write or XIP transfers.
If xip_en signal is driven to 1, then SPI expects a read request to be made on the AHB interface. This request is translated to SPI read on the serial interface. As soon as the data is received, it is returned to the AHB interface in the same transaction. The haddr signal is used to derive the address to be sent on the SIP interface.

### 5.3.3 Working Process

#### 5.3.3.1 Process of Reading Data in XIP transfer

The programming flow to set-up an XIP transfer is as follows:

1. Set the SPI frame format value in CTRLR0 register.
2. Set the Address length, Wait cycles, and transaction type in SPI_CTRLR0.

Note that, the maximum address length is 32.
The instruction phase can also be included in XIP transfer by using SPI_CTRLR0 field of the XIP_INST_EN register. In this case, the following registers must be set:

1. Set length of instruction in the SPI_CTRLR0 register.
2. Write the instruction opcodes in the XIP_INCR_INST and XIP_WRAP_INST registers.

When SPI_CTLR0 field of the XIP_DFS_HC register is set to 0, AHB control signals are used to derive the values of the data frame size and the number of data frames to be fetched. hsize signal is used to get the value of data frame size for the transfer. Table 5-3-1 shows the data frame size mapping from the HSIXZE value.

Table 5-3-1 hsize to Data Frame Size Decode

| hsize| Data frame Size (DFS) |
|  -       |-         |
|3’b000| 8 |
|3’b001| 16|
|>=3’b010| 32 |

The number of data frames to be fetched is derived from the HBURST signal. Table 5-3-2 shows the decode for the number for data frames decoded from the HBURST value.

Table 5-3-2 HBURST to Number of Data Frames (XIP_DFS_HC = 0)

| HBURST| Type |Number of Data Frames (NDF |
|  -       |-          |-         |
|000 |Single| 1|
|001| INCR |Data is fetched until the burst completes|
|010| WRAP4 |4|
|011| INCR4| 4|
|100| WRAP8| 8|
|101| INCR8| 8|
|110| WRAP16| 16|
|111| INCR16| 16|

**XIP Transfers**
Once the CTRLR0 and SPI_CTRLR0 registers are programmed with correct values for transfer, then XIP transfer can be initiated by driving the xip_en signal to 1 and by performing a read operation on the AHB bus. Figure 2-103 shows an XIP transfer on an AHB interface. The transfer is of 4 beats starting from address 0x0. In Figure 2-103, note the following:

- The length of data frame is derived from AHB signal hsize that is 32-bit.
- The xip_en signal must be active for the address phase of the burst.
- The address sent on AHB SPI line is same as the address sent by the AHB interface. The number of bits sent on SPI line is defined by ADDR_L field of the SPI_CTRLR0 register.
![](./pictures/chapter/2/2-103_1.png)
![](./pictures/chapter/2/2-103_2.png)
Figure 5-3-12 XIP Transfer

**AHB WAIT Transfers**
During XIP transfers, AHB master may insert wait states in the transfer. In this condition, the transfer does not break on interface and continues to fetch the data from slave until all the required data frames are fetched for the ongoing burst. This intermediate data is stored in receive FIFO and is transmitted to AHB interface after WAIT cycles are completed.

**Mode Bits Support**
During a serial transfer, certain devices have the capability to send additional bits that are referred to as Mode bits. The mode bit support can be enabled by setting the SPI_CTRLR0 field of the XIP_MD_BIT_EN register. The actual value of the mode bits to be driven can be programmed by writing into the XIP_MODE_BITS register. The length of the mode bits can be programmed using SPI_CTRLR0field of the XIP_MBL register or XIP_CTRL field of the XIP_MBL register. Mode bits occur immediately after the address phase is completed and follow the same rules as for the address bits. Therefore, serial transfers consist of following phases when mode bit support is enabled:

Instruction Phase > Address Phase > Mode Bits > Wait cycles > Data Phase

Based on the CTRLR0.SPI_FRF value, mode bits are driven as follows:

- If SPI_FRF is Dual, the Mode bits are sent on two lanes.
- If SPI_FRF is Quad, the Mode bits are sent on four lanes.
- If SPI_FRF is Octal, the Mode bits are sent on eight lanes.

#### 5.3.3.2 Process of Writing Data in XIP transfer

&#8195; &#8195; The FMC can write into the memory without software overhead of writing the instruction and address separately inside the transmit buffer.XIP for write feature executes the write transactions directly without software intervention. Assert the xip_en signal while performing write into the controller. After the controller detects such transfer it inserts the address and instruction (XIP_WRITE_WRAP_INST or XIP_WRITE_INCR_INST when SSIC_XIP_WRITE_REG_EN is enabled and XIP_WRAP_INST or XIP_INCR_INST when SSIC_XIP_WRITE_REG_EN is disabled) into the transfer and initiates a write
transaction.

Transfer End Conditions

The transfer ends under the following conditions:

- If IDLE transfer is detected in-between an XIP write transfer.
- Transmit FIFO goes empty.
The interrupt(ssi_txu_intr) is raised when the transmit FIFO goes empty. The interrupt is an underflow interrupt, which is used to indicate the empty state of the transmit FIFO.
For EBT conditions, the data bits sent until the slave is deselected is considered valid, and are transferred to SPI side. The master needs to resume this transfer as a new transfer including the address and instruction phase.

A typical XIP write transfer is shown in Figure 5-3-13
![](./pictures/chapter/2/2-110.png)
Figure 5-3-13 XIP Write Transfer

Note:

Before issuing a write XIP transfer on AHB interface, ensure that the following conditions are met:

- SSIENR is enabled.
- Tx FIFO is empty.
- Tx underflow interrupt is cleared.

If any of these conditions are not met, the controller issues an error response for write XIP transfer.

#### 5.3.3.3 Transmitting Data in DDR Mode

&#8195; &#8195; In DDR mode, data is transmitted on both edges so that it is difficult to sample data correctly. An internal register determines the edge on which the data should be transmitted. This ensures that the receiver is able to get a stable data while sampling.
The internal register (DDR_DRIVE_EDGE) determines the edge on which the data is transmitted. The FMC sends data with respect to baud clock, which is an integral multiple of the internal clock (ssi_clk * BAUDR). The data needs to be transmitted within half clock cycle (BAUDR/2), therefore the maximum value for DDR_DRIVE_EDGE register is equal to [(BAUDR/2)-1]. Data is driven before ((BAUD/2)-TXD_DRIVE_EDGE) ssi_clk before the sampling edge. If the programmed value of DDR_DRIVE_EDGE is 0 then data is transmitted edge-aligned with respect to sclk_out (baud clock). If the programmed value of DDR_DRIVE_EDGE register is set to 1 then the data is
transmitted two ssi_clk before the edge of sclk_out.
In Figure 5-3-14, transmit edge and driving edge of the data are the same. This is default behavior in DDR mode. Figure 2-81, and Figure 2-82 show how data is transmitted using different values of the DDR_DRIVE_EDGE register.
![](./pictures/chapter/2/2-80.png)
Figure 5-3-14 Transmit Data With DDR_DRIVE_EDGE = 0
![](./pictures/chapter/2/2-81.png)
Figure 5-3-15 Transmit Data With DDR_DRIVE_EDGE = 1
![](./pictures/chapter/2/2-82.png)
Figure 5-3-16 Transmit Data With DDR_DRIVE_EDGE = 2

#### 5.3.3.4 Process of Reading Data in Internal DMA Mode

&#8195; &#8195; To read data in internal DMA mode, perform the following steps:

1. Program CTRLR0.TMOD = 1 (SPI write).
2. Program the CTRLR0.SPI_FRF register field with the frame format for SPI transfer.
3. Set transfer characteristics for SPI operation in the CTRLR0, BAUDR, TXFTLR.TXFTHR, and SPI_CTRLR0 registers.
4. Program CTRLR1.NDF with the amount of data to be transmitted to the device.
5. Enable DMA transfers using the DMACR.IDMAE register field.
6. Set the source transfer width in the DMACR.ATW field.
7. Set AXI transfer characteristics using the DMACR.AID, DMACR.AINC, DMACR.APROT, DMACR.ACACHE, and AXIARLEN.ARLEN register fields.
8. Set Source address in the AXIAR0, and AXIAR1 registers.
9. Set device destination address in the SPIAR register.
10. Set instruction code in the SPIDR.SPI_INST register field.
11. Enable the controller using the SSIENR register.

#### 5.3.3.5 Process of Writing Data in Internal DMA Mode

&#8195; &#8195; To write data in internal DMA mode, perform the following steps:

1. Program CTRLR0.TMOD = 1 (SPI write).
2. Program the CTRLR0.SPI_FRF register field with the frame format for SPI transfer.
3. Set transfer characteristics for SPI operation in the CTRLR0, BAUDR, TXFTLR.TXFTHR, and SPI_CTRLR0 registers.
4. Program CTRLR1.NDF with the amount of data to be transmitted to the device.
5. Enable DMA transfers using the DMACR.IDMAE register field.
6. Set the source transfer width in the DMACR.ATW field.
7. Set AXI transfer characteristics using the DMACR.AID, DMACR.AINC, DMACR.APROT, DMACR.ACACHE, and AXIARLEN.ARLEN register fields.
8. Set Source address in the AXIAR0, and AXIAR1 registers.
9. Set device destination address in the SPIAR register.
10. Set instruction code in the SPIDR.SPI_INST register field.
11. Enable the controller using the SSIENR register.

#### 5.3.3.6 Write Operation in Enhanced SPI Modes

&#8195; &#8195; Dual, Quad, or Octal SPI write operations can be divided into three parts:

- Instruction phase
- Address phase
- Data phase
The following register fields are used for a write operation:
- CTRLR0.SPI_FRF - Specifies the format in which the transmission happens for the frame.
- SPI_CTRLR0 (SPI Control Register 0 register) – Specifies length of instruction, address, and data.
- SPI_CTRLR0.INST_L – Specifies length of an instruction (possible values for instruction length are
0, 4, 8, or 16 bits.)
- SPI_CTRLR0.ADDR_L – Specifies address length
- CTRLR0.DFS – Specifies data length.
An instruction takes one FIFO location and address can take more than one FIFO locations. Both the instruction and address must be programmed in the data register (DR). DWC_ssi waits until both have been programmed to start the write operation.
The instruction, address and data can be programmed to send in dual mode/quad mode/octal mode,
which can be selected from the SPI_CTRLR0.TRANS_TYPE and CTRLR0.SPI_FRF fields.

Note:

- If CTRLR0.SPI_FRF is selected to be Standard SPI Format, everything is sent in Standard
SPI mode and SPI_CTRLR0.TRANS_TYPE field is ignored.
- CTRLR0.SPI_FRF is only applicable if CTRLR0.FRF is programmed to 00.

#### 5.3.3.7 Read Operation in Enhanced SPI Modes

&#8195; &#8195; A Dual, Quad, or Octal SPI read operation can be divided into four phases:

- Instruction phase
- Address phase
- Wait cycles
- Data phase
Wait Cycles can be programmed using SPIC_CTRLR0.WAIT_CYCLES field. The wait cycles are introduced for target slave to change their mode from input to output and the wait cycles can vary for different devices.For a READ operation, DWC_ssi sends instruction and control data once and waits until it receives NDF (CTRLR1 register) number of data frames and then de-asserts slave select signal.

### 5.3.4 FMC Register

&#8195; &#8195;This chapter details all possible registers in the controller. They are arranged hierarchically into maps and
blocks (banks).

#### 5.3.4.1 Register Summary

Table 4-1 describes the registers.

| Offset Address |Register |Description|
|  -       |-         |-         |
|0x0|[CTRLR0](#CTRLR0)|Control Register 0|
|0x4|[CTRLR1](#CTRLR1)|Control Register 1|
|0x8|[SSIENR](#SSIENR)|SSI Enable Register|
|0xc|[MWCR](#MWCR)|Microwire Control Register|
|0x10|[SER](#SER)|Slave Enable Register|
|0x14|[BAUDR](#BAUDR)|Baud Rate Select|
|0x18|[TXFTLR](#TXFTLR)|Transmit FIFO Threshold Level|
|0x1c|[RXFTLR](#RXFTLR)|Receive FIFO Threshold Level|
|0x20|[TXFLR](#TXFLR)|Transmit FIFO Level Register|
|0x24|[RXFLR](#RXFLR)|Receive FIFO Level Register|
|0x28|[SR](#SR)|Status Register|
|0x2c|[IMR](#IMR)|Interrupt Mask Register|
|0x30|[ISR](#ISR)|Interrupt Status Register|
|0x34|[RISR](#RISR)|Raw Interrupt Status Register|
|0x38|[TXEICR](#TXEICR)|Transmit FIFO Error Interrupt Clear Registers|
|0x3c|[RXOICR](#RXOICR)|Receive FIFO Overflow Interrupt Clear Register|
|0x40|[RXUICR](#RXUICR)|Receive FIFO Underflow Interrupt Clear Register|
|0x44|[MSTICR](#MSTICR)|Multi-Master Interrupt Clear Register|
|0x48|[ICR](#ICR)|Interrupt Clear Register|
|0x4c|[DMACR](#DMACR)|DMA Control Register|
|0x50|[DMATDLR](#DMATDLR)|DMA Transmit Data Level|
|0x50|[AXIAWLEN](#AXIAWLEN)|Destination Burst Length|
|0x54|[DMARDLR](#DMARDLR)|DMA Receive Data Level|
|0x54|[AXIARLEN](#AXIARLEN)|Source Burst Length|
|0x58|[IDR](#IDR)|Identification Register|
|0x5c|[SSIC_VERSION_ID](#SSIC_VERSION_ID)|Component version Register|
|0x60+i*0x4|[DRx](#DRx(for i = 0; i <= 35))(for i = 0; i <= 35)| Data Register|
|0x68|[SSI_CTRL](#SSI_CTRL)|Control Register|
|0xf0|[RX_SAMPLE_DELAY](#RX_SAMPLE_DELAY)|RX Sample Delay Register|
|0xf4|[SPI_CTRLR0](#SPI_CTRLR0)|SPI_CTRLR0 - SPI Control Register|
|0xf8|[DDR_DRIVE_EDGE](#DDR_DRIVE_EDGE)|DDR_DRIVE_EDGE - Transmit Drive Edge Register|
|0xfc|[XIP_MODE_BITS](#XIP_MODE_BITS)|eXecute in Place - Mode bits|
|0x100|[XIP_INCR_INST](#XIP_INCR_INST)|XIP_INCR_INST - XIP INCR transfer opcode|
|0x104|[XIP_WRAP_INST](#XIP_WRAP_INST)|XIP_WRAP_INST - XIP WRAP transfer opcode|
|0x108|[XIP_CTRL](#XIP_CTRL)|XIP_CTRL - XIP Control Register|
|0x10c|[XIP_SER](#XIP_SER)|Slave Enable Register|
|0x110|[XRXOICR](#XRXOICR)|XIP Receive FIFO Overflow Interrupt Clear Register|
|0x114|[XIP_CNT_TIME_OUT](#XIP_CNT_TIME_OUT)|XIP time out register for continuous transfers|
|0x118|[SPI_CTRLR1](#SPI_CTRLR1)|SPI Control 1 register|
|0x11c|[SPITECR](#SPITECR)|SPI Transmit Error Interrupt Clear Register|
|0x120|[SPIDR](#SPIDR)|SPI Device Register|
|0x124|[SPIAR](#SPIAR)| SPI Device Address Register|
|0x128|[AXIAR0](#AXIAR0)| AXI Address Register 0|
|0x12c|[AXIAR1](#AXIAR1)|AXI Address Register 1|
|0x130|[AXIECR](#AXIECR)|AXI Master Error Interrupt Clear Register|
|0x134|[DONECR](#DONECR)|Transfer Done Clear Interrupt Clear Register |
|0x140|[XIP_WRITE_INCR_INST](#XIP_WRITE_INCR_INST)|XIP_WRITE_INCR_INST - XIP Write INCR transfer opcode|
|0x144|[XIP_WRITE_WRAP_INST](#XIP_WRITE_WRAP_INST)|XIP_WRITE_WRAP_INST - XIP Write WRAP transfer opcode|
|0x148|[XIP_WRITE_CTRL](#XIP_WRITE_CTRL)|XIP_WRITE_CTRL - XIP Write Control Register|

#### 5.3.4.2 Register Descriptions

**<a id="CTRLR0"></a>CTRLR0**

CTRLR0 is a Control Register 0
Offset Address: 0x0   Total Reset Value:0x00004007

| Bits     |Access | Name  |  Description      | Reset |
|----------|-------|-------|-------------------|-------|
|  31   |  * Varies   | SSI_IS_MST   |  This field selects if SPI is working in Master or Slave mode <br>Values:  <br>- 0x1 (MASTER) <br>- 0x0 (SLAVE)| 0x0|
|  30:26   |  R|   RSVD_CTRLR0_26_31      | Reserved bits - read as zero | 0x0 |
|  25   | * Varies   |SPI_DWS_EN   |  Enable Dynamic wait states in SPI mode of operation. <br>Values:<br>- 0x0 (DISABLE): Disable SPI Dynamic Wait State <br> - 0x1 (ENABLE): Enable SPI Dynamic Wait State        | 0x0 |
|  24   | * Varies |SPI_HYPERBUS_EN |  SPI Hyperbus Frame format enable:<br>Values:<br>0x0 (DISABLE): Disable Hyperbus Format <br>0x1 (ENABLE): Enable Hyperbus Format          |    0x0   |
|  23:22 | * Varies   | SPI_FRF  |      SPI Frame Format:<br>Values: -<br> 0x0 (SPI_STANDARD): Standard SPI Format <br>- 0x1 (SPI_DUAL): Dual SPI Format <br>- 0x2 (SPI_QUAD): Quad SPI Format <br>- 0x3 (SPI_OCTAL): Octal SPI Format   |   0x0    |
|  21:20  |R  |  RSVD_CTRLR0_20_21 |   Reserved bits - read as zero  |  0x0  |
|  19:16  |  R/W   |   CFS   |   Control Frame Size.|      0x0        |
|  15 |   R    | RSVD_CTRLR0_15   |    Reserved bits - read as zero  |   0x0       |
|  14   | R/W    |   SSTE    |       Slave Select Toggle Enable. <br>Values: <br>- 0x1 (TOGGLE_EN): ss_**n line will toggle between consecutive data frames, with the serial clock (sclk) being held to its default value while ss***n is high <br>0x0 (TOGGLE_DISABLE): ss**_n will stay low and sclk will run continuously for the duration of the transfer|     0x1         |
|13 |* Varies| SRL|   Shift Register Loop. Used for testing purposes only.<br>Values: <br>0x1 (TESTING_MODE): Test Mode Operation <br>- 0x0 (NORMAL_MODE): Normal mode operation |   0x0   |
|12|R/W|SLV_OE|Slave Output Enable.<br>Values: <br>- 0x1 (DISABLED): Slave Output is disabled <br>-0x0 (ENABLED): Slave Output is enabled  |   0x0    |
|  11:10   | R/W    |  TMOD   |       Transfer Mode. <br>Values: <br> - 0x0 (TX_AND_RX): Transmit & Receive; Not Applicable in enhanced SPI operating mode or when SSIC_HAS_TX_RX_EN is set to 0 <br> - 0x1 (TX_ONLY): Transmit only mode; Or Write in enhanced SPI operating mode <br>- 0x2 (RX_ONLY): Receive only mode; Or Read in enhanced SPI operating mode<br> - 0x3 (EEPROM_READ): EEPROM Read mode; Not Applicable in enhanced SPI operating mode  |   0x0  |
|  9   |* Varies    |    SCPOL  |     Serial Clock Polarity. <br>Values:  <br>- 0x0 (INACTIVE_HIGH): Inactive state of serial clock is low - 0x1 (INACTIVE_LOW): Inactive state of serial clock is high | 0x0 |
|  8   | * Varies   |   SCPH   |   Serial Clock Phase.<br>Values:  <br>- 0x1 (START_BIT): Serial clock toggles at start of first bit <br>- 0x0 (MIDDLE_BIT): Serial clock toggles in middle of first bit    |   0x0 |
|  7:6 | * Varies |  FRF  |  Frame Format: 0x0 (SPI): Motorola SPI Frame Format | 0x0|
|  5   | R  |RSVD_CTRLR0_5 | Reserved bits - read as zero| 0x0|
|  4:0 |R/W |  DFS |  Data Frame Size.Note: When SSIC_SPI_MODE is set to "Dual", "Quad" or "Octal" mode and SPI_FRF is not set to 2'b00: - DFS value must be a multiple of 2 if SPI_FRF = 01 - DFS value must be multiple of 4 if SPI_FRF = 10 - DFS value must be multiple of 8 if SPI_FRF = 11|  0x7 |

**<a id="CTRLR1"></a>CTRLR1**

CTRLR1 is a Control Register 1
Offset Address: 0x4   Total Reset Value:0x0

| Bits     |Access | Name  |  Description      | Reset |
|----------|-------|-------|-------------------|-------|
| 31:16 | R | RSVD_CTRLR1 | Reserved bits - read as zero| 0x0 |
| 15:0  |R/W | NDF  | Number of Data Frames. When TMOD = 10 or TMOD = 11 , this register field sets the number of data frames to be continuously received by the SPI. The SPI continues to receive serial data until the number of data frames received is equal to this register value plus 1,which enables you to receive up to 64 KB of data in a continuous transfer. When SPI_CTRLR0.CLK_STRETCH_EN=1 and TMOD = 01, this register field sets the number of data frames to be continously transmitted by SPI. If the Transmit FIFO goes empty in-between, SPI masks the serial clock (sclk_out) and wait for rest of the data until the programmed amount of frames are transferred successfully.When the SPI is configured as a serial slave, the transfer continues for as long as the slave is selected. Therefore, this register serves no purpose and is not present when the SPI is configured as a serial slave.| 0x0|

**<a id="SSIENR"></a>SSIENR**

SSIENR is a SSI Enable Register
Offset Address: 0x8   Total Reset Value:0x0

| Bits     |Access | Name  |  Description      | Reset |
|----------|-------|-------|-------------------|-------|
|31:1 |R |RSVD_SSIENR |Reserved bits - read as zero|0x0|
|0 |R/W|SSIC_EN | SSI Enable.Enables and disables all FMC operations. When disabled, all serial transfers are halted immediately. Transmit and receive FIFO buffers are cleared when the device is disabled. It is impossible to program some of the FMC control registers when enabled. When disabled, the ssi sleep output is set (after delay) to inform the system that it is safe to remove the ssi_clk, thus saving power consumption in the system. <br> Values:  <br> - 0x1 (ENABLED): Enables FMC<br> - 0x0 (DISABLE): Disables FMC|0x0|

**<a id="MWCR"></a>MWCR**

MWCR is a Microwire Control Register
Offset Address: 0xc   Total Reset Value:0x0

| Bits     |Access | Name  |  Description      | Reset |
|----------|-------|-------|-------------------|-------|
|31:3 | R |RSVD_MWCR|Reserved bits - read as zero|0x0|
|2| * Varies| MHS| Microwire Handshaking.<br> Values: <br> - 0x1 (ENABLED): handshaking interface is enabled<br> - 0x0 (DISABLE): handshaking interface is disabled|0x0|
|1| R/W|MDD | Microwire Control.<br> Values: <br> - 0x1 (TRANSMIT): SSI transmits data<br> - 0x0 (RECEIVE): SSI receives data|0x0|
|0 |R/W |MWMOD |Microwire Transfer Mode. <br>Values: <br>- 0x1 (SEQUENTIAL): Sequential Transfer<br>-0x0 (NON_SEQUENTIAL): Non-Sequential Transfer|0x0|

**<a id="SER"></a>SER**

SER is a Slave Enable Register
Offset Address: 0x10   Total Reset Value:0x0

| Bits     |Access | Name  |  Description      | Reset |
|----------|-------|-------|-------------------|-------|
|31:y|R | RSVD_SER |Reserved bits - read as zero| 0x0|
|x:0 |R/W |SER |Slave Select Enable Flag.Each bit in this register corresponds to a slave select line (ss_x_n) from the controller. When a bit in this register is set (1), the corresponding slave select line from the master is activated when a serial transfer begins. It should be noted that setting or clearing bits in this register have no effect on the corresponding slave select outputs until a Before beginning a transfer, you should enable the bit in this register that corresponds to the slave device with which the master wants to communicate. When not operating in broadcast mode, only one bit in this field should be set.|0x0|

**<a id="BAUDR"></a>BAUDR**

BAUDR is a Baud Rate Select
Offset Address: 0x14   Total Reset Value:0x0

| Bits     |Access | Name  |  Description      | Reset |
|----------|-------|-------|-------------------|-------|
|31:16|R | RSVD_BAUDR_16_31 |Reserved bits - read as zero| 0x0|
|15:1|R/W | SCKDV |SSI Clock Divider.The LSB for this field is always set to 0 and is unaffected by a write operation, which ensures an even value is held in this register. If the value is 0, the serial output clock (sclk_out) is disabled. The frequency of the sclk_out is derived from the following equation:Fsclk_out = Fssi_clk/BAUDR where BAUDR is any even value between 2 and 65534 (BAUDR = {SCKDV*2}). For example: for Fssi_clk = 3.6864MHz and BAUDR =2 Fsclk_out =3.6864/2 = 1.8432MHz|SSIC_DFLT_BAUDR/2|
|0 |R|RSVD_BAUDR_0 | Reserved bits - read as zero|0x0|

**<a id="TXFTLR"></a>TXFTLR**

TXFTLR is a Transmit FIFO Threshold Level
Offset Address: 0x18   Total Reset Value:0x0

| Bits     |Access | Name  |  Description      | Reset |
|----------|-------|-------|-------------------|-------|
|31:y |R |RSVD_TXFTHR |Reserved bits - read as zero| 0x0|
|x:16 |* Varies |TXFTHR |Transfer start FIFO level.Used to control the level of entries in transmit FIFO above which transfer will start on serial line. This register can be used to ensure that sufficient data is present in transmit FIFO before starting a write operation on serial line. In Internal DMA mode, this field sets the minimum amount of data frames present in the FIFO after which the controller starts the transfer.|0x0|
|15:y | R |RSVD_TXFTLR|Reserved bits - read as zero| 0x0|
|x:0  |R/W | TFT |Transmit FIFO Threshold.Controls the level of entries (or below) at which the transmit FIFO controller triggers an interrupt. The FIFO depth is configurable in the range 8-256; this register is sized to the number of address bits needed to access the FIFO. If you attempt to set this value greater than or equal to the depth of the FIFO, this field is not written and retains its current value. When the number of transmit FIFO entries is less than or equal to this value, the transmit FIFO empty interrupt is triggered.|0x0|

**<a id="RXFTLR"></a>RXFTLR**

RXFTLR is a Receive FIFO Threshold Level
Offset Address: 0x1c   Total Reset Value:0x0

| Bits     |Access | Name  |  Description      | Reset |
|----------|-------|-------|-------------------|-------|
|31:y|R | RSVD_RXFTLR |Reserved bits - read as zero|0x0|
|x:0 |R/W |RFT|Receive FIFO Threshold.Controls the level of entries (or above) at which the receive FIFO controller triggers an interrupt. The FIFO depth is configurable in the range 8-256. This register is sized to the number of address bits needed to access the FIFO. If you attempt to set this value greater than the depth of the FIFO, this field is not written and retains its current value. When the number of receive FIFO entries is greater than or equal to this value + 1, the receive FIFO full interrupt is triggered. |0x0|

**<a id="TXFLR"></a>TXFLR**

TXFLR is a Transmit FIFO Level Register
Offset Address: 0x20   Total Reset Value:0x0

| Bits     |Access | Name  |  Description      | Reset |
|----------|-------|-------|-------------------|-------|
|31:y |R |RSVD_TXFLR |Reserved bits - read as zero| 0x0|
|x:0 |R |TXTFL |Transmit FIFO Level.Contains the number of valid data entries in the transmit FIFO.| 0x0|

**<a id="RXFLR"></a>RXFLR**

RXFLR is a Receive FIFO Level Register
Offset Address: 0x24   Total Reset Value:0x0

| Bits     |Access | Name  |  Description      | Reset |
|----------|-------|-------|-------------------|-------|
|31:y | R |RSVD_RXFLR|Reserved bits - read as zero|0x0|
|x:0 | R |RXTFL|Receive FIFO Level.Contains the number of valid data entries in the receive FIFO.|0x0|

**<a id="SR"></a>SR**

SR is a Status Register
Offset Address: 0x28   Total Reset Value:0x00000006

| Bits     |Name  |  Access | Description      | Reset  |
|----------|-------|-------|-------------------|-------|
|31:15| R | CMPLTD_DF|Completed Data frames This field indicates total data frames transferred in the previous internal DMA transfer| 0x0|
|14:7 |R |RSVD_SR *|Reserved bits - read as zero|0x0|
|6 |R|DCOL |Data Collision Error.This bit will be set if ss_in_n input is asserted by other master, when the controller is in the middle of the transfer. This informs the processor that the last data transfer was halted before completion. This bit is cleared when read. <br>Values: <br>- 0x1 (TX_COLLISION_ERROR): Transmit Data Collision Error<br>- 0x0 (NO_ERROR_CONDITION): No Error|0x0|
|5 |R |TXE |Transmission Error. <br>Values: <br>- 0x1 (TX_ERROR): Transmission Error <br>- 0x0 (NO_ERROR): No Error|0x0|
|4 |R|RFF | Receive FIFO Full.When the receive FIFO is completely full, this bit is set. When the receive FIFO contains one or more empty location, this bit is cleared.<br>Values: <br>- 0x1 (FULL): Receive FIFO is full<br>- 0x0 (NOT_FULL): Receive FIFO is not full|0x0|
|3 |R |RFNE |Receive FIFO Not Empty.Set when the receive FIFO contains one or more entries and is cleared when the receive FIFO is empty. This bit can be polled by software to completely empty the receive FIFO.<br>Values: <br>- 0x1 (NOT_EMPTY): Receive FIFO is not empty<br>- 0x0 (EMPTY): Receive FIFO is empty| 0x0|
|2 |R |TFE |Transmit FIFO Empty.When the transmit FIFO is completely empty, this bit is set. When the transmit FIFO contains one or more valid entries, this bit is cleared. This bit field does not request an interrupt.<br>Values: <br>- 0x1 (EMPTY): Transmit FIFO is empty<br>- 0x0 (NOT_EMPTY): Transmit FIFO is not empty|0x1|
|1 |R |TFNF |Transmit FIFO Not Full.Set when the transmit FIFO contains one or more empty locations, and is cleared when the FIFO is full.<br>Values: <br>- 0x1 (NOT_FULL): Tx FIFO is not Full<br>- 0x0 (FULL): Tx FIFO is full|0x1|
|0 |R |BUSY| SSI Busy Flag.When set, indicates that a serial transfer is in progress; when cleared indicates that the controller is idle or disabled.<br>Values:<br> - 0x1 (ACTIVE): FMC is actively transferring data<br>- 0x0 (INACTIVE): FMC is idle or disabled|0x0|

**<a id="IMR"></a>IMR**

IMR is an Interrupt Mask Register
Offset Address: 0x2c   Total Reset Value:0x0000003f

| Bits     |Access | Name  |  Description      | Reset |
|----------|-------|-------|-------------------|-------|
|31:12 |R |RSVD_12_32_IMR |Reserved bits - read as zero|0x0|
|11 |* Varies|DONEM  |SSI Done Interrupt Mask<br>Values: <br>- 0x1 (UNMASKED): ssi_done_intr interrupt is not masked<br>- 0x0 (MASKED): ssi_done_intr interrupt is masked|0x0|
|10 |* Varies|SPITEM|  SPI Transmit Error Interrupt Mask<br>Values:<br> - 0x1 (UNMASKED): ssi_spite_intr interrupt is not masked<br>- 0x0 (MASKED): ssi_spite_intr interrupt is masked| 0x0|
|9 |R |RSVD_9_IMR |Reserved bits - read as zero|0x0|
|8| * Varies|AXIEM|  AXI Error Interrupt Mask <br>Values: <br>- 0x1 (UNMASKED): ssi_axie_intr interrupt is not masked<br>- 0x0 (MASKED): ssi_axie_intr interrupt is masked|0x0|
|7 | * Varies|TXUIM| Transmit FIFO Underflow Interrupt Mask<br>Values: <br>- 0x1 (UNMASKED): ssi_txu_intr interrupt is not masked<br>- 0x0 (MASKED): ssi_txu_intr interrupt is masked|0x0|
|6 |* Varies|XRXOIM | XIP Receive FIFO Overflow Interrupt Mask<br>Values: <br>- 0x1 (UNMASKED): ssi_xrxo_intr interrupt is not masked<br>- 0x0 (MASKED): ssi_xrxo_intr interrupt is masked|0x0|
|5 |* Varies|MSTIM | Multi-Master Contention Interrupt Mask. This bit field is not present if the controller is configured as a serial-master device <br>Values: <br>- 0x1 (UNMASKED): ssi_mst_intr interrupt is not masked<br>- 0x0 (MASKED): ssi_mst_intr interrupt is masked|0x1|
|4 |R/W| RXFIM |Receive FIFO Full Interrupt Mask<br>Values:<br> - 0x1 (UNMASKED): ssi_rxf_intr interrupt is not masked<br>- 0x0 (MASKED): ssi_rxf_intr interrupt is masked|0x1|
|3 |R/W |RXOIM |Receive FIFO Overflow Interrupt Mask<br>Values:<br> - 0x1 (UNMASKED): ssi_rxo_intr interrupt is not masked<br>- 0x0 (MASKED): ssi_rxo_intr interrupt is masked|0x1|
|2 |R/W |RXUIM |Receive FIFO Underflow Interrupt MaskValues:  0x1 (UNMASKED): ssi_rxu_intr interrupt is not masked 0x0 (MASKED): ssi_rxu_intr interrupt is masked | 0x1|
|1 |R/W |TXOIM| Transmit FIFO Overflow Interrupt Mask<br>Values:<br> - 0x1 (UNMASKED): ssi_txo_intr interrupt is not masked<br>- 0x0 (MASKED): ssi_txo_intr interrupt is masked| 0x1|
|0 |R/W |TXEIM |Transmit FIFO Empty Interrupt Mask<br>Values: <br>- 0x1 (UNMASKED): ssi_txe_intr interrupt is not masked<br>- 0x0 (MASKED): ssi_txe_intr interrupt is masked|0x1|

**<a id="ISR"></a>ISR**

ISR is an Interrupt Status Register
Offset Address: 0x30   Total Reset Value:0x0

| Bits     |Access | Name  |  Description      | Reset |
|----------|-------|-------|-------------------|-------|
|31:12 |R|RSVD_12_32_RISR | Reserved bits - read as zero|0x0|
|11 |R |DONES |SSI Done Interrupt Status<br>Values: <br>- 0x1 (ACTIVE): ssi_done_intr interrupt is active after masking<br>- 0x0 (INACTIVE): ssi_done_intr interrupt is not active after masking|0x0|
|10 |R |SPITES |SPI Transmit Error Interrupt<br>Values:<br> - 0x1 (ACTIVE): ssi_spite_intr interrupt is active after masking<br>- 0x0 (INACTIVE): ssi_spite_intr interrupt is not active after masking|0x0|
|9 |R |RSVD_9_RISR |Reserved bits - read as zero| 0x0|
|8 | R|AXIES| AXI Error Interrupt Status<br>Values:<br> - 0x1 (ACTIVE): ssi_axie_intr interrupt is active after masking<br>- 0x0 (INACTIVE): ssi_axie_intr interrupt is not active after masking|0x0|
|7 |R |TXUIS |Transmit FIFO Underflow Interrupt Status<br>Values:<br> - 0x1 (ACTIVE): ssi_txu_intr interrupt is active after masking<br>- 0x0 (INACTIVE): ssi_txu_intr interrupt is not active after masking| 0x0|
|6| R |XRXOIS| XIP Receive FIFO Overflow Interrupt Status<br>Values:<br> - 0x1 (ACTIVE): ssi_xrxo_intr interrupt is active after masking<br>- 0x0 (INACTIVE): ssi_xrxo_intr interrupt is not active after masking|0x0|
|5|R|  MSTIS |Multi-Master Contention Interrupt Status. This bit field is not present if the controller is configured as a serial-slave device.<br>Values:<br> - 0x1 (ACTIVE): ssi_mst_intr interrupt is active after masking<br>- 0x0 (INACTIVE): ssi_mst_intr interrupt is not active after masking| 0x0|
|4 |R|RXFIS|  Receive FIFO Full Interrupt Status<br>Values: <br>- 0x1 (ACTIVE): ssi_rxf_intr interrupt is active after masking<br>- 0x0 (INACTIVE): ssi_rxf_intr interrupt is not active after masking|0x0|
|3 |R |RXOIS |Receive FIFO Overflow Interrupt Status<br>Values: <br>- 0x1 (ACTIVE): ssi_rxo_intr interrupt is active after masking<br>- 0x0 (INACTIVE): ssi_rxo_intr interrupt is not active after masking|0x0|
|2 |R |RXUIS |Receive FIFO Underflow Interrupt Status<br>Values:<br> - 0x1 (ACTIVE): ssi_rxu_intr interrupt is active after masking<br>- 0x0 (INACTIVE): ssi_rxu_intr interrupt is not active after masking| 0x0|
|1 |R |TXOIS |Transmit FIFO Overflow Interrupt Status<br>Values: <br>- 0x1 (ACTIVE): ssi_txo_intr interrupt is active after masking<br>- 0x0 (INACTIVE): ssi_txo_intr interrupt is not active after masking| 0x0|
|0 |R |TXEIS |Transmit FIFO Empty Interrupt Status<br>Values: <br>- 0x1 (ACTIVE): ssi_txe_intr interrupt is active after masking<br>- 0x0 (INACTIVE): ssi_txe_intr interrupt is not active after masking| 0x0|

**<a id="RISR"></a>RISR**

RISR is a Raw Interrupt Status Register
Offset Address: 0x34   Total Reset Value:0x0

| Bits     |Access | Name  |  Description      | Reset |
|----------|-------|-------|-------------------|-------|
|31:12|R | RSVD_12_32_RISR |Reserved bits - read as zero|0x0|
|11 |R |DONER |SSI Done Interrupt Raw Status<br>Values: <br>- 0x1 (ACTIVE): ssi_done_intr interrupt is active prior to masking<br>- 0x0 (INACTIVE): ssi_done_intr interrupt is not active prior masking|0x0|
|10 |R |SPITER |SPI Transmit Error Interrupt status.This bit gets set, If SPI Master fails to get a READY status from the slave until the amount of time defined in SPI_CTRLR1.MAX_WS field, then it will stop the SPI transfer and the FIFO is flushed (in case of write operation).<br>Values: <br>- 0x1 (ACTIVE): ssi_spite_intr interrupt is active prior to masking<br>- 0x0 (INACTIVE): ssi_spite_intr interrupt is not active prior to masking |0x0|
|9 |R |RSVD_9_RISR |Reserved bits - read as zero| 0x0|
|8 |R |AXIER |AXI Error Interrupt Raw Status<br>Values:<br> -0x1 (ACTIVE): ssi_axie_intr interrupt is active prior to masking<br> - 0x0 (INACTIVE): ssi_axie_intr interrupt is not active prior masking| 0x0|
|7 |R |TXUIR |Transmit FIFO Underflow Interrupt Raw Status<br>Values:<br> - 0x1 (ACTIVE): ssi_txu_intr interrupt is active prior to masking<br>- 0x0 (INACTIVE): ssi_txu_intr interrupt is not active prior masking| 0x0|
|6 |R |XRXOIR |XIP Receive FIFO Overflow Raw Interrupt Status<br>Values:<br> - 0x1 (ACTIVE): ssi_xrxo_intr interrupt is active prior to masking<br>- 0x0 (INACTIVE): ssi_xrxo_intr interrupt is not active prior masking| 0x0|
|5 |R|MSTIR | Multi-Master Contention Raw Interrupt Status. <br>Values:<br> - 0x1 (ACTIVE): ssi_mst_intr interrupt is active prior to masking<br>- 0x0 (INACTIVE): ssi_mst_intr interrupt is not active prior masking| 0x0|
|4 |R |RXFIR |Receive FIFO Full Raw Interrupt Status<br>Values:<br> - 0x1 (ACTIVE): ssi_rxf_intr interrupt is active prior to masking<br>- 0x0 (INACTIVE): ssi_rxf_intr interrupt is not active prior masking| 0x0|
|3 |R |RXOIR |Receive FIFO Overflow Raw Interrupt Status<br>Values: <br>- 0x1 (ACTIVE): ssi_rxo_intr interrupt is active prior to masking<br>- 0x0 (INACTIVE): ssi_rxo_intr interrupt is not active prior masking|0x0|
|2 |R |RXUIR |Receive FIFO Underflow Raw Interrupt Status<br>Values:<br> - 0x1 (ACTIVE): ssi_rxu_intr interrupt is active prior to masking<br>-0x0 (INACTIVE): ssi_rxu_intr interrupt is not active prior masking|0x0|
|1|R | TXOIR |Transmit FIFO Overflow Raw Interrupt Status<br>Values:<br> - 0x1 (ACTIVE): ssi_txo_intr interrupt is active prior to masking<br>- 0x0 (INACTIVE): ssi_txo_intr interrupt is not active prior masking|0x0|
|0 |R |TXEIR |Transmit FIFO Empty Raw Interrupt Status<br>Values: <br>- 0x1 (ACTIVE): ssi_txe_intr interrupt is active prior to masking<br>- 0x0 (INACTIVE): ssi_txe_intr interrupt is not active prior masking|0x0|

**<a id="TXEICR"></a>TXEICR**

TXEICR is a Transmit FIFO Error Interrupt Clear Registers
Offset Address: 0x38   Total Reset Value:0x0

| Bits     |Access | Name  |  Description      | Reset |
|----------|-------|-------|-------------------|-------|
|31:1 |R |RSVD_TXEICR |Reserved bits - read as zero| 0x0|
|0 |RC |TXEICR| Clear Transmit FIFO Overflow/Underflow Interrupt.This register reflects the status of the interrupt. A read from this register clears the ssi_txo_intr/ssi_txu_intr interrupt; writing has no effect.| 0x0|

**<a id="RXOICR"></a>RXOICR**

RXOICR is a Receive FIFO Overflow Interrupt Clear Register
Offset Address: 0x3c   Total Reset Value:0x0

| Bits     |Access | Name  |  Description      | Reset |
|----------|-------|-------|-------------------|-------|
|31:1 | R |RSVD_RXOICR|Reserved bits - read as zero| 0x0|
|0 |RC |RXOICR |Clear Receive FIFO Overflow Interrupt.This register reflects the status of the interrupt. A read from this register clears the ssi_rxo_intr interrupt; writing has no effect.|0x0|

**<a id="RXUICR"></a>RXUICR**

RXUICR is a Receive FIFO Underflow Interrupt Clear Register
Offset Address: 0x40   Total Reset Value:0x0

| Bits     |Access | Name  |  Description      | Reset |
|----------|-------|-------|-------------------|-------|
|31:1 | R |RSVD_RXUICR|Reserved bits - read as zero| 0x0|
|0 |RC|RXUICR | Clear Receive FIFO Underflow Interrupt.This register reflects the status of the interrupt. A read from this register clears the ssi_rxu_intr interrupt; writing has no effect.|0x0|

**<a id="MSTICR"></a>MSTICR**

MSTICR is a Multi-Master Interrupt Clear Register
Offset Address: 0x44   Total Reset Value:0x0

| Bits     |Access | Name  |  Description      | Reset |
|----------|-------|-------|-------------------|-------|
|31:1 | R |RSVD_MSTICR|Reserved bits - read as zero| 0x0|
|0|RC | MSTICR |Clear Multi-Master Contention Interrupt.This register reflects the status of the interrupt. A read from this register clears the ssi_mst_intr interrupt; writing has no effect.| 0x0|

**<a id="ICR"></a>ICR**

ICR is an Interrupt Clear Register
Offset Address: 0x48   Total Reset Value:0x0

| Bits     |Access | Name  |  Description      | Reset |
|----------|-------|-------|-------------------|-------|
|31:1 | R |RSVD_ICR|Reserved bits - read as zero| 0x0|
|0 |RC|ICR | Clear Interrupts.This register is set if any of the interrupts below are active. A read clears the ssi_txo_intr, ssi_rxu_intr, ssi_rxo_intr, and the ssi_mst_intr interrupts. Writing to this register has no effect.| 0x0|

**<a id="DMACR"></a>DMACR**

DMACR is a DMA Control Register
Offset Address: 0x4c   Total Reset Value:0x0

| Bits     |Access | Name  |  Description      | Reset |
|----------|-------|-------|-------------------|-------|
|31:y |R |RSVD_DMACR |Reserved bits - read as zero| 0x0|
|x:15|* Varies | AID |AXI awid/arid signal value.|0x0|
|14:12 |* Varies |APROT |AXI arprot/awprot signal value.|0x0|
|11:8 |* Varies|ACACHE | AXI arcache/awcache signal value.|0x0|
|7 | R |RSVD_DMACR7|Reserved bits - read as zero| 0x0|
|6|* Varies|  AINC |Address Increment. Indicates whether to increment the AXI address on every transfer. 1 = Increment 0 = No Change Note: Increment aligns the address to the next DMACR.ATW boundary| 0x0|
|5 |R |RSVD_DMACR5 |Reserved bits - read as zero|0x0|
|4:3 |* Varies |ATW |AXI transfer width for DMA transfers mapped to arsize/awsize. This value must be less than or equal to SSIC_AXI_DW.<br> Values:<br>0x0: 1 byte<br>0x1: 2 bytes<br>0x2: 4 bytes<br>0x3: 8 bytesNote: When SSIC_AXI_DW is set to 32 bits, if user programs this field to 0x8(3 bytes). The controller will use 4 bytes as transfer size for the AXI transfers.|0x0|
|4:3 |* Varies |ATW |AXI transfer width for DMA transfers mapped to arsize/awsize. This value must be less than or equal to SSIC_AXI_DW.<br> Values:<br>0x0: 1 byte<br>0x1: 2 bytes<br>0x2: 4 bytes<br>0x3: 8 bytes<br>Note: When SSIC_AXI_DW is set to 32 bits, if user programs this field to 0x8(3 bytes). The controller will use 4 bytes as transfer size for the AXI transfers.|0x0|
|2 |* Varies |IDMAE |Internal DMA Enable. This bit should be enabled only when CTRLR0.FRF = 0 (Motorola SPI) and CTRLR0.SPI_FRF > 0.|0x0|
|1 |* Varies|TDMAE |Transmit DMA Enable. This bit enables/disables the transmit FIFO DMA channel.<br>Values: <br>- 0x1 (ENABLED): Transmit DMA enabled<br>- 0x0 (DISABLE): Transmit DMA disabled|0x0|
|0 |* Varies|RDMAE | Receive DMA Enable. This bit enables/disables the receive FIFO DMA channel.<br>Values:<br> - 0x1 (ENABLED): Receive DMA enabled<br>- 0x0 (DISABLE): Receive DMA disabled| 0x0|

**<a id="DMATDLR"></a>DMATDLR**

DMATDLR is a DMA Transmit Data Level Register
Offset Address: 0x50   Total Reset Value:0x0

| Bits     |Access | Name  |  Description      | Reset |
|----------|-------|-------|-------------------|-------|
|31:y | R|RSVD_DMATDLR| Reserved bits - read as zero| 0x0|
|x:0|R/W | DMATDL |Transmit Data Level. This bit field controls the level at which a DMA request is made by the transmit logic. It is equal to the watermark level; that is, the dma_tx_req signal is generated when the number of valid data entries in the transmit FIFO is equal to or below this field value, and TDMAE = 1.|0x0|

**<a id="AXIAWLEN"></a>AXIAWLEN**

AXIAWLEN is a Destination Burst Length Register
Offset Address: 0x50   Total Reset Value:0x0

| Bits     |Access | Name  |  Description      | Reset |
|----------|-------|-------|-------------------|-------|
|31:y|R | RSVD_AXIAWLEN2 |Reserved bits - read as zero| 0x0|
|x:8 |R/W |AWLEN |Destination Burst Length|SSIC_DFLT_AWLEN|
|7:0 |R| RSVD_AXIAWLEN| Reserved bits - read as zero| 0x0|

**<a id="DMARDLR"></a>DMARDLR**

DMARDLR is a DMA Receive Data Level Register
Offset Address: 0x54   Total Reset Value:0x0

| Bits     |Access | Name  |  Description      | Reset |
|----------|-------|-------|-------------------|-------|
|31:y |R |RSVD_DMARDLR |Reserved bits - read as zero|0x0|
|x:0| R/W| DMARDL| Receive Data Level. This bit field controls the level at which a DMA request is made by the receive logic. The watermark level = DMARDL+1; that is,dma_rx_req is generated when the number of valid data entries in the receive FIFO is equal to or above this field value + 1, and RDMAE=1.|0x0|

**<a id="AXIARLEN"></a>AXIARLEN**

AXIARLEN is an Source Burst Length Register
Offset Address: 0x54   Total Reset Value:0x0

| Bits     |Access | Name  |  Description      | Reset |
|----------|-------|-------|-------------------|-------|
|31:y |R|RSVD_AXIARLEN2 | Reserved bits - read as zero|0x0|
|x:8|R/W | ARLEN |Source Burst Length| SSIC_DFLT_ARLEN|
|7:0| R| RSVD_AXIARLEN| Reserved bits - read as zero|0x0|

**<a id="IDR"></a>IDR**

IDR is an Identification Register
Offset Address: 0x58   Total Reset Value:0xha1b2c3d5

| Bits     |Access | Name  |  Description      | Reset |
|----------|-------|-------|-------------------|-------|
|31:0|R | IDCODE |Identification code. The register contains the peripheral's identification code, which is written into the register at configuration time using CoreConsultant.| 0xha1b2c3d5|

**<a id="SSIC_VERSION_ID"></a>SSIC_VERSION_ID**

SSIC_VERSION_ID is a component version register
Offset Address: 0x5c   Total Reset Value:0x3130332a

| Bits     |Access | Name  |  Description      | Reset |
|----------|-------|-------|-------------------|-------|
|31:0|R| SSIC_COMP_VERSION  |Contains the hex representation of the Synopsys component version. Consists of ASCII value for each number in the version, followed by *. For example 31_30_33_2A represents the version 1.03*.|0x3130332a|

**<a id="DRx(for i = 0; i <= 35)"></a>DRx(for i = 0; i <= 35)**

DRx is a Data Register
Offset Address:0x60 +i*0x4   Total Reset Value:0x0

| Bits     |Access | Name  |  Description      | Reset |
|----------|-------|-------|-------------------|-------|
|31:0 |R/W |DR |Data Register. When writing to this register, you must right-justify the data. Read data are automatically right-justified.<br>Read = Receive FIFO buffer<br>Write = Transmit FIFO buffer.| 0x0|

**<a id="SSI_CTRL"></a>SSI_CTRL**

SSI_CTRL is a control Register
Offset Address:0x68   Total Reset Value:0x00004000

| Bits     |Access | Name  |  Description      | Reset |
|----------|-------|-------|-------------------|-------|
|17:13|R/W|rxds_delay_num|rxds delay line number<br>bit[0]:0:negedge  1:posedge <br>bit[3:1]:delay number|0x2|
|17:13|RO|ssi2_spi_mode||0x0|
|10|RO|ssi2_ssi_sleep||0x0|
|9:8|RO|ssi1_spi_mode||0x0|
|7|RO|ssi1_ssi_sleep||0x0|
|6:5|RO|ssi0_spi_mode||0x0|
|4|RO|ssi0_ssi_sleep||0x0|
|3:2|R||Reserved bits - read as zero| 0x0|
|0|R/W|ssi0_xip_en||0x0|

**<a id="RX_SAMPLE_DELAY"></a>RX_SAMPLE_DELAY**

RX_SAMPLE_DELAY is a RX Sample Delay Register
Offset Address: 0xf0   Total Reset Value:0x0

| Bits     |Access | Name  |  Description      | Reset |
|----------|-------|-------|-------------------|-------|
|31:17|R | RSVD1_RX_SAMPLE_DLY |Reserved bits - read as zero|0x0|
|16 |* Varies|SE | Receive Data (rxd) Sampling Edge. This register is used to decide the sampling edge for RXD signal with ssi_clk. Then this bit is set to 1 then negative edge of ssi_clk will be used to sample the incoming data, otherwise positive edge will be used for sampling.| 0x0|
|15:8|R | RSVD0_RX_SAMPLE_DLY |Reserved bits - read as zero| 0x0|
|7:0|R/W | RSD |Receive Data (rxd) Sample Delay. This register is used to delay the sample of the rxd input port. Each value represents a single ssi_clk delay on the sample of rxd.<br>Note; If this register is programmed with a value that exceeds the depth of the internal shift registers (SSIC_RX_DLY_SR_DEPTH) zero delay will be applied to the rxd sample.|0x0|

**<a id="SPI_CTRLR0"></a>SPI_CTRLR0**

SPI_CTRLR0 is a SPI Control Register
Offset Address: 0xf4   Total Reset Value:0x28000200

| Bits     |Access | Name  |  Description      | Reset |
|----------|-------|-------|-------------------|-------|
|31 | R|RSVD_SPI_CTRLR0| Reserved bits - read as zero|0x0|
|30 |* Varies |CLK_STRETCH_EN |Enables clock stretching capability in SPI transfers.In case of write, if the FIFO becomes empty the controller will stretch the clock until FIFO has enough data to continue the transfer.In case of read, if the receive FIFO becomes full the controller will stop the clock until data has been read from the FIFO.|0x0|
|29|* Varies| XIP_PREFETCH_EN | Enables XIP pre-fetch functionality in the controller. Once enabled the controller will pre-fetch data frames from next contigous location, to reduce the latency for the upcoming contiguous transfer. If the next XIP request is not contigous then pre-fetched bits will be discarded.|0x1|
|28 |R |RSVD_SPI_CTRLR0_28 |Reserved bits - read as zero| 0x0|
|27:26 |* Varies| XIP_MBL |XIP Mode bits length. Sets the length of mode bits in XIP mode of operation. These bits are valid only when SPI_CTRLR0.XIP_MD_BIT_EN is set to 1.<br>Values: <br>- 0x0 (MBL_2): Mode bits length equal to 2-<br> 0x1 (MBL_4): Mode bits length equal to 4-<br> 0x2 (MBL_8): Mode bits length equal to 8- <br>0x3 (MBL_16): Mode bits length equal to 16| 0x2|
|25 |* Varies |SPI_RXDS_SIG_EN| Enable rxds signaling during address and command phase of Hypebus transfer.This bit enables rxds signaling by Hyperbus slave devices during Command-Address (CA) phase. If the rxds signal is set to 1 during the CA phase of transfer, the controller transmits (2*SPI_CTRLR0.WAIT_CYCLES-1) wait cycles after the address phase is complete.|0x0|
|24 |* Varies |SPI_DM_EN |SPI data mask enable bit.When this bit is enabled, the txd_dmsignal is used to mask the data on the txd data line. This bit is enabled only when the SSIC_DM_EN parameter is set to 1.|0x0|
|23:22|R | RSVD_SPI_CTRLR0_22_23 |Reserved bits - read as zero| 0x0|
|21 |* Varies|SSIC_XIP_CONT_XFER_EN | Enable continuous transfer in XIP mode. If this bit is set to 1 then continuous transfer mode in XIP will be enabled, in this mode the controller will keep slave selected until a non-XIP transfer is detected on the AHB interface.|0x0|
|20 |* Varies |XIP_INST_EN |XIP instruction enable bit. If this bit is set to 1 then XIP transfers will also have instruction phase. The instruction op-codes will be chosen from XIP_INCR_INST or XIP_WRAP_INST registers bases on AHB transfer type.|0x0|
|19 |* Varies |XIP_DFS_HC |Fix DFS for XIP transfers. If this bit is set to 1 then data frame size for XIP transfers will be fixed to the programmed value in CTRLR0.DFS. The number of data frames to fetch will be determined by HSIZE and HBURST signals. If this bit is set to 0 then data frame size and number of data frames to fetch will be determined by HSIZE and HBURST signals|0x0|
|18 |* Varies |SPI_RXDS_EN |Read data strobe enable bit. Once this bit is set to 1 the controller will use Read data strobe (rxds) to capture read data in DDR mode.| 0x0|
|17 |* Varies |INST_DDR_EN |Instruction DDR Enable bit. This will enable Dual-data rate transfer for Instruction phase.|0x0|
|16 |* Varies|SPI_DDR_EN|  SPI DDR Enable bit. This will enable Dual-data rate transfers in Dual/Quad/Octal frame formats of SPI.|0x0|
|15:11 |R/W|WAIT_CYCLES|  Wait cycles in Dual/Quad/Octal mode between control frames transmit and data reception. Specified as number of SPI clock cycles.|0x0|
|10 |R |RSVD_SPI_CTRLR0_10 |Reserved bits - read as zero|0x0|
|9:8 |R/W |INST_L| Dual/Quad/Octal mode instruction length in bits.<br>Values:<br> - 0x0 (INST_L0): No Instruction<br>- 0x1 (INST_L4): 4 bit Instruction length<br>- 0x2 (INST_L8): 8 bit Instruction length<br>- 0x3 (INST_L16): 16 bit Instruction length|0x2|
|7 |* Varies|XIP_MD_BIT_EN | Mode bits enable in XIP mode. If this bit is set to 1, then in XIP mode of operation the controller will insert mode bits after the address phase. These bits are set in register XIP_MODE_BITS register. The length of mode bits is always set to 8 bits.| 0x0|
|6 |R|RSVD_SPI_CTRLR0_6 | Reserved bits - read as zero| 0x0|
|5:2 |R/W |ADDR_L| This bit defines Length of Address to be transmitted. Only after this much bits are programmed in to the FIFO the transfer can begin.<br>Values: <br>- 0x0 (ADDR_L0): No Address<br>- 0x1 (ADDR_L4): 4 bit Address length<br>- 0x2 (ADDR_L8): 8 bit Address length<br>- 0x3 (ADDR_L12): 12 bit Address length<br>- 0x4 (ADDR_L16): 16 bit Address length<br>- 0x5 (ADDR_L20): 20 bit Address length<br>- 0x6 (ADDR_L24): 24 bit Address length<br>- 0x7 (ADDR_L28): 28 bit Address length<br>- 0x8 (ADDR_L32): 32 bit Address length<br>- 0x9 (ADDR_L36): 36 bit Address length<br>- 0xa (ADDR_L40): 40 bit Address length<br>- 0xb (ADDR_L44): 44 bit Address length<br>- 0xc (ADDR_L48): 48 bit Address length<br>- 0xd (ADDR_L52): 52 bit Address length<br>- 0xe (ADDR_L56): 56 bit Address length<br>- 0xf (ADDR_L60): 60 bit Address length |0x0|
|1:0 |R/W| TRANS_TYPE| Address and instruction transfer format.Selects whether the controller will transmit instruction/address either in Standard SPI mode or the SPI mode selected in CTRLR0.SPI_FRF field.<br>Values: <br>- 0x0 (TT0): Instruction and Address will be sent in Standard SPI Mode.<br>- 0x1 (TT1): Instruction will be sent in Standard SPI Mode and Address will be sent in the mode specified by CTRLR0.SPI_FRF.<br>- 0x2 (TT2): Both Instruction and Address will be sent in the mode specified by SPI_FRF.<br>- 0x3 (TT3): Reserved.|0x0|

**<a id="DDR_DRIVE_EDGE"></a>DDR_DRIVE_EDGE**

DDR_DRIVE_EDGE is a Transmit Drive Edge Register
Offset Address: 0xf8   Total Reset Value:0x0

| Bits     |Access | Name  |  Description      | Reset |
|----------|-------|-------|-------------------|-------|
|31:8 |R |RSVD_DDR_DRIVE_EDGE |Reserved bits - read as zero| 0x0|
|7:0 |R/W |TDE|TXD Drive edge register which decided the driving edge of transmit data.The maximum value of this register is = (BAUDR/2) -1.| 0x0|

**<a id="XIP_MODE_BITS"></a>XIP_MODE_BITS**

- Name: eXecute in Place - Mode bits
Offset Address: 0xfc   Total Reset Value:0x0

| Bits     |Access | Name  |  Description      | Reset |
|----------|-------|-------|-------------------|-------|
|31:16| R |RSVD_XIP_MD_BITS|Reserved bits - read as zero| 0x0|
|15:0 |R/W |XIP_MD_BITS |XIP mode bits to be sent after address phase of XIP transfer.| 0x0|

**<a id="XIP_INCR_INST"></a>XIP_INCR_INST**

XIP_INCR_INST is a XIP INCR transfer opcode
Offset Address: 0x100   Total Reset Value:0x0

| Bits     |Access | Name  |  Description      | Reset |
|----------|-------|-------|-------------------|-------|
|31:16| R|RSVD_INCR_INST| Reserved bits - read as zero|0x0|
|15:0|R/W |INCR_INST |XIP INCR transfer opcode. When SPI_CTRLR0.XIP_INST_EN bit is set to 1, the controller sends instruction for all XIP transfers, this register field stores the instruction op-code to be sent when an INCR type transfer is requested on AHB bus. The number of bits to be send in instruction phase is determined by SPI_CTRL0.INST_L field.|0x0|

**<a id="XIP_WRAP_INST"></a>XIP_WRAP_INST**

XIP_WRAP_INST is a XIP WRAP transfer opcode

 Offset: 0x0

| Bits     |Access | Name  |  Description      | Reset |
|----------|-------|-------|-------------------|-------|
|31:16 |R|RSVD_WRAP_INST| Reserved bits - read as zero| 0x0|
|15:0 | R/W |WRAP_INST|XIP WRAP transfer opcode. When SPI_CTRLR0.XIP_INST_EN bit is set to 1, the controller sends instruction for all XIP transfers, this register field stores the instruction op-code to be sent when an WRAP type transfer is requested on AHB bus. The number of bits to be send in instruction phase is determined by SPI_CTRL0.INST_L field.|0x0|

**<a id="XIP_CTRL"></a>XIP_CTRL**

XIP_CTRL is a XIP Control Register
Offset Address: 0x108   Total Reset Value:0x08000401

| Bits     |Access | Name  |  Description      | Reset |
|----------|-------|-------|-------------------|-------|
|31:30|R| RSVD_XIP_CTRL|  Reserved bits - read as zero| 0x0|
|29 |R/W |XIP_PREFETCH_EN |Enables XIP pre-fetch functionality in the controller. Once enabled the controller will pre-fetch data frames from next contigous location, to reduce the latency for the upcoming contiguous transfer. If the next XIP request is not contigous then pre-fetched bits will be discarded.|0x0|
|28 |R |RSVD_XIP_CTRL_28 |Reserved bits - read as zero| 0x0|
|27:26|R/W |XIP_MBL| XIP Mode bits length. Sets the length of mode bits in XIP mode of operation. These bits are valid only when XIP_CTRL.XIP_MD_BIT_EN is set to 1.<br>Values: <br>- 0x0 (MBL_2): Mode bits length equal to 2<br>- 0x1 (MBL_4): Mode bits length equal to 4<br>- 0x2 (MBL_8): Mode bits length equal to 8<br>- 0x3 (MBL_16): Mode bits length equal to 16| 0x2|
|25 |* Varies |RXDS_SIG_EN |Enable rxds signaling during address and command phase of Hyperbus transfer.|0x0|
|24 |* Varies| XIP_HYPERBUS_EN| SPI Hyperbus Frame format enable for XIP transfers.Selects if data frame format for XIP transfers is in Hyperbus mode.|0x0|
|23 |* Varies|CONT_XFER_EN | Enable continuous transfer in XIP mode. If this bit is set to 1 then continuous transfer mode in XIP will be enabled, in this mode the controller will keep slave selected until a non-XIP transfer is detected on the AHB interface.| 0x0|
|22|* Varies |INST_EN |XIP instruction enable bit. If this bit is set to 1 then XIP transfers will also have instruction phase. The instruction op-codes will be chosen from XIP_INCR_INST or XIP_WRAP_INST registers bases on AHB transfer type.| 0x0|
|21| * Varies|RXDS_EN | Read data strobe enable bit. Once this bit is set to 1 the controller will use Read data strobe (rxds) to capture read data in DDR mode.|0x0|
|20 |* Varies |INST_DDR_EN| Instruction DDR Enable bit. This will enable Dual-data rate transfer for Instruction phase.|0x0|
|19 |* Varies|DDR_EN | SPI DDR Enable bit. This will enable Dual-data rate transfers in Dual/Quad/Octal frame formats of SPI.|0x0|
|18 |* Varies |DFS_HC|Fix DFS for XIP transfers. If this bit is set to 1 then data frame size for XIP transfers will be fixed to the programmed value in CTRLR0.DFS. The number of data frames to fetch will be determined by HSIZE and HBURST signals. If this bit is set to 0 then data frame size and number of data frames to fetch will be determined by HSIZE and HBURST signals|0x0|
|17:13|R/W | WAIT_CYCLES |Wait cycles in Dual/Quad/Octal mode between control frames transmit and data reception. Specified as number of SPI clock cycles.|0x0|
|12| R/W |MD_BITS_EN |Mode bits enable in XIP mode. If this bit is set to 1, then in XIP mode of operation the controller will insert mode bits after the address phase. These bits are set in register XIP_MODE_BITS register. The length of mode bits is always set to 8 bits.| 0x0|
|11 |R |RSVD_SPI_CTRLR0_11 |Reserved bits - read as zero|0x0|
|10:9| R/W| INST_L| Dual/Quad/Octal mode instruction length in bits.<br>Values: <br>- 0x0 (INST_L0): No Instruction<br>- 0x1 (INST_L4): 4 bit Instruction length<br>- 0x2 (INST_L8): 8 bit Instruction length<br>- 0x3 (INST_L16): 16 bit Instruction length| 0x2|
|8 | R|RSVD_XIP_CTRL_8| Reserved bits - read as zero| 0x0|
|7:4|R/W | ADDR_L| This bit defines Length of Address to be transmitted. Only after this much bits are programmed in to the FIFO the transfer can begin.<br>Values: <br>- 0x0 (ADDR_L0): No Address<br>- 0x1 (ADDR_L4): 4 bit Address length<br>- 0x2 (ADDR_L8): 8 bit Address length<br>- 0x3 (ADDR_L12): 12 bit Address length<br>- 0x4 (ADDR_L16): 16 bit Address length<br>- 0x5 (ADDR_L20): 20 bit Address length<br>- 0x6 (ADDR_L24): 24 bit Address length<br>- 0x7 (ADDR_L28): 28 bit Address length<br>- 0x8 (ADDR_L32): 32 bit Address length<br>- 0x9 (ADDR_L36): 36 bit Address length<br>- 0xa (ADDR_L40): 40 bit Address length<br>- 0xb (ADDR_L44): 44 bit Address length<br>- 0xc (ADDR_L48): 48 bit Address length<br>- 0xd (ADDR_L52): 52 bit Address length<br>- 0xe (ADDR_L56): 56 bit Address length<br>- 0xf (ADDR_L60): 60 bit Address length|0x0|
|3:2 |R/W |TRANS_TYPE |Address and instruction transfer format.Selects whether the controller will transmit instruction/address either in Standard SPI mode or the SPI mode selected in CTRLR0.SPI_FRF field.<br>Values: <br>- 0x0 (TT0): Instruction and Address will be sent in Standard SPI Mode.<br>- 0x1 (TT1): Instruction will be sent in Standard SPI Mode and Address will be sent in the mode specified by XIP_CTRL.SPI_FRF.<br>- 0x2 (TT2): Both Instruction and Address will be sent in the mode specified by XIP_CTRL.SPI_FRF.<br>- 0x3 (TT3): Reserved.| 0x0|
|1:0|R/W | FRF |SPI Frame FormatSelects data frame format for Transmitting/Receiving the data.<br>Values: <br>- 0x0 (RSVD): Reserved<br>- 0x1 (SPI_DUAL): Dual SPI Format<br>- 0x2 (SPI_QUAD): Quad SPI Format<br>- 0x3 (SPI_OCTAL): Octal SPI Format|0x1|

**<a id="XIP_SER"></a>XIP_SER**

XIP_SER is a Slave Enable Register
Offset Address: 0x10c   Total Reset Value:0x0

| Bits     |Access | Name  |  Description      | Reset |
|----------|-------|-------|-------------------|-------|
|31:y |R |RSVD_SER |Reserved bits - read as zero| 0x0|
|x:0 |R/W ||SER Slave Select Enable Flag.Each bit in this register corresponds to a slave select line (ss_x_n) from the controller. When a bit in this register is set (1), the corresponding slave select line from the master is activated when a XIP transfer begins. It should be noted that setting or clearing bits in this register have no effect on the corresponding slave select outputs until a XIP transfer is started. Before beginning a transfer, you should enable the bit in this register that corresponds to the slave device with which the master wants to communicate. When not operating in broadcast mode, only one bit in this field should be set.|0x0|

**<a id="XRXOICR"></a>XRXOICR**

XRXOICR is a XIP Receive FIFO Overflow Interrupt Clear Register
Offset Address: 0x110   Total Reset Value:0x0

| Bits     |Access | Name  |  Description      | Reset |
|----------|-------|-------|-------------------|-------|
|31:1 | R|RSVD_XRXOICR| Reserved bits - read as zero| 0x0|
|0 |RC|XRXOICR|  Clear XIP Receive FIFO Overflow Interrupt.This register reflects the status of the interrupt. A read from this register clears the ssi_xrxo_intr(_n)interrupt; writing has no effect.| 0x0|

**<a id="XIP_CNT_TIME_OUT"></a>XIP_CNT_TIME_OUT**

XIP_CNT_TIME_OUT is an XIP time out register for continuous transfers
Offset Address: 0x114   Total Reset Value:0x0

| Bits     |Access | Name  |  Description      | Reset |
|----------|-------|-------|-------------------|-------|
|31:8 |R |RSVD_XTOC |Reserved bits - read as zero|0x0|
|7:0|R/W | XTOC| XIP time out value in terms of hclk. Once slave is selected in continuous XIP mode this counter will be used to de-select the slave if there is no request for the time specified in the counter.|0x0|

**<a id="SPI_CTRLR1"></a>SPI_CTRLR1**

SPI_CTRLR1 is a SPI Control 1 register
Offset Address: 0x118   Total Reset Value:0x0

| Bits     |Access | Name  |  Description      | Reset |
|----------|-------|-------|-------------------|-------|
|31:12 | R|RSVD_SPI_CTRLR1_12_32| Reserved bits - Read Only| 0x0|
|11:8|R/W| MAX_WS| Maximum wait cycles allowed per transaction.This field indicate, up to how many times SPI slave could insert the wait states. The internal counter is incremented every time when the controller checks for the status from the slave and receives wait response.|0x0|
|7:3 |R |RSVD_SPI_CTRLR1_3_7 |Reserved bits - Read Only| 0x0|
|2:0| R/W|DYN_WS|SPI Dynamic Wait states field.This field is used to set the value for wait states which will be introduced when SPI slave sends BUSY status to the Master.The programmed value of wait States will be introduced before checking status again.Number of wait states = DYN_WS+1|0x0|

**<a id="SPITECR"></a>SPITECR**

SPITECR is a SPI Transmit Error Interrupt Clear Register
Offset Address: 0x11c   Total Reset Value:0x0

| Bits     |Access | Name  |  Description      | Reset |
|----------|-------|-------|-------------------|-------|
|31:1| R|RSVD_SPITECR | Reserved bits - Read Only| 0x0|
|0 |R |SPITECR| Clear SPI Transmit Error interrupt.This register will reflect the status of the interrupt.A read from this register clears the ssi_spite_intr interrupt. Writing to this register has no effect.| 0x0|

**<a id="SPIDR"></a>SPIDR**

SPIDR is a SPI Device Register
Offset Address: 0x120   Total Reset Value:0x0

| Bits     |Access | Name  |  Description      | Reset |
|----------|-------|-------|-------------------|-------|
|31:16 |R|RSVD_SPIDR | Reserved bits - read as zero|0x0|
|15:0  | R/W |SPI_INST| SPI Instruction code. This instruction code will be used for SPI operation|0x0|

**<a id="SPIAR"></a>SPIAR**

SPIAR is a SPI Device Address Register
Offset Address: 0x124   Total Reset Value:0x0

| Bits     |Access | Name  |  Description      | Reset |
|----------|-------|-------|-------------------|-------|
|31:0|R/W | SDAR |SPI Device Address Register.This address will be used during read/write on SPI interface for DMA transfer|0x0|

**<a id="AXIAR0"></a>AXIAR0**

AXIAR0 is an AXI Address Register 0
Offset Address: 0x128   Total Reset Value:0x0

| Bits     |Access | Name  |  Description      | Reset |
|----------|-------|-------|-------------------|-------|
|31:0 |R/W |AXIAR_0_31 |LSB for AXI address for DMA operation.|0x0|

**<a id="AXIAR1"></a>AXIAR1**

AXIAR1 is an AXI Address Register 1
Offset Address: 0x12c   Total Reset Value:0x0

| Bits     |Access | Name  |  Description      | Reset |
|----------|-------|-------|-------------------|-------|
|31:y |R |RSVD_AXIAR1 |Reserved bits - read as zero| 0x0|
|x:0|R/W | AXIAR_32_63| MSB for source address for DMA operation.|0x0|

**<a id="AXIECR"></a>AXIECR**

AXIECR is an AXI Master Error Interrupt Clear Register
Offset Address: 0x130   Total Reset Value:0x0

| Bits     |Access | Name  |  Description      | Reset |
|----------|-------|-------|-------------------|-------|
|31:1 |R|RSVD_AXIECR |Reserved bit|0x0|
|0 |RC|AXIECR | Clear AXI Error Interrupt. This register will reflect the status of the interrupt. A read from this register clears the ssi_axie_intr interrupt. Writing to this register has no effect.| 0x0|

**<a id="DONECR"></a>DONECR**

DONECR is an Transfer Done Clear Interrupt Clear Register
Offset Address: 0x134   Total Reset Value:0x0

| Bits     |Access | Name  |  Description      | Reset |
|----------|-------|-------|-------------------|-------|
|31:1      |R |RSVD_DONECR |Reserved bit| 0x0|
|0         |RC|DONECR|  Clear Transfer Done Interrupt. This register will reflect the status of the interrupt. A read from this register clears the ssi_done_intr interrupt.Writing to this register has no effect.| 0x0|

**<a id="XIP_WRITE_INCR_INST"></a>XIP_WRITE_INCR_INST**

XIP_WRITE_INCR_INST is a XIP Write INCR transfer opcode
Offset Address: 0x140   Total Reset Value:0x0

| Bits     |Access | Name  |  Description      | Reset |
|----------|-------|-------|-------------------|-------|
|31:16| R | RSVD_INCR_INST_16to31|Reserved bits - Read Only|0x0|
|15:0 |R/W |INCR_WRITE_INST| XIP Write INCR transfer opcode. When XIP_WRITE_CTRL.INST_L is not equal to 0, the controller sends instruction for all XIP write transfers, this register field stores the instruction op-code to be sent when an INCR type XIP Write transfer is requested on AHB bus. The number of bits to be send in instruction phase is determined by XIP_WRITE_CTRL.INST_L field.|0x0|

**<a id="XIP_WRITE_WRAP_INST"></a>XIP_WRITE_WRAP_INST**

XIP_WRITE_WRAP_INST is an XIP Write WRAP transfer opcode
Offset Address: 0x144   Total Reset Value:0x0

| Bits     |Access | Name  |  Description      | Reset |
|----------|-------|-------|-------------------|-------|
|31:16 |R |RSVD_WRAP_INST_16to31 |Reserved bits - Read Only|0x0|
|15:0 | R/W |WRAP_WRITE_INST|XIP Write WRAP transfer opcode. When XIP_WRITE_CTRL.INST_L is not equal to 0, the controller sends instruction for all XIP write transfers, this register field stores the instruction op-code to be sent when an WRAP type XIP Write transfer is requested on AHB bus. The number of bits to be send in instruction phase is determined by XIP_WRITE_CTRL.INST_L field.|0x0|

**<a id="XIP_WRITE_CTRL"></a>XIP_WRITE_CTRL**

XIP_WRITE_CTRL is a XIP Write Control Register
Offset Address: 0x148   Total Reset Value:0x00000072

| Bits     |Access | Name  |  Description      | Reset |
|----------|-------|-------|-------------------|-------|
|31:21| R | RSVD_XIP_WRITECTRL_21to31|Reserved bits - Read Only| 0x0|
|20:16 |* Varies|XIPWR_WAIT_CYCLES|  Wait cycles in Dual/Quad/Octal mode between control frames transmit and data reception. Specified as number of SPI clock cycles.|0x0|
|15:14|R | RSVD_XIP_WRITECTRL_14to15 |Reserved bits - Read Only| 0x0|
|13 |* Varies |XIPWR_RXDS_SIG_EN |Enable rxds signaling during address and command phase of Hyperbus transfer.This bit enables rxds signaling by Hyperbus slave devices during Command-Address (CA) phase. If the rxds signal is set to 1 during the CA phase of transfer, the controller transmits (2*XIP_WRITE_CTRL.WAIT_CYCLES-1) wait cycles after the address phase is complete.|0x0|
|12 | * Varies|XIPWR_HYPERBUS_EN| SPI Hyperbus Frame format enable for XIP Write transfers.Selects if data frame format for XIP Write transfers is in Hyperbus mode.This field is effective only when CTRLRO.FRF is set to SPI frame format.|0x0|
|11|* Varies | WR_INST_DDR_EN |Instruction DDR Enable bit. This will enable Dual-data rate transfer for Instruction phase.|0x0|
|10 |* Varies |WR_SPI_DDR_EN| SPI DDR Enable bit. This will enable Dual-data rate transfers in Dual/Quad/Octal frame formats of SPI.|0x0|
|9:8 |R/W |WR_INST_L |Dual/Quad/Octal mode instruction length in bits.<br>Values: <br>- 0x0 (INST_L0): No Instruction<br>- 0x1 (INST_L4): 4 bit Instruction length<br>- 0x2 (INST_L8): 8 bit Instruction length<br>- 0x3 (INST_L16): 16 bit Instruction length|0x0|
|7:4 |R/W |WR_ADDR_L |This bit defines Length of Address to be transmitted. Only after this much bits are programmed in to the FIFO the transfer can begin.<br>Values: <br>- 0x0 (ADDR_L0): Reserved<br>- 0x1 (ADDR_L4): 4 bit Address length<br>- 0x2 (ADDR_L8): 8 bit Address length<br>- 0x3 (ADDR_L12): 12 bit Address length<br>- 0x4 (ADDR_L16): 16 bit Address length<br>- 0x5 (ADDR_L20): 20 bit Address length<br>- 0x6 (ADDR_L24): 24 bit Address length<br>- 0x7 (ADDR_L28): 28 bit Address length<br>- 0x8 (ADDR_L32): 32 bit Address length|0x7|
|3:2 |R/W|WR_TRANS_TYPE|  Address and instruction transfer format.Selects whether the controller will transmit instruction/address either in Standard SPI mode or the SPI mode selected in XIP_WRITE_CTRL.FRF field.<br>Values: <br>- 0x0 (TT0): Instruction and Address will be sent in Standard SPI Mode.<br>- 0x1 (TT1): Instruction will be sent in Standard SPI Mode and Address will be sent in the mode specified by XIP_WRITE_CTRL.FRF.<br>- 0x2 (TT2): Both Instruction and Address will be sent in the mode specified by XIP_WRITE_CTRL.FRF.<br>- 0x3 (TT3): Reserved.|0x0|
|1:0 |R/W |WR_FRF| SPI Frame Format.Selects data frame format for Transmitting the data.<br>Values: <br>- 0x0 (RSVD): Reserved<br>- 0x1 (SPI_DUAL): Dual SPI Format<br>- 0x2 (SPI_QUAD): Quad SPI Format<br>- 0x3 (SPI_OCTAL): Octal SPI Format|0x2|
