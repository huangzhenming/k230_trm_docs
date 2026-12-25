# 11 Audio Interface

## 11.1 Audio

### 11.1.1 Overview

&#8195; &#8195;The audio is used to connect to the on-chip or off-chip audio coder/decoder (codec) to input and output audio data, implementing the recording, talkback, and playback functions. Audio supports stereo/mono inputs in I2S and pdm format, and outputs in I2S format.

### 11.1.2 Feature

K230 audio supports the following features:

- PDM audio
  - PDM audio input with data sampling rate of 2.048/2.8224 MHz, 1-bit data width, sampling clock rate of 0.256MHz/0.384MHz/0.512MHz/0.768MHz/1.024MHz/1.4112MHz/1.536MHz/2.048MHz/2.8224MHz/3.072MHz/4.096MHz/5.6448MHz/6.144MHz/12.288MHz/24.576MHz, corresponding PCM sampling rate of 8kHz/12kHz/16kHz/24kHz/32kHz/44.1kHz/48kHz/96kHz/192kHz.
  - Oversampling rate is configurable with x128, x64 and x32.
  - 1-4 IOs are used for input PDM audio.
  - The input can be configured with 1-8 PDM channels. It supports left/right mono mode and dual mode of PDM. All IO channel modes are unified. The maximum number of IO in dual mode is 4.
  - The serial numbers of enabled channels are from small to big. Random enabling of each channel is not supported.
  - The skew between PDM input data and pdm_clk is up to 18 PCLK cycles.
  - Conversion from input PDM audio data to PCM audio data.
- I2S audio
  - PCM audio in I2S Phillips, left-aligned and right-aligned format.
  - I2S audio input/output with data sampling rate of 8kHz/12kHz/16kHz/24kHz/32kHz/44.1kHz/48kHz/96kHz/192kHz, and data width of 32 bits. The valid data width(32/24/20/16/12bits) needs to be customized. The sampling clock rate supports 2×32(data width)×data sampling rate.
  - 1-2 IO to input, and 1-2 IO to output I2S audio data. The full-duplex mode is supported.
  - Connect to on-chip or off-chip i2s codec to input and output audio data.
  - Each RX/TX channel FIFO depth is 8. FIFO threshold can be configured.
  - DMA mode enable and disable.
  - io number and left/right channel flag can be fetched from higher bits of data when valid data width is less than 32bits in DMA mode.
- Support master mode, which means clock(pdm_clk and i2s_sclk) and ws(only I2S) are output from audio.
- I2S input, pdm input and I2s output audio modes can work simultaneously.
- APB2.0 interface is used to configure registers, and read/write PCM data. The default frequency of configurable APB working clock PCLK is 100MHz, and the data interface is 32 bits.
- PCM data can be transferred by PDMA. Burst length in PDMA is configurable.
- The audio module can start working again after being disabled and re-enabled.
- The audio module can start working again after asserting reset and de-asserting reset.

### 11.1.3 Block Diagram

[Figure 11-1-1](#Figure_11-1-1) shows the block diagram of audio.
<a id=Figure_11-1-1></a>

![](./pictures/audio/audio_block.png)
Audio is composed of 2 parts: audio_in_top and audio_DW_apb_i2s. audio_in_top(pdm_in_top) handles input PDM data as a PDM master receiver. audio_DW_apb_i2s is a synopsys IP which handles I2S data as both I2S master receiver and transmitter.
Clock domains are colored in [Figure 11-1-1](#Figure_11-1-1) above. There are 2 clock domains in audio_top: audio_dev_clk and audio_pclk. pdm_clk_root is only used for smapling pdm data as a signal.<br>

### 11.1.4 Function Description

#### 11.1.4.1 Working Mode

##### 11.1.4.1.1 PDM Mode

&#8195; &#8195;Audio only supports PDM input master mode, which means pdm microphone working clock pdm_clk is supplied by K230(as depicted in [Figure 11-1-1](#Figure_11-1-1). pdm_clk could be inverted by setting [PDM_CONTROL_REG_0](#PDM_CONTROL_REG_0) bit14 pdm_clk_sel to 0x1.<br>

1. Mono Mode<br>
<a id="Figure_11-1-2"></a>Figure 11-1-2 PDM Mono Mode<br>
![](./pictures/audio/audio_image013.jpg)<br>
When configuring bit5-bit4 of register [pdm_channel_enable](#pdm_channel_enable) to 0x2, audio supports mono PDM audio captured by posedge of pdm_clk_root for left channel; When configuring bit5-bit4 to 0x3, audio supports mono PDM audio captured by negedge of pdm_clk_root for right channel.<br>
In mono mode PDM channel number is bigger than 0 and equal or less than 4, if it is less than 4, then front channel serial number will be used, for example: if bit3-bit0 of register [pdm_channel_enable](#pdm_channel_enable) are configured to 0x3, then channel0~channel2 are enabled and 3 chip IOs will be used as PDM audio data IO, there is no other situation.<br>

2. Stereo mode<br>
<a id="Figure_11-1-3"></a>Figure 11-1-3 PDM Stereo Mode<br>
![](./pictures/audio/audio_image014.jpg)<br>
When configuring bit5 of register [pdm_channel_enable](#pdm_channel_enable) to 0x0, audio supports stereo PDM audio captured by posedge of pdm_clk_root for left channel and negedge of pdm_clk_root for right channel.<br>
In stereo mode PDM channel number is bigger than 0 and equal or less than 8, if it is less than 8, it should be even number and front channel serial number will be used, for example: if bit3-bit0 of register [pdm_channel_enable](#pdm_channel_enable) are configured to 0x4, then channel0~channel3 are enabled and 2 chip IOs will be used as PDM audio data IO, there is no other situation.<br>

##### 11.1.4.1.2 I2S Mode

&#8195; &#8195;Audio supports I2S input and output master mode, which means I2S microphone or codec working clock i2s_sclk(audio_clk) and word select signal i2s_ws_out are supplied by K230(as depicted in [Figure 11-1-1](#Figure_11-1-1).<br>
Data width of audio_in/audio_out is 32bits, and valid data width(32/24/20/16/12bits) can be configured by [RCRx (for x = 0; x <= 1)](#RCRx ) and [TCRx (for x = 0; x <= 1)](#TCRx ) . The I2S interface transmits data in most significant bit (MSB) first mode. Data(audio_in/audio_out) and WS signal(i2s_ws_out) are sent at the falling edge of the i2s_sclk and sampled at the rising edge of the i2s_sclk. i2s_sclk could be inverted by setting [PDM_CONTROL_REG_0](#PDM_CONTROL_REG_0) bit13 audio_dev_clk_sel to 0x1.<br>

1. Philips Mode<br>
<a id="Figure_11-1-4"></a>Figure 11-1-4 I2S Philips Mode<br>
![](./pictures/audio/audio_image015.jpg)<br>
The data(audio_in/audio_out) is delayed by one i2s_sclk cycle compared with WS signals(i2s_ws_out). For WS signal i2s_ws_out, it goes low to indicate left channel and high to right channel.<br>
2. Left Justified Mode<br>
<a id="Figure_11-1-5"></a>Figure 11-1-5 I2S Left Justified Mode<br>
![](./pictures/audio/audio_image016.gif)<br>
The data(audio_in/audio_out) starts sending the first bit at the same time when i2s_ws_out changes. For WS signal i2s_ws_out, it goes high to indicate left channel and low to right channel.<br>
3. Right Justified Mode<br>
<a id="Figure_11-1-6"></a>Figure 11-1-6 I2S Right Justified Mode<br>
![](./pictures/audio/audio_image017.gif)<br>
The data(audio_in/audio_out) ends sending the last bit aligned to the transition edge of i2s_ws_out. For WS signal i2s_ws_out, it goes high to indicate left channel and low to right channel.<br>

#### 11.1.4.2 Clock Description

&#8195; &#8195;Clock domains are colored in [Figure 11-1-1](#Figure_11-1-1), there are 2 clock domains in audio_top: audio_dev_clk, audio_pclk. Frequences of audio_dev_clk is listed in [Table 11-2]#(Table_11-2). Frequency of audio_pclk is 100MHz after reset, it can be configured by [LS_CLKDIV_CFG](#LS_CLKDIV_CFG) bit2-0(ls_pclk_div).<br>
<a id="Table_11-1"></a>Table 11-1 frequences of audio_dev_clk for i2s

|mode|IO |channel/IO|in/out|bit/channel|sample rate(kHz)|audio_dev_clk(MHz)|
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
|I2S |1~2|2         |out   |32         |8               |0.512|
|I2S |1~2|2         |out   |32         |12              |0.768|
|I2S |1~2|2         |out   |32         |16              |1.024|
|I2S |1~2|2         |out   |32         |24              |1.536|
|I2S |1~2|2         |out   |32         |32              |2.048|
|I2S |1~2|2         |out   |32         |44.1            |2.8224|
|I2S |1~2|2         |out   |32         |48              |3.072|
|I2S |1~2|2         |out   |32         |96              |6.144|
|I2S |1~2|2         |out   |32         |192             |12.288|
|I2S |1~2|2         |in    |32         |8               |0.512|
|I2S |1~2|2         |in    |32         |12              |0.768|
|I2S |1~2|2         |in    |32         |16              |1.024|
|I2S |1~2|2         |in    |32         |24              |1.536|
|I2S |1~2|2         |in    |32         |32              |2.048|
|I2S |1~2|2         |in    |32         |44.1            |2.8224|
|I2S |1~2|2         |in    |32         |48              |3.072|
|I2S |1~2|2         |in    |32         |96              |6.144|
|I2S |1~2|2         |in    |32         |192             |12.288|

<a id="Table_11-2"></a>Table 11-2 frequences of pdm_clk for pdm

|mode|IO|channel/IO|in/out|PCM bit|sample rate(kHz)|oversample|pdm_clk(MHz)|
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
|PDM|1~4|1/2|in|24|8|128|1.024|
|PDM|1~4|1/2|in|24|12|128|1.536|
|PDM|1~4|1/2|in|24|16|128|2.048|
|PDM|1~4|1/2|in|24|24|128|3.072|
|PDM|1~4|1/2|in|24|32|128|4.096|
|PDM|1~4|1/2|in|24|44.1|128|5.6448|
|PDM|1~4|1/2|in|24|48|128|6.144|
|PDM|1~4|1/2|in|24|96|128|12.288|
|PDM|1~4|1/2|in|24|192|128|24.576|
|PDM|1~4|1/2|in|24|8|64|0.512|
|PDM|1~4|1/2|in|24|12|64|0.768|
|PDM|1~4|1/2|in|24|16|64|1.024|
|PDM|1~4|1/2|in|24|24|64|1.536|
|PDM|1~4|1/2|in|24|32|64|2.048|
|PDM|1~4|1/2|in|24|44.1|64|2.8224|
|PDM|1~4|1/2|in|24|48|64|3.072|
|PDM|1~4|1/2|in|24|96|64|6.144|
|PDM|1~4|1/2|in|24|192|64|12.288|
|PDM|1~4|1/2|in|24|8|32|0.256|
|PDM|1~4|1/2|in|24|12|32|0.384|
|PDM|1~4|1/2|in|24|16|32|0.512|
|PDM|1~4|1/2|in|24|24|32|0.768|
|PDM|1~4|1/2|in|24|32|32|1.024|
|PDM|1~4|1/2|in|24|44.1|32|1.4112|
|PDM|1~4|1/2|in|24|48|32|1.536|
|PDM|1~4|1/2|in|24|96|32|3.072|
|PDM|1~4|1/2|in|24|192|32|6.144|

Oversample rate is configured by [PDM_CONTROL_REG_1](#PDM_CONTROL_REG_1) bit0 ord_sel and [pdm2pcm_fltr_bypass](#pdm2pcm_fltr_bypass) bit0 hbf_dsmpl_fir_bypass:<br>

<a id="Table_11-3"></a>Table 11-3 Oversample rate

|ord_sel|hbf_dsmpl_fir_bypass|oversample rate|
|:-:|:-:|:-:|
|1|0|128|
|0|0|64|
|0|1|32|

<a id="Application_Description"></a><br>

#### 11.1.4.3 Application Description

1. Connected to internal codec<br>
<a id="Figure_11-1-7"></a>Figure 11-1-7 Connected to internal codec<br>
![](./pictures/audio/audio_image003.gif)<br>
Set [PDM_CONTROL_REG_0](#PDM_CONTROL_REG_0) bit5(aud_codec_bypass) to 0x0 to use audio codec, bit0 pdm_en to 0x0 to gate pdm_clk and disable pdm. Set pdm_clk_enable([LS_CLKEN_CFG0](#LS_CLKEN_CFG0) bit13) to 0x0 to gate pdm_clk_root. Set [IER](#IER) to 0x1 to enable I2S, set [IRER](#IRER) to 0x1 to enable receiver, set [ITER](#ITER) to 0x1 to enable transmitter. sdi0 can be enabled by configuring [RER0](#RERx ), sdo0 can be enabled by configuring [TER0](#TERx ).<br>
i2s_sclk and i2s_ws_out are connected to audio codec. Signal from external analog microphone is decoded by audio codec, and output as I2S format to sdi0 of I2S in audio; Signal from I2S in audio is transmitted through sdo0 of I2S to audio codec, codec encodes it and transmits it to external PA.<br>
Digital IO is not used in this senario, and codec IO cannot be multiplexed with other function IO.

2. Connected to external I2S microphone and codec<br>
<a id="Figure_11-1-8"></a>Figure 11-1-8 Connected to external I2S microphone and codec<br>
![](./pictures/audio/audio_image004.gif)<br>
Set [PDM_CONTROL_REG_0](#PDM_CONTROL_REG_0) bit5 aud_codec_bypass to 0x1 to not use audio codec, bit0 pdm_en to 0x0 to gate pdm_clk and disable pdm. Set pdm_clk_enable([LS_CLKEN_CFG0](#LS_CLKEN_CFG0) bit13) to 0x0 to gate pdm_clk_root. Set [IER](#IER) to 0x1 to enable I2S, set [IRER](#IRER) to 0x1 to enable receiver, set [ITER](#ITER) to 0x1 to enable transmitter. sdi0 and sdi1 can be enabled separately by configuring [RERx (for x = 0; x <= 1)](#RERx ), sdo0 and sdo1 can be enabled separately by configuring [TERx (for x = 0; x <= 1)](#TERx ).<br>
Signal from external digital microphone is received by I2S sdi0/sdi1; Signal from I2S in audio is transmitted through sdo0/sdo1 of I2S to external coec and PA.<br>
i2s_sclk outputs to IO32(IIS_CLK), i2s_ws_out outputs to IO33(IIS_WS), sdi0 inputs from IO34(IIS_D_IN0), sdi1 inputs from IO36(IIS_D_IN1), sdo0 outputs to IO35(IIS_D_OUT0, need to set [PDM_CONTROL_REG_0](#PDM_CONTROL_REG_0) bit7-bit6(audio_in_mode) to 0x2), sdo1 outputs to IO37(IIS_D_OUT1, need to set [PDM_CONTROL_REG_0](#PDM_CONTROL_REG_0) bit7-bit6(audio_in_mode) to 0x2).<br>

3. Connected to external pdm microphone
<a id="Figure_11-1-9"></a>Figure 11-1-9 Connected to external pdm microphone<br>
![](./pictures/audio/audio_image005.gif)<br>
Set [PDM_CONTROL_REG_0](#PDM_CONTROL_REG_0) bit0(pdm_en) to 0x1 to enable pdm. Set aud_dev_clk_enable([LS_CLKEN_CFG0](#LS_CLKEN_CFG0) bit28) to 0x0 to gate aud_dev_clk, and set [IER](#IER) to 0x0 to disable I2S.<br>
Signal from external digital microphone is received by pdm_in0/1/2/3 or pdm_in0/1/2 or pdm_in0/1 or pdm_in0(configured by [pdm_channel_enable](#pdm_channel_enable), ex: 0x8 for 8 channels with 4 IOs pdm_in0/1/2/3 double edge; 0x23 for 3 channels with 3 IOs pdm_in0/1/2 posedge edge).<br>
pdm_clk outputs to IO26(PDM_CLK), pdm_in0 inputs from IO27/IO37(PDM_IN0；If IO37, need to set [PDM_CONTROL_REG_0](#PDM_CONTROL_REG_0) bit7-bit6(audio_in_mode) to other than 0x2), pdm_in1 inputs from IO28/IO35(PDM_IN1; If IO35, need to set [PDM_CONTROL_REG_0](#PDM_CONTROL_REG_0) bit7-bit6(audio_in_mode) to other than 0x2), pdm_in2 inputs from IO36(PDM_IN2), pdm_in3 inputs from IO34(PDM_IN3).<br>

4. Connected to internal codec and external I2S codec
<a id="Figure_11-1-10"></a>Figure 11-1-10 Connected to internal and external I2S codec<br>
![](./pictures/audio/audio_image006.gif)<br>
Set [PDM_CONTROL_REG_0](#PDM_CONTROL_REG_0) bit5 aud_codec_bypass to 0x1 to not use audio codec, bit0 pdm_en to 0x0 to gate pdm_clk and disable pdm. Set pdm_clk_enable([LS_CLKEN_CFG0](#LS_CLKEN_CFG0) bit13) to 0x0 to gate pdm_clk_root. Set [IER](#IER) to 0x1 to enable I2S, set [IRER](#IRER) to 0x1 to enable receiver, set [ITER](#ITER) to 0x1 to enable transmitter. sdi0/sdi1 are enabled by configuring [RERx (for x = 0; x <= 1)](#RERx ), sdo0/sdo1 are enabled by configuring [TERx (for x = 0; x <= 1)](#TERx ).<br>
Audio connect audio codec with I2S sdi0/sdo0, connect external I2S digital microphone with I2S sdi1, and connect external coec and PA with I2S sdo1.<br>
i2s_sclk outputs to IO32(IIS_CLK) and is also connected to audio codec, i2s_ws_out outputs to IO33(IIS_WS) and is also connected to audio codec. sdi1 inputs from IO36(IIS_D_IN1), and sdo1 outputs to IO37(IIS_D_OUT1, need to set [PDM_CONTROL_REG_0](#PDM_CONTROL_REG_0) bit7-bit6(audio_in_mode) to 0x2). <br>

5. Connected to internal codec and external pdm codec
<a id="Figure_11-1-11"></a>Figure 11-1-11 Connected to internal and external pdm codec<br>
![](./pictures/audio/audio_image007.gif)<br>
Set [PDM_CONTROL_REG_0](#PDM_CONTROL_REG_0) bit5(aud_codec_bypass) to 0x0 to use audio codec, bit0(pdm_en) to 0x1 to enable pdm. Set [IER](#IER) to 0x1 to enable I2S, set [IRER](#IRER) to 0x1 to enable receiver, set [ITER](#ITER) to 0x1 to enable transmitter. sdi0 can be enabled by configuring [RER0](#RERx ), sdo0 can be enabled by configuring [TER0](#TERx ).<br>
Audio connect audio codec with I2S sdi0/sdo0. Signal from external pdm digital microphone is received by pdm_in0/1/2 or pdm_in0/1 or pdm_in0(configured by [pdm_channel_enable](#pdm_channel_enable), ex: 0x6 for 6 channels with 4 IOs pdm_in0/1/2/3 double edge; 0x22 for 2 channels with 2 IOs pdm_in0/1/2 posedge edge).<br>
i2s_sclk and i2s_ws_out are connected to audio codec. pdm_clk outputs to IO26(PDM_CLK), pdm_in0 inputs from IO27/IO37(PDM_IN0；If IO37, need to set [PDM_CONTROL_REG_0](#PDM_CONTROL_REG_0) bit7-bit6(audio_in_mode) to other than 0x2), pdm_in1 inputs from IO28(PDM_IN1), pdm_in2 inputs from IO36(PDM_IN2).<br>

6. Connected to external I2S microphone/codec and pdm microphone
<a id="Figure_11-1-12"></a>Figure 11-1-12 Connected to external I2S microphone/codec and pdm microphone<br>
![](./pictures/audio/audio_image008.gif)<br>
Set [PDM_CONTROL_REG_0](#PDM_CONTROL_REG_0) bit5 aud_codec_bypass to 0x1 to not use audio codec, bit0(pdm_en) to 0x1 to enable pdm. Set [IER](#IER) to 0x1 to enable I2S, set [IRER](#IRER) to 0x1 to enable receiver, set [ITER](#ITER) to 0x1 to enable transmitter. sdi0 and sdi1 can be enabled separately by configuring [RERx (for x = 0; x <= 1)](#RERx ), sdo0 and sdo1 can be enabled separately by configuring [TERx (for x = 0; x <= 1)](#TERx ).<br>
Signal from external I2S digital microphone is received by I2S sdi0/sdi1; Signal from I2S in audio is transmitted through sdo0/sdo1 of I2S to external coec and PA. Signal from external PDM digital microphone is received by pdm_in0/1/2 or pdm_in0/1 or pdm_in0(configured by [pdm_channel_enable](#pdm_channel_enable), ex: 0x6 for 6 channels with 4 IOs pdm_in0/1/2/3 double edge; 0x22 for 2 channels with 2 IOs pdm_in0/1 posedge edge). If I2S sdi1 is used, pdm_in2 and pdm_in3 cannot be used; If I2S sdi1 is not used, pdm_in2 can be used and pdm_in3 cannot be used(if sdi0 is used).<br>
i2s_sclk outputs to IO32(IIS_CLK), i2s_ws_out outputs to IO33(IIS_WS), sdi0 inputs from IO34(IIS_D_IN0), sdi1 inputs from IO36(IIS_D_IN1), sdo0 outputs to IO35(IIS_D_OUT0, need to set [PDM_CONTROL_REG_0](#PDM_CONTROL_REG_0) bit7-bit6(audio_in_mode) to 0x2), sdo1 outputs to IO37(IIS_D_OUT1, need to set [PDM_CONTROL_REG_0](#PDM_CONTROL_REG_0) bit7-bit6(audio_in_mode) to 0x2). pdm_clk outputs to IO26(PDM_CLK), pdm_in0 inputs from IO27/IO37(PDM_IN0；If IO37, need to set [PDM_CONTROL_REG_0](#PDM_CONTROL_REG_0) bit7-bit6(audio_in_mode) to other than 0x2), pdm_in1 inputs from IO28/IO35(PDM_IN1; If IO35, need to set [PDM_CONTROL_REG_0](#PDM_CONTROL_REG_0) bit7-bit6(audio_in_mode) to other than 0x2), pdm_in2 inputs from IO36(PDM_IN2), pdm_in3 inputs from IO34(PDM_IN3).<br>
------------------------------------------------------------------------------<br>
&#9762; CAUTION:<br>
There is no constraint for I2S output usage.<br>
Different input group in this senario:<br>
   - I2S sdi0/sdi1, pdm_in0/pdm_in1
   - I2S sdi1, pdm_in0/pdm_in1
   - I2s sdi0, pdm_in0/pdm_in1/pdm_in2<br>

7. Connected to internal codec, external I2S microphone/codec and pdm microphone
<a id="Figure_11-1-13"></a>Figure 11-1-13 Connected to internal codec, external I2S microphone/codec and pdm microphone<br>
![](./pictures/audio/audio_image009.gif)<br>
Set [PDM_CONTROL_REG_0](#PDM_CONTROL_REG_0) bit5 aud_codec_bypass to 0x0 to use audio codec, bit0(pdm_en) to 0x1 to enable pdm. Set [IER](#IER) to 0x1 to enable I2S, set [IRER](#IRER) to 0x1 to enable receiver, set [ITER](#ITER) to 0x1 to enable transmitter. sdi0 and sdi1 are enabled separately by configuring [RER0](#RERx ) and [RER1](#RERx ), sdo0 and sdo1 are enabled separately by configuring [TER0](#TERx ) and [TER1](#TERx ).<br>
Audio connect audio codec with I2S sdi0/sdo0. Signal from external I2S digital microphone is received by I2S sdi1; Signal from I2S in audio is transmitted through sdo1 of I2S to external coec and PA. Signal from external PDM digital microphone is received by pdm_in0/1 or pdm_in0(configured by [pdm_channel_enable](#pdm_channel_enable), ex: 0x1 for 2 channels with 2 IOs pdm_in0/1 double edge; 0x22 for 2 channels with 2 IOs pdm_in0/1 posedge edge).<br>
i2s_sclk outputs to IO32(IIS_CLK) and is also connected to audio codec, i2s_ws_out outputs to IO33(IIS_WS) and is also connected to audio codec. sdi1 inputs from IO36(IIS_D_IN1), and sdo1 outputs to IO37(IIS_D_OUT1, need to set [PDM_CONTROL_REG_0](#PDM_CONTROL_REG_0) bit7-bit6(audio_in_mode) to 0x2). pdm_clk outputs to IO26(PDM_CLK), pdm_in0 inputs from IO27/IO37(PDM_IN0；If IO37, need to set [PDM_CONTROL_REG_0](#PDM_CONTROL_REG_0) bit7-bit6(audio_in_mode) to other than 0x2), pdm_in1 inputs from IO28/IO35(PDM_IN1; If IO35, need to set [PDM_CONTROL_REG_0](#PDM_CONTROL_REG_0) bit7-bit6(audio_in_mode) to other than 0x2).<br>

### 11.1.5 Register Description

#### 11.1.5.1 Internal Address Mapping

base address: 0x9140_F000<br>
I2S address: 1kB (0x9140_F000~0x9140_F3FF)<br>
PDM IN address: 1kB (0x9140_F400~0x9140_F7FF)

#### 11.1.5.2 Registers Summary

[Table 11-4](#Table_11-4) and [Table 11-5](#Table_11-5) describe audio registers:<br>
<a id="Table_11-4"></a>Table 11-4 Summary of audio I2S registers

|Offset Address|Register|Description|
|--------------|--------|-----------|
|0x0            | [IER](#IER)                        | This register acts as a global enable/disable for DW_apb_i2s.|
|0x4            | [IRER](#IRER                      ) | This register acts as an enable/disable for the DW_apb_i2s Receiver block.|
|0x8            | [ITER](#ITER                      ) | This register acts as an enable/disable for the DW_apb_i2s Transmitter block.|
|0xc            | [CER](#CER                       ) | This register acts as an enable/disable for the DW_apb_i2s Clock Generation block.|
|0x10           | [CCR](#CCR                       ) | This register configures the ws_out and sclk_gate signals when DW_apb_i2s is a master.|
|0x14           | [RXFFR](#RXFFR                     ) | This register specifies the Receiver Block FIFO Reset Register.|
|0x18           | [TXFFR](#TXFFR                     ) | This register specifies the Transmitter Block FIFO Reset Register.|
|0x020 + 0x40*x | [LRBRx (for x = 0; x <= 1)](#LRBRx) | This specifies the Left Receive Buffer Register.|
|0x020 + 0x40*x | [LTHRx (for x = 0; x <= 1)](#LTHRx) | This specifies the Left Transmit Holding Register.|
|0x024 + 0x40*x | [RRBRx (for x = 0; x <= 1)](#RRBRx) | This specifies the Right Receive Buffer Register.|
|0x024 + 0x40*x | [RTHRx (for x = 0; x <= 1)](#RTHRx) | This specifies the Right Transmit Holding Register.|
|0x028 + 0x40*x | [RERx (for x = 0; x <= 1)](#RERx ) | This specifies the Receive Enable Register.|
|0x02C + 0x40*x | [TERx (for x = 0; x <= 1)](#TERx ) | This specifies the Transmit Enable Register.|
|0x030 + 0x40*x | [RCRx (for x = 0; x <= 1)](#RCRx ) | This specifies the Receive Configuration Register.|
|0x034 + 0x40*x | [TCRx (for x = 0; x <= 1)](#TCRx ) | This specifies the Transmit Configuration Register.|
|0x038 + 0x40*x | [ISRx (for x = 0; x <= 1)](#ISRx ) | This specifies the Interrupt Status Register.|
|0x03C + 0x40*x | [IMRx (for x = 0; x <= 1)](#IMRx ) | This specifies the Interrupt Mask Register.|
|0x040 + 0x40*x | [RORx (for x = 0; x <= 1)](#RORx ) | This specifies the Receive Overrun Register.|
|0x044 + 0x40*x | [TORx (for x = 0; x <= 1)](#TORx ) | This specifies the Transmit Overrun Register.|
|0x048 + 0x40*x | [RFCRx (for x = 0; x <= 1)](#RFCRx) | This specifies the Receive FIFO Configuration Register.|
|0x04C + 0x40*x | [TFCRx (for x = 0; x <= 1)](#TFCRx) | This specifies the Transmit FIFO Configuration Register.|
|0x050 + 0x40*x | [RFFx (for x = 0; x <= 1)](#RFFx ) | This specifies the Receive FIFO Flush Register.|
|0x054 + 0x40*x | [TFFx (for x = 0; x <= 1)](#TFFx ) | This specifies the Transmit FIFO Flush.|
|0x5c0          | [RXDMA] (#RXDMA                    ) | Receiver Block DMA Register.|
|0x5c4          | [RRXDMA](#RRXDMA                   ) | Reset Receiver Block DMA Register.|
|0x5c8          | [TXDMA](#TXDMA                    ) | Transmitter Block DMA Register.|
|0x5cc          | [RTXDMA](#RTXDMA                   ) | Reset Transmitter Block DMA Register.|

<a id="Table_11-5"></a>Table 11-5 Summary of audio pdm registers

|Offset Address|Register|Description|
|--------------|--------|-----------|
|0x400|[PDM_CONTROL_REG_0](#PDM_CONTROL_REG_0)|PDM input configuration registerpdm input channel|
|0x404|[PDM_CONTROL_REG_1](#PDM_CONTROL_REG_1)|pdm input/output channel CIC compensation filter coefficient|
|0x408|[mp_para_tap_coef_0](#mp_para_tap_coef_0)|pdm input/output channel CIC compensation filter coefficient|
|0x40C|[mp_para_tap_coef_1](#mp_para_tap_coef_1)|pdm input/output channel CIC compensation filter coefficient|
|0x410|[mp_para_tap_coef_2](#mp_para_tap_coef_2)|pdm input/output channel CIC compensation filter coefficient|
|0x414|[mp_para_tap_coef_3](#mp_para_tap_coef_3)|pdm input/output channel CIC compensation filter coefficient|
|0x418|[mp_para_tap_coef_4](#mp_para_tap_coef_4)|pdm input/output channel CIC compensation filter coefficient|
|0x41c|[mp_para_tap_coef_5](#mp_para_tap_coef_5)|pdm input/output channel CIC compensation filter coefficient|
|0x420|[mp_para_tap_coef_6](#mp_para_tap_coef_6)|pdm input/output channel CIC compensation filter coefficient|
|0x424|[mp_para_tap_coef_7](#mp_para_tap_coef_7)|pdm input/output channel CIC compensation filter coefficient|
|0x428|[mp_para_tap_coef_8](#mp_para_tap_coef_8)|pdm input/output channel CIC compensation filter coefficient|
|0x42C|[mp_para_tap_coef_9](#mp_para_tap_coef_9)|pdm input/output channel CIC compensation filter coefficient|
|0x430|[mp_para_tap_coef_10](#mp_para_tap_coef_10)|pdm input/output channel CIC compensation filter coefficient|
|0x434|[mp_para_tap_coef_11](#mp_para_tap_coef_11)|pdm input/output channel CIC compensation filter coefficient|
|0x438|[mp_para_tap_coef_12](#mp_para_tap_coef_12)|pdm input/output channel CIC compensation filter coefficient|
|0x43c|[mp_para_tap_coef_13](#mp_para_tap_coef_13)|pdm input/output channel CIC compensation filter coefficient|
|0x440|[mp_para_tap_coef_14](#mp_para_tap_coef_14)|pdm input/output channel CIC compensation filter coefficient|
|0x444|[mp_para_tap_coef_15](#mp_para_tap_coef_15)|pdm input/output channel CIC compensation filter coefficient|
|0x448|[hbf_para_tap_coef_0](#hbf_para_tap_coef_0)|pdm input/output channel HBF filter coefficient|
|0x44c|[hbf_para_tap_coef_1](#hbf_para_tap_coef_1)|pdm input/output channel HBF filter coefficient|
|0x450|[hbf_para_tap_coef_2](#hbf_para_tap_coef_2)|pdm input/output channel HBF filter coefficient|
|0x454|[hbf_para_tap_coef_3](#hbf_para_tap_coef_3)|pdm input/output channel HBF filter coefficient|
|0x458|[hbf_para_tap_coef_4](#hbf_para_tap_coef_4)|pdm input/output channel HBF filter coefficient|
|0x45c|[hbf_para_tap_coef_5](#hbf_para_tap_coef_5)|pdm input/output channel HBF filter coefficient|
|0x460|[hbf_para_tap_coef_6](#hbf_para_tap_coef_6)|pdm input/output channel HBF filter coefficient|
|0x464|[hbf_para_tap_coef_7](#hbf_para_tap_coef_7)|pdm input/output channel HBF filter coefficient|
|0x468|[hbf_para_tap_coef_8](#hbf_para_tap_coef_8)|pdm input/output channel HBF filter coefficient|
|0x46c|[hbf_para_tap_coef_9](#hbf_para_tap_coef_9)|pdm input/output channel HBF filter coefficient|
|0x470|[hbf_para_tap_coef_10](#hbf_para_tap_coef_10)|pdm input/output channel HBF filter coefficient|
|0x474|[hbf_para_tap_coef_11](#hbf_para_tap_coef_11)|pdm input/output channel HBF filter coefficient|
|0x478|[hbf_para_tap_coef_12](#hbf_para_tap_coef_12)|pdm input/output channel HBF filter coefficient|
|0x47c|[hbf_para_tap_coef_13](#hbf_para_tap_coef_13)|pdm input/output channel HBF filter coefficient|
|0x480|[hbf_para_tap_coef_14](#hbf_para_tap_coef_14)|pdm input/output channel HBF filter coefficient|
|0x484|[hbf_para_tap_coef_15](#hbf_para_tap_coef_15)|pdm input/output channel HBF filter coefficient|
|0x488|[hbf_para_tap_coef_16](#hbf_para_tap_coef_16)|pdm input/output channel HBF filter coefficient|
|0x48c|[hbf_para_tap_coef_17](#hbf_para_tap_coef_17)|pdm input/output channel HBF filter coefficient|
|0x490|[hbf_para_tap_coef_18](#hbf_para_tap_coef_18)|pdm input/output channel HBF filter coefficient|
|0x494|[hbf_para_tap_coef_19](#hbf_para_tap_coef_19)|pdm input/output channel HBF filter coefficient|
|0x498|[hbf_para_tap_coef_20](#hbf_para_tap_coef_20)|pdm input/output channel HBF filter coefficient|
|0x49c|[hbf_para_tap_coef_21](#hbf_para_tap_coef_21)|pdm input/output channel HBF filter coefficient|
|0x4A0|[hbf_para_tap_coef_22](#hbf_para_tap_coef_22)|pdm input/output channel HBF filter coefficient|
|0x4A4|[hbf_para_tap_coef_23](#hbf_para_tap_coef_23)|pdm input/output channel HBF filter coefficient|
|0x4A8|[hbf_para_tap_coef_24](#hbf_para_tap_coef_24)|pdm input/output channel HBF filter coefficient|
|0x4AC|[hbf_para_tap_coef_25](#hbf_para_tap_coef_25)|pdm input/output channel HBF filter coefficient|
|0x4B0|[hbf_para_tap_coef_26](#hbf_para_tap_coef_26)|pdm input/output channel HBF filter coefficient|
|0x4B4|[hbf_para_tap_coef_27](#hbf_para_tap_coef_27)|pdm input/output channel HBF filter coefficient|
|0x4B8|[hbf_para_tap_coef_28](#hbf_para_tap_coef_28)|pdm input/output channel HBF filter coefficient|
|0x4BC|[pdm_channel_enable](#pdm_channel_enable)|CFG|
|0x4C0|[pdm2pcm_out_data](#pdm2pcm_out_data)|CFG|
|0x4C4|[pdm_interrupt](#pdm_interrupt)|CFG|
|0x640|[pdmin_clk_spike](#pdmin_clk_spike)|CFG|
|0x644|[pdmin_ch_spike](#pdmin_ch_spike)|CFG|
|0x648|[pdm2pcm_fltr_bypass](#pdm2pcm_fltr_bypass)|CFG|

#### 11.1.5.3 Detail Registers Description

##### I2S Registers

<a id="IER"></a>
IER, DW_apb_i2s Enable Register acts as a global enable/disable for DW_apb_i2s.<br>
Offset Address: 0x400 Total Reset Value: 0x0000_0000<br>

|Bits|Name|Access|Description|Reset|
|----|----|------|-----------|-----|
|[31:1]|RSVD_IER|R|RSVD_IER Reserved bits - Read Only Exists: Always|0x0000_0000|
|[0]|IEN|R/W|DW_apb_i2s enable.  This bit enables or disables DW_apb_i2s. A disable on this bit overrides any other block or channel enables and flushes all FIFOs.  Values: 0x0 (DISABLED): DW_apb_i2s disabled.  0x1 (ENABLED): DW_apb_i2s enabled Value Exists: Always|0x0|

<a id="IRER"></a>
IRER, I2S Receiver Block Enable Register acts as an enable/disable for the DW_apb_i2s Receiver block.<br>
Offset Address: 0x404 Total Reset Value: 0x0000_0000<br>

|Bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:1]|R|RSVD_IRER|RSVD_IRER Reserved bits - Read Only Exists: Always|0x0000_0000|
|[0]|R/W|RXEN|Receiver block enable.  This bit enables or disables the receiver. A disable on this bit overrides any individual receive channel enables.  Values: 0x0 (DISABLED): Receiver disabled 0x1 (ENABLED): Receiver enabled Exists: I2S_TRANSMITTER_BLOCK = 1|0x0|

<a id="ITER"></a>
ITER, I2S Transmitter Block Enable Register acts as an enable/disable for the DW_apb_i2s Transmitter block.<br>
Offset Address: 0x408 Total Reset Value: 0x0000_0000<br>

|Bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:1]|R|RSVD_ITER|RSVD_ITER Reserved bits - Read Only Exists: Always|0x0000_0000|
|[0]|R/W|TXEN|Transmitter block enable.  This bit enables or disables the transmitter. A disable on this bit overrides any individual transmit channel enables.  Values: 0x0 (DISABLED): Transmitter disabled 0x1 (ENABLED): Transmitter enabled Exists: I2S_TRANSMITTER_BLOCK = 1|0x0|

<a id="CER"></a>
CER, Clock Enable Register acts as an enable/disable for the DW_apb_i2s Clock Generation block| the clock signals sclk_en| which is only relevant in master mode (I2S_MODE_EN = 1). When this block is enabled| ws_out| and sclk_gate appear on the interface.<br>
Offset Address: 0x40c Total Reset Value: 0x0000_0000<br>

|Bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:1]|R|RSVD_CER|RSVD_CER Reserved bits - Read Only Exists: Always|0x0000_0000|
|[0]|R/W|CLKEN|"Clock generation enable/disable.  This bit enables/disables the clock generation signals when DW_apb_i2s is a master: sclk_en ws_out and sclk_gate.  Values: 0x0 (DISABLED): Clock generation disabled 0x1 (ENABLED): Clock generation enabled Exists: This register is only relevant when the component is configured to be a master (I2S_MODE_EN = 1)."|0x0|

<a id="CCR"></a>
CCR, Clock Configuration Register configures the ws_out and sclk_gate signals when DW_apb_i2s is a master.<br>
Offset Address: 0x410 Total Reset Value: 0x0000_0010<br>

|Bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:5]|R|RSVD_CCR|RSVD_CCR Reserved bits - Read Only Exists: Always|0x000_0000|
|[4:3]|R/W|WSS|These bits are used to program the number of sclk cycles for which the word select line (ws_out) stays in the left or right sample mode. The I2S Clock Generation block must be disabled (CER[0] = 0) prior to any changes in this value.  Values: 0x0 (CLOCK_CYCLES_16): 16 sclk cycles; 0x1 (CLOCK_CYCLES_24): 24 sclk cycles; 0x2 (CLOCK_CYCLES_32): 32 sclk cycles; Exists: This register is only relevant when component is configured to be a master (I2S_MODE_EN = 1).|0x2|
|[2:0]|R/W|SCLKG|These bits are used to program the gating of sclk. The programmed gating value must be less than or equal to the largest configured/programmed audio resolution to prevent the truncating of RX/TX data. The I2S Clock Generation block must be disabled (CER[0] = 0) before making any changes in this value.  Values: 0x0 (NO_CLOCK_GATING): Clock gating is disabled; 0x1 (CLOCK_CYCLES_12): Gating after 12 sclk cycles; 0x2 (CLOCK_CYCLES_16): Gating after 16 sclk cycles; 0x3 (CLOCK_CYCLES_20): Gating after 20 sclk cycles; 0x4 (CLOCK_CYCLES_24): Gating after 24 sclk cycles; Exists: This register is only relevant when component is configured to be a master (I2S_MODE_EN = 1).|0x0|

<a id="RXFFR"></a>
RXFFR, Receiver Block FIFO Reset Register specifies the Receiver Block FIFO Reset Register.<br>
Offset Address: 0x414 Total Reset Value: 0x0000_0000<br>

|Bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:1]|W|RSVD_RXFFR|RSVD_RXFFR Reserved bits - Write Only Exists: Always Volatile: true|0x0000_0000|
|[0]|W|RXFFR|Receiver FIFO Reset.  Writing a 1 to this register flushes all the RX FIFOs (this is a self clearing bit). The Receiver Block must be disabled before writing to this bit.  Values: 0x0 (NO_FLUSH): Does not flush the RX FIFO 0x1 (FLUSH): Flushes the RX FIFO Exists: I2S_RECEIVER_BLOCK = 1 Volatile: true|0x0|

<a id="TXFFR"></a>
TXFFR, Transmitter Block FIFO Reset Register specifies the Transmitter Block FIFO Reset Register.<br>
Offset Address: 0x418 Total Reset Value: 0x0000_0000<br>

|Bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:1]|W|RSVD_TXFFR|RSVD_TXFFR Reserved bits - Write Only Exists: Always Volatile: true|0x0000_0000|
|[0]|W|TXFFR|Transmitter FIFO Reset.  Writing a 1 to this register flushes all the TX FIFOs (this is a self clearing bit). The Transmitter Block must be disabled prior to writing this bit.  Values: 0x0 (NO_FLUSH): Does not flush the TX FIFO 0x1 (FLUSH): Flushes the TX FIFO Exists: I2S_TRANSMITTER_BLOCK = 1 Volatile: true|0x0|

<a id="LRBRx"></a>
LRBRx (for x = 0; x <= 1), Left Receive Buffer Register x specifies the Left Receive Buffer Register.<br>
Offset Address: 0x420 + 0x40*x Total Reset Value: 0x0000_0000<br>

|Bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:0]|R|LRBRx|"The left stereo data received serially from the receive channel input (sdix). If the RX FIFO is full and the two-stage read operation (for instance, a read from LRBRx followed by a read from RRBRx) is not performed before the start of the next stereo pair, then the new data is lost and an overrun interrupt occurs. (data already in the RX FIFO is preserved.) Note: Before reading this register again, the right stereo data must be read from RRBRx or the status/interrupts will not be valid. Exists: I2S_RX_CHANNELS > x "|0x0000_0000|

<a id="LTHRx"></a>
LTHRx (for x = 0; x <= 1), Left Transmit Holding Register x specifies the Left Transmit Holding Register.<br>
Offset Address: 0x420 + 0x40*x Total Reset Value: 0x0000_0000<br>

|Bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:0]|W|LTHRx|The left stereo data to be transmitted serially through the transmit channel output (sdox) is written through this register. Writing is a two-stage process: 1. A write to this register passes the left stereo sample to the transmitter.  2. This MUST be followed by writing the right stereo sample to the RTHRx register.  Data must only be written to the FIFO when it is not full. Any attempt to write to a full FIFO results in that data being lost and an overrun interrupt being generated. Exists: I2S_TX_CHANNELS > x|NA|

<a id="RRBRx"></a>
RRBRx (for x = 0; x <= 1), Right Transmit Holding Register x specifies the Right Receive Buffer Register.<br>
Offset Address: 0x424 + 0x40*x Total Reset Value: 0x0000_0000<br>

|Bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:0]|R|RRBRx|"The right stereo data received serially from the receive channel input (sdix) is read through this register. If the RX FIFO is full and the two-stage read operation (for instance, read from LRBRx followed by a read from RRBRx) is not performed before the start of the next stereo pair, then the new data is lost and an overrun interrupt occurs. (Data already in the RX FIFO is preserved.) Note: Prior to reading this register, the left stereo data MUST be read from LRBRx, or the status/interrupts will not be valid. Exists: I2S_RX_CHANNELS > x Volatile: true Range Variable[x]: I2S_RX_WORDSIZE_x - 1"|0x0000_0000|

<a id="RTHRx"></a>
RTHRx (for x = 0; x <= 1), Right Transmit Holding Register x  specifies the Right Transmit Holding Register.<br>
Offset Address: 0x424 + 0x40*x

|Bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:0]|W|RTHRx|The right stereo data to be transmitted serially through the transmit channel output (sdox) is written through this register. Writing is a two-stage process: 1. A left stereo sample MUST be written to the LTHRx register.  2. A write to this register passes the right stereo sample to the transmitter.  Data should only be written to the FIFO when it is not full. Any attempt to write to a full FIFO results in that data being lost and an overrun interrupt being generated. Exists: I2S_TX_CHANNELS > x |NA|

<a id="RERx"></a>
RERx (for x = 0; x <= 1), Receive Enable Register x specifies the Receive Enable Register.<br>
Offset Address: 0x428 + 0x40*x Total Reset Value: 0x0000_0001<br>

|Bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:1]|R|RSVD_RERx|RSVD_RERx Reserved bits - Read Only Exists: Always|0x0000_0000|
|[0]|R/W|RXCHENx|"Receive channel enable. This bit enables/disables a receive channel, independently of all other channels.  On enable, the channel begins receiving on the next left stereo cycle.  A global disable of DW_apb_i2s (IER[0] = 0) or the Receiver block (IRER[0] = 0) overrides this value.  Values: 0x0 (DISABLED): Receive Channel Disable 0x1 (ENABLED): Receive Channel Enable Exists: I2S_RX_CHANNELS > x"|0x1|

<a id="TERx"></a>
TERx (for x = 0; x <= 1), Transmit Enable Register x specifies the Transmit Enable Register.<br>
Offset Address: 0x42C + 0x40*x Total Reset Value: 0x0000_0001<br>

|Bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:1]|R|RSVD_TERx|RSVD_TERx Reserved bits - Read Only Exists: Always|0x0000_0000|
|[0]|R/W|TXCHENx|"Transmit channel enable. This bit enables/disables a transmit channel, independently of all other channels.  On enable, the channel begins transmitting on the next left stereo cycle.  A global disable of DW_apb_i2s (IER[0] = 0) or Transmitter block (ITER[0] = 0) overrides this value.  Values: 0x0 (DISABLED): Transmit Channel Disable 0x1 (ENABLED): Transmit Channel Enable Exists: I2S_TX_CHANNELS > x"|0x1|

<a id="RCRx"></a>
RCRx (for x = 0; x <= 1), Receive Configuration Register x specifies the Receive Configuration Register.<br>
Offset Address: 0x430 + 0x40*x Total Reset Value: 0x0000_0005<br>

|Bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:3]|R|RSVD_RCRx|RSVD_RCRx Reserved bits - Read Only Exists: Always|0x0000_0000|
|[2:0]|R/W|WLEN|"These bits are used to program the desired data resolution of the receiver and enables the LSB of the incoming left (or right) word to be placed in the  LSB of the LRBRx (or RRBRx) register.  Programmed data resolution must be less than or equal to I2S_RX_WORDSIZE_x. If the selected resolution is greater than the I2S_RX_WORDSIZE_x, the receive channel defaults back to I2S_RX_WORDSIZE_RESET_VALUE_x.  The channel must be disabled prior to any changes in this value (RER0[0] = 0).  Values: 0x0 (IGNORE_WORD_LENGTH): Ignore the word length 0x1 (RESOLUTION_12_BIT): 12-bit data resolution of the receiver.  0x2 (RESOLUTION_16_BIT): 16-bit data resolution of the receiver.  0x3 (RESOLUTION_20_BIT): 20-bit data resolution of the receiver.  0x4 (RESOLUTION_24_BIT): 24-bit data resolution of the receiver.  0x5 (RESOLUTION_32_BIT): 32-bit data resolution of the receiver. Exists: I2S_RX_CHANNELS > x"|0x5|

<a id="TCRx"></a>
TCRx (for x = 0; x <= 1), Transmit Configuration Register x specifies the Transmit Configuration Register.<br>
Offset Address: 0x434 + 0x40*x Total Reset Value: 0x0000_0005<br>

|Bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:3]|R|RSVD_TCRx|RSVD_TCRx Reserved bits - Read Only Exists: Always|0x0000_0000|
|[2:0]|R/W|WLEN|"These bits are used to program the data resolution of the transmitter and ensures the MSB of the data is transmitted first.  Programmed resolution must be less than or equal to I2S_TX_WORDSIZE_x. If the selected resolution is greater than I2S_TX_WORDSIZE_x, the transmit channel defaults back to I2S_TX_WORDSIZE_RESET_VALUE_x value.  The channel must be disabled prior to any changes in this value (TER0[0] = 0).  Values: 0x0 (IGNORE_WORD_LENGTH): Ignore the word length 0x1 (RESOLUTION_12_BIT): 12-bit data resolution of the transmitter.  0x2 (RESOLUTION_16_BIT): 16-bit data resolution of the transmitter.  0x3 (RESOLUTION_20_BIT): 20-bit data resolution of the transmitter.  0x4 (RESOLUTION_24_BIT): 24-bit data resolution of the transmitter.  0x5 (RESOLUTION_32_BIT): 32-bit data resolution of the transmitter. Exists: I2S_TX_CHANNELS > x"|0x5|

<a id="ISRx"></a>
ISRx (for x = 0; x <= 1), Interrupt status Register x specifies the Interrupt Status Register.<br>
Offset Address: 0x438 + 0x40*x Total Reset Value: 0x0000_0010<br>

|Bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:6]|R|RSVD31_6|RSVD31_6 Reserved bits - Read Only Exists: Always Volatile: true|0x000_0000|
|[5]|R|TXFO|Status of Data Overrun interrupt for the TX channel.  This bit specifies whether the TX FIFO write is valid or an overrun. Attempt to write to full TX FIFO.  Values: 0x0 (WRITE_VALID): TX FIFO write valid 0x1 (WRITE_OVERRUN): TX FIFO write overrun Exists: (I2S_TX_CHANNELS>x && I2S_TRANSMITTER_BLOCK==1) Volatile: true|0x0|
|[4]|R|TXFE|Status of Transmit Empty Trigger interrupt.  This bit specifies whether the TX FIFO trigger level has reached or not. TX FIFO is empty.  Values: 0x0 (REACHED_TRIGGER_LEVEL): TX FIFO trigger level is reached 0x1 (NOT_REACHED): TX FIFO trigger level is not reached Exists: (I2S_TX_CHANNELS>x  && I2S_TRANSMITTER_BLOCK==1) Volatile: true|0x1|
|[3:2]|R|RSVD3_2|RSVD3_2 Reserved bits - Read Only Exists: Always Volatile: true|0x0|
|[1]|R|RXFO|Status of Data Overrun interrupt for the RX channel. Incoming data lost due to a full RX FIFO.  Values: 0x0 (WRITE_VALID): RX FIFO write valid 0x1 (WRITE_OVERRUN): RX FIFO write overrun Exists: (I2S_RX_CHANNELS>x && I2S_RECEIVER_BLOCK==1) Volatile: true|0x0|
|[0]|R|RXDA|Status of Receive Data Available interrupt. This bit denotes the status of the RX FIFO trigger level.  Values: 0x1 (REACHED_TRIGGER_LEVEL): RX FIFO trigger level is reached 0x0 (NOT_REACHED): RX FIFO trigger level is not reached Exists: (I2S_RX_CHANNELS>x && I2S_RECEIVER_BLOCK==1) Volatile: true|0x0|

<a id="IMRx"></a>
IMRx (for x = 0; x <= 1), Interrupt Mask Register x specifies the Interrupt Mask Register.<br>
Offset Address: 0x43C + 0x40*x Total Reset Value: 0x0000_0033<br>

|Bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:6]|R|RSVD_IMR0_6_31|RSVD_IMR0_6_31 Reserved bits - Read Only Exists: Always|0x000_0000|
|[5]|R/W|TXFOM|Mask TX FIFO Overrun interrupt.  This bit masks or unmasks a TX FIFO overrun interrupt.  Values: 0x1 (MASK_INTERRUPT): Masks TX FIFO Overrun interrupt 0x0 (UNMASK_INTERRUPT): Unmasks TX FIFO Overrun interrupt|0x1|
|[4]|R/W|TXFEM|Mask TX FIFO Empty interrupt.  This bit masks or unmasks a TX FIFO Empty interrupt.  Values: 0x1 (MASK_INTERRUPT): Masks TX FIFO Empty interrupt 0x0 (UNMASK_INTERRUPT): Unmasks TX FIFO Empty interrupt Exists: Always|0x1|
|[3:2]|R|RSVD_IMR0_2_3|RSVD_IMRO_2_3 Reserved bits - Read Only Exists: Always|0x0|
|[1]|R/W|RXFOM|Mask RX FIFO Overrun interrupt.  This bit masks or unmasks an RX FIFO Overrun interrupt.  Values: 0x1 (MASK_INTERRUPT): Masks RX FIFO Overrun interrupt 0x0 (UNMASK_INTERRUPT): Unmasks RX FIFO Overrun interrupt|0x1|
|[0]|R/W|RXDAM|Mask RX FIFO Data Available interrupt.  This bit masks or unmasks an RX FIFO Data Available interrupt.  Values: 0x1 (MASK_INTERRUPT): Masks RX FIFO data available interrupt 0x0 (UNMASK_INTERRUPT): Unmasks RX FIFO data available interrupt|0x1|

<a id="RORx"></a>
RORx (for x = 0; x <= 1), Receive Overrun Register x specifies the Receive Overrun Register.<br>
Offset Address: 0x440 + 0x40*x Total Reset Value: 0x0000_0000<br>

|Bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:1]|R|RSVD_RORx|"RSVD_RORx Reserved bits - Read Only Exists: Always Volatile: true"|0x0000_0000|
|[0]|R|RXCHO|"Read this bit to clear the RX FIFO Data Overrun interrupt.  Values: 0x0 (WRITE_VALID): RX FIFO write valid 0x1 (WRITE_OVERRUN): RX FIFO write overrun Exists: I2S_RX_CHANNELS > x Volatile: true"|0x0|

<a id="TORx"></a>
TORx (for x = 0; x <= 1), Transmit Overrun Register x specifies the Transmit Overrun Register.<br>
Offset Address: 0x444 + 0x40*x Total Reset Value: 0x0000_0000<br>

|Bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:1]|R|RSVD_TORx|"RSVD_TORx Reserved bits - Read Only Exists: Always Volatile: true"|0x0000_0000|
|[0]|R|TXCHO|"Read this bit to clear the TX FIFO Data Overrun interrupt.  Values: 0x0 (WRITE_VALID): TX FIFO write valid 0x1 (WRITE_OVERRUN): TX FIFO write overrun Exists: I2S_TX_CHANNELS > x Volatile: true"|0x0|

<a id="RFCRx"></a>
RFCRx (for x = 0; x <= 1), Receive FIFO Configuration Register specifies the Receive FIFO Configuration Register.<br>
Offset Address: 0x448 + 0x40*x Total Reset Value: 0x0000_0003<br>

|Bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:4]|R|RSVD_RFCRx|RSVD_RFCRx Reserved bits - Read Only Exists: Always|0x000_0000|
|[3:0]|R/W|RXCHDT|"These bits program the trigger level in the RX FIFO at which the Received Data Available interrupt is generated.  Trigger Level = Programmed Value + 1 (for example, 1 to I2S_RX_FIFO_DEPTH_x) Valid RXCHDT values: 0 to (I2S_RX_FIFO_x - 1) If an illegal value is programmed, these bits saturate to (I2S_RX_FIFO_x - 1).  The channel must be disabled prior to any changes in this value (that is, RER0[0] = 0).  Values: 0x0 (TRIGGER_LEVEL_1): Interrupt trigger when FIFO level is 1.  0x1 (TRIGGER_LEVEL_2): Interrupt trigger when FIFO level is 2.  0x2 (TRIGGER_LEVEL_3): Interrupt trigger when FIFO level is 3.  0x3 (TRIGGER_LEVEL_4): Interrupt trigger when FIFO level is 4.  0x4 (TRIGGER_LEVEL_5): Interrupt trigger when FIFO level is 5.  0x5 (TRIGGER_LEVEL_6): Interrupt trigger when FIFO level is 6.  0x6 (TRIGGER_LEVEL_7): Interrupt trigger when FIFO level is 7.  0x7 (TRIGGER_LEVEL_8): Interrupt trigger when FIFO level is 8.  0x8 (TRIGGER_LEVEL_9): Interrupt trigger when FIFO level is 9.  0x9 (TRIGGER_LEVEL_10): Interrupt trigger when FIFO level is 10.  0xa (TRIGGER_LEVEL_11): Interrupt trigger when FIFO level is 11.  0xb (TRIGGER_LEVEL_12): Interrupt trigger when FIFO level is 12.  0xc (TRIGGER_LEVEL_13): Interrupt trigger when FIFO level is 13.  0xd (TRIGGER_LEVEL_14): Interrupt trigger when FIFO level is 14.  0xe (TRIGGER_LEVEL_15): Interrupt trigger when FIFO level is 15.  0xf (TRIGGER_LEVEL_16): Interrupt trigger when FIFO level is 16. Exists: I2S_RX_CHANNELS > x"|0x3|

<a id="TFCRx"></a>
TFCRx (for x = 0; x <= 1), Transmit FIFO Configuration Register x specifies the Transmit FIFO Configuration Register.<br>
Offset Address: 0x44C + 0x40*x Total Reset Value: 0x0000_0003<br>

|Bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:4]|R|RSVD_TFCRx|RSVD_TFCRx Reserved bits - Read Only Exists: Always|0x000_0000|
|[3:0]|R/W|TXCHET|"These bits program the trigger level in the TX FIFO at which the Empty Threshold Reached Interrupt is generated.  Trigger Level = TXCHET TXCHET values: 0 to (I2S_TX_FIFO_x - 1) If an illegal value is programmed, these bits saturate to (I2S_TX_FIFO_x - 1). The channel must be disabled prior to any changes in this value (that is, TER0[0] = 0).  Values: 0x0 (TRIGGER_LEVEL_1): Interrupt trigger when FIFO level is 1.  0x1 (TRIGGER_LEVEL_2): Interrupt trigger when FIFO level is 2.  0x2 (TRIGGER_LEVEL_3): Interrupt trigger when FIFO level is 3.  0x3 (TRIGGER_LEVEL_4): Interrupt trigger when FIFO level is 4.  0x4 (TRIGGER_LEVEL_5): Interrupt trigger when FIFO level is 5.  0x5 (TRIGGER_LEVEL_6): Interrupt trigger when FIFO level is 6.  0x6 (TRIGGER_LEVEL_7): Interrupt trigger when FIFO level is 7.  0x7 (TRIGGER_LEVEL_8): Interrupt trigger when FIFO level is 8.  0x8 (TRIGGER_LEVEL_9): Interrupt trigger when FIFO level is 9.  0x9 (TRIGGER_LEVEL_10): Interrupt trigger when FIFO level is 10.  0xa (TRIGGER_LEVEL_11): Interrupt trigger when FIFO level is 11.  0xb (TRIGGER_LEVEL_12): Interrupt trigger when FIFO level is 12.  0xc (TRIGGER_LEVEL_13): Interrupt trigger when FIFO level is 13.  0xd (TRIGGER_LEVEL_14): Interrupt trigger when FIFO level is 14.  0xe (TRIGGER_LEVEL_15): Interrupt trigger when FIFO level is 15.  0xf (TRIGGER_LEVEL_16): Interrupt trigger when FIFO level is 16. Exists: I2S_TX_CHANNELS > x"|0x3|

<a id="RFFx"></a>
RFFx (for x = 0; x <= 1), Receive FIFO Flush Register x specifies the Receive FIFO Flush Register.<br>
Offset Address: 0x450 + 0x40*x Total Reset Value: NA<br>

|Bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:1]|W|RSVD_RFFx|RSVD_RFFx Reserved bits - Write Only Exists: Always Volatile: true|NA|
|[0]|W|RXCHFR|Receive Channel FIFO Reset.  Writing a 1 to this register flushes an individual RX FIFO (This is a self clearing bit.). A Rx channel or block must be disabled prior to writing to this bit.  Values: 0x0 (NO_FLUSH): Does not flush an individual RX FIFO 0x1 (FLUSH): Flushes an individual RX FIFO Exists: I2S_RX_CHANNELS > x Volatile: true|NA|

<a id="TFFx"></a>
TFFx (for x = 0; x <= 1), Transmit FIFO Flush Register x specifies the Transmit FIFO Flush Register.<br>
Offset Address: 0x454 + 0x40*x Total Reset Value: NA<br>

|Bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:1]|W|RSVD_TFFx|RSVD_TFFx Reserved bits - Write Only Exists: Always Volatile: true|NA|
|[0]|W|TXCHFR|Transmit Channel FIFO Reset.  Writing a 1 to this register flushes channels TX FIFO (This is a self clearing bit.). The TX channel or block must be disabled prior to writing to this bit.  Values: 0x0 (NO_FLUSH): Do not flushes channels TX FIFO.  0x1 (FLUSH): Flushes channels TX FIFO.  Exists: I2S_TX_CHANNELS > x Volatile: true|NA|

<a id="RXDMA"></a>
RXDMA, Receiver Block DMA Register allows access to all enabled Receive channels via a single point rather than through the LRBRx and RRBRx registers. The Receive channels are targeted in a cyclical fashion (starting at the lowest numbered enabled channel) and takes two reads (left and right stereo data) before the component points to the next channel.<br>
The following example describes the behavior of this register for a component that has been configured with four Receive channels where Channels 0 and 3 are enabled:<br>
Order of returned read data:<br>

1. Ch0 - Left Data<br>
2. Ch0 - Right Data<br>
3. Ch3 - Left Data<br>
4. Ch3 - Right Data<br>
5. Ch0 - Left Data<br>
6. Ch0 - Right Data and so on<br>
Note: There is no read coherency logic; hence the APB_DATA_WIDTH must be greater than or equal to the largest Receive channel word size to ensure all half data pairs can be accessed using a single read.<br>
Channels can be enabled or disabled during the read cycles; however DW_apb_i2s does not support disabling a channel in the middle of a stereo pair.<br>
Offset Address: 0x5c0 Total Reset Value: 0x0000_0000<br>

|Bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:0]|RXDMA|R|"Receiver Block DMA Register.  These bits are used to cycle repeatedly through the enabled receive channels (from lowest numbered to highest), reading stereo data pairs. Exists: I2S_RECEIVER_BLOCK = 1 Volatile: true"|0x0000_0000|

<a id="RRXDMA"></a>
RRXDMA, Reset Receiver Block DMA Register is The RXDMA can be reset to the lowest enabled Channel via the RRXDMA register. The RRXDMA register can be written to at any stage of the RXDMAs read cycle" however,  it has no effect when the component is in the middle of a stereo pair read. The following example describes the operation of this register for a system with four Receive channels, where channels 0,1,2, and 3 are enabled.<br>
Order of returned read data:<br>

1. Ch0 - Left Data<br>
2. Ch0 - Right Data<br>
3. RRXDMA Reset<br>
4. Ch0 - Left Data<br>
5. Ch0 - Right Data<br>
6. Ch1 - Left Data<br>
7. RRXDMA Reset - No effect (read not complete)<br>
8. Ch1 - Right Data etc.<br>
9. Ch2 - Left Data<br>
10. Ch2 - Right Data<br>
11. RRXDMA Reset<br>
12. Ch0 - Left Data<br>
13. Ch0 - Right Data<br>
Offset Address: 0x5c4 Total Reset Value: NA<br>

|Bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:1]|W|RSVD_RRXDMA|RSVD_RRXDMA Reserved bits - Write Only Exists: Always Volatile: true|NA|
|[0]|W|RRXDMA|"Reset Receiver Block DMA Register.  Writing a 1 to this self-clearing register resets the RXDMA register mid-cycle to point to the lowest enabled Receive channel.  Note: Writing to this register has no effect if the component is performing a stereo pair read (such as, when left stereo data has been read but not right stereo data).  Values: 0x1 (RESET): Reset Receiver Block DMA Register Exists: I2S_RECEIVER_BLOCK = 1 and I2S_RX_CHANNELS > 1 Volatile: true"|NA|

<a id="TXDMA"></a>
TXDMA, Transmitter Block DMA Register is The TXDMA register functions similar to the RXDMA register and allows write accesses to all of the enabled Transmit channels via a single point rather than through the LTHRx and RTHRx registers.<br>
Note: There is no write coherency logic the APB_DATA_WIDTH must be greater than or equal to the largest Transmit channel word size to ensure all half data pairs can be written using a single write.<br>
Channels can be enabled or disabled during the write cycles; however DW_apb_i2s does not support disabling a channel in the middle of a stereo pair.<br>
Offset Address: 0x5c8 Total Reset Value: NA<br>

|Bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:0]|W|TXDMA|Transmitter Block DMA Register.  The register bits can be used to cycle repeatedly through the enabled Transmit channels (from lowest numbered to highest) to allow writing of stereo data pairs.  Exists: I2S_TRANSMITTER_BLOCK = 1 Volatile: true|NA|

<a id="RTXDMA"></a>
RTXDMA, Reset Transmitter Block DMA Register provides the same functionality as the RRXDMA register but targets TXDMA instead.<br>
Offset Address: 0x5cc Total Reset Value: NA<br>

|Bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:1]|W|RSVD_RTXDMA|RSVD_RTXDMA Reserved bits - Write Only Exists: Always Volatile: true|NA|
|[0]|W|RTXDMA|"Reset Transmitter Block DMA Register.  Writing a 1 to this self-clearing register resets the TXDMA register mid-cycle to point to the lowest enabled Transmit channel.  Note: This register has no effect in the middle of a stereo pair write (such as, when left stereo data has been written but not right stereo data).  Values: 0x1 (RESET): Reset Transmitter Block DMA Register Exists: I2S_TRANSMITTER_BLOCK = 1 and I2S_TX_CHANNELS > 1 Volatile: true"|NA|

##### PDM Registers

<a id="PDM_CONTROL_REG_0"></a>

PDM_CONTROL_REG_0 is PDM input configuration register. <br>
Offset Address: 0x400, Total Reset Value: 0x0000_0000

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:17]|RO|RSV|Reserved bit, return 0s when read.|0x0|
|[16]|RO|pdm_buf_rdy|buffer data ready can be read|0x0|
|[15]|RO|RSV|Reserved bit, return 0s when read.|0x0|
|[14]|RW|pdm_clk_sel|pdm_clk invert control signal: 1'b0: pdm_clk is same with pdm_clk_root 1'b1: pdm_clk is inverted of pdm_clk_root|0x0|
|[13]|RW|audio_dev_clk_sel|audio_clk invert control signal: 1'b0: audio_clk same as audio_dev_clk 1'b1: audio_clk is inverter of audio_dev_clk|0x0|
|[12:8]|RW|pdm_fifo_th|pdm fifo therhold for making dma request. Should match cfg in DMA.|0x0|
|[7:6]|RW|audio_in_mode|pdm_in0 and i2s_sdo1 multiplex IO37, 2'b10: IO37 is i2s_sdo1, others: IO37 is pdm_in0; pdm_in1 and i2s_sdo0 multiplex IO35, 2'b10: IO37 is i2s_sdo0, others: IO37 is pdm_in1.|0x0|
|[5]|RW|aud_codec_bypass|bypass audio codec, use I2S directly to IO for digital I2S microphone|0x0|
|[4]|RW|pdm_fifo_clr|pdm fifo clear|0x0|
|[3]|RW|pdm_out_endian|pdm output endian select, 28bits valid data location in 32bits data [pdm2pcm_out_data](#pdm2pcm_out_data): 1'b0: high 28bit(4bit channel number, 24bit pcm data) 1'b1: low  28bit(4bit channel number, 24bit pcm data)|0x0|
|[2]|RW|hbf_enable|hbf filter enable,hbf filter enable 0: disable 1: enable|0x0|
|[1]|RW|mpf_enable|mpf filter enable,cic compensate  filter enable 0: disable 1: enable|0x0|
|[0]|RW|pdm_en|pdm module enable 0: disable 1: enable|0x0|

<a id="PDM_CONTROL_REG_1"></a>
PDM_CONTROL_REG_1 is pdm oversampling rate control register.<br>
Offset Address: 0x404, Total Reset Value: 0x0000_0000

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:1]|RO|RSV|Reserved bit, return 0s when read.|0x0000_0000|
|[0]|RW|ord_sel|cic filter order select: 0 for 16; 1 for 32|0x0|

<a id="mp_para_tap_coef_0"></a>
mp_para_tap_coef_0 is cic compensate filter coefficient.<br>
Offset Address: 0x408, Total Reset Value: 0x00ff_fcc5

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:24]|RO|RSV|Reserved bit, return 0s when read.|0x00|
|[23:0]|WO|mp_para_tap_coef_0|mp_para_tap_coef_0,pdm input cic compensate filter coefficient|0xfffcc5|

<a id="mp_para_tap_coef_1"></a>
mp_para_tap_coef_1 is cic compensate filter coefficient.<br>
Offset Address: 0x40C, Total Reset Value: 0x00ff_e5aa

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:24]|RO|RSV|Reserved bit, return 0s when read.|0x00|
|[23:0]|WO|mp_para_tap_coef_1|mp_para_tap_coef_1,pdm input cic compensate filter coefficient|0xffe5aa|

<a id="mp_para_tap_coef_2"></a>
mp_para_tap_coef_2 is cic compensate filter coefficient.<br>
Offset Address: 0x410, Total Reset Value: 0x00ff_f1f0

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:24]|RO|RSV|Reserved bit, return 0s when read.|0x00|
|[23:0]|WO|mp_para_tap_coef_2|mp_para_tap_coef_2,pdm input cic compensate filter coefficient|0xfff1f0|

<a id="mp_para_tap_coef_3"></a>
mp_para_tap_coef_3 is cic compensate filter coefficient.<br>
Offset Address: 0x414, Total Reset Value: 0x0000_689f

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:24]|RO|RSV|Reserved bit, return 0s when read.|0x00|
|[23:0]|WO|mp_para_tap_coef_3|mp_para_tap_coef_3,pdm input cic compensate filter coefficient|0x00689f|

<a id="mp_para_tap_coef_4"></a>
mp_para_tap_coef_4 is cic compensate filter coefficient.<br>
Offset Address: 0x418, Total Reset Value: 0x0000_1e72

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:24]|RO|RSV|Reserved bit, return 0s when read.|0x00|
|[23:0]|WO|mp_para_tap_coef_4|mp_para_tap_coef_4,pdm input cic compensate filter coefficient|0x001e72|

<a id="mp_para_tap_coef_5"></a>
mp_para_tap_coef_5 is cic compensate filter coefficient.<br>
Offset Address: 0x41c, Total Reset Value: 0x00fe_c0ab

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:24]|RO|RSV|Reserved bit, return 0s when read.|0x00|
|[23:0]|WO|mp_para_tap_coef_5|mp_para_tap_coef_5,pdm input cic compensate filter coefficient|0xfec0ab|

<a id="mp_para_tap_coef_6"></a>
mp_para_tap_coef_6 is cic compensate filter coefficient.<br>
Offset Address: 0x420, Total Reset Value: 0x0000_1b7d

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:24]|RO|RSV|Reserved bit, return 0s when read.|0x00|
|[23:0]|WO|mp_para_tap_coef_6|mp_para_tap_coef_6,pdm input cic compensate filter coefficient|0x001b7d|

<a id="mp_para_tap_coef_7"></a>
mp_para_tap_coef_7 is cic compensate filter coefficient.<br>
Offset Address: 0x424, Total Reset Value: 0x0002_f9f2

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:24]|RO|RSV|Reserved bit, return 0s when read.|0x00|
|[23:0]|WO|mp_para_tap_coef_7|mp_para_tap_coef_7,pdm input cic compensate filter coefficient|0x02f9f2|

<a id="mp_para_tap_coef_8"></a>
mp_para_tap_coef_8 is cic compensate filter coefficient.<br>
Offset Address: 0x428, Total Reset Value: 0x00fe_9b02

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:24]|RO|RSV|Reserved bit, return 0s when read.|0x00|
|[23:0]|WO|mp_para_tap_coef_8|mp_para_tap_coef_8,pdm input cic compensate filter coefficient|0xfe9b02|

<a id="mp_para_tap_coef_9"></a>
mp_para_tap_coef_9 is cic compensate filter coefficient.<br>
Offset Address: 0x42C, Total Reset Value: 0x00fa_331b

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:24]|RO|RSV|Reserved bit, return 0s when read.|0x00|
|[23:0]|WO|mp_para_tap_coef_9|mp_para_tap_coef_9,pdm input cic compensate filter coefficient|0xfa331b|

<a id="mp_para_tap_coef_10"></a>
mp_para_tap_coef_10 is cic compensate filter coefficient.<br>
Offset Address: 0x430, Total Reset Value: 0x0005_2b14

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:24]|RO|RSV|Reserved bit, return 0s when read.|0x00|
|[23:0]|WO|mp_para_tap_coef_10|mp_para_tap_coef_10,pdm input cic compensate filter coefficient|0x052b14|

<a id="mp_para_tap_coef_11"></a>
mp_para_tap_coef_11 is cic compensate filter coefficient.<br>
Offset Address: 0x434, Total Reset Value: 0x0009_c3ec

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:24]|RO|RSV|Reserved bit, return 0s when read.|0x00|
|[23:0]|WO|mp_para_tap_coef_11|mp_para_tap_coef_11,pdm input cic compensate filter coefficient|0x09c3ec|

<a id="mp_para_tap_coef_12"></a>
mp_para_tap_coef_12 is cic compensate filter coefficient.<br>
Offset Address: 0x438, Total Reset Value: 0x00f1_a38d

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:24]|RO|RSV|Reserved bit, return 0s when read.|0x00|
|[23:0]|WO|mp_para_tap_coef_13|mp_para_tap_coef_12,pdm input cic compensate filter coefficient|0xf1a38d|

<a id="mp_para_tap_coef_13"></a>
mp_para_tap_coef_13 is cic compensate filter coefficient.<br>
Offset Address: 0x43c, Total Reset Value: 0x00ef_4245

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:24]|RO|RSV|Reserved bit, return 0s when read.|0x00|
|[23:0]|WO|mp_para_tap_coef_13|mp_para_tap_coef_13,pdm input cic compensate filter coefficient|0xef4245|

<a id="mp_para_tap_coef_14"></a>
mp_para_tap_coef_14 is cic compensate filter coefficient.<br>
Offset Address: 0x440, Total Reset Value: 0x002a_6908

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:24]|RO|RSV|Reserved bit, return 0s when read.|0x00|
|[23:0]|WO|mp_para_tap_coef_14|mp_para_tap_coef_14,pdm input cic compensate filter coefficient|0x2a6908|

<a id="mp_para_tap_coef_15"></a>
mp_para_tap_coef_15 is cic compensate filter coefficient.<br>
Offset Address: 0x444, Total Reset Value: 0x0055_7221

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:24]|RO|RSV|Reserved bit, return 0s when read.|0x00|
|[23:0]|WO|mp_para_tap_coef_15|mp_para_tap_coef_15,pdm input cic compensate filter coefficient|0x557221|

<a id="hbf_para_tap_coef_0"></a>
hbf_para_tap_coef_0 is hbf filter coefficient.<br>
Offset Address: 0x448, Total Reset Value: 0x00ff_fe94

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:24]|RO|RSV|Reserved bit, return 0s when read.|0x00|
|[23:0]|WO|hbf_para_tap_coef_0|hbf_para_tap_coef_0,pdm input hbf filter coefficient|0xfffe94|

<a id="hbf_para_tap_coef_1"></a>
hbf_para_tap_coef_1 is hbf filter coefficient.<br>
Offset Address: 0x44c, Total Reset Value: 0x0000_0236

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:24]|RO|RSV|Reserved bit, return 0s when read.|0x00|
|[23:0]|WO|hbf_para_tap_coef_1|hbf_para_tap_coef_1,pdm input hbf filter coefficient|0x000236|

<a id="hbf_para_tap_coef_2"></a>
hbf_para_tap_coef_2 is hbf filter coefficient.<br>
Offset Address: 0x450, Total Reset Value: 0x00ff_fca6

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:24]|RO|RSV|Reserved bit, return 0s when read.|0x00|
|[23:0]|WO|hbf_para_tap_coef_2|hbf_para_tap_coef_2,pdm input hbf filter coefficient|0xfffca6|

<a id="hbf_para_tap_coef_3"></a>
hbf_para_tap_coef_3 is hbf filter coefficient.<br>
Offset Address: 0x454, Total Reset Value: 0x0000_04fa

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:24]|RO|RSV|Reserved bit, return 0s when read.|0x00|
|[23:0]|WO|hbf_para_tap_coef_3|hbf_para_tap_coef_3,pdm input hbf filter coefficient|0x0004fa|

<a id="hbf_para_tap_coef_4"></a>
hbf_para_tap_coef_4 is hbf filter coefficient.<br>
Offset Address: 0x458, Total Reset Value: 0x00ff_f8c1

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:24]|RO|RSV|Reserved bit, return 0s when read.|0x00|
|[23:0]|WO|hbf_para_tap_coef_4|hbf_para_tap_coef_4,pdm input hbf filter coefficient|0xfff8c1|

<a id="hbf_para_tap_coef_5"></a>
hbf_para_tap_coef_5 is hbf filter coefficient.<br>
Offset Address: 0x45c, Total Reset Value: 0x0000_0a5c

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:24]|RO|RSV|Reserved bit, return 0s when read.|0x00|
|[23:0]|WO|hbf_para_tap_coef_5|hbf_para_tap_coef_5,pdm input hbf filter coefficient|0x000a5c|

<a id="hbf_para_tap_coef_6"></a>
hbf_para_tap_coef_6 is hbf filter coefficient.<br>
Offset Address: 0x460, Total Reset Value: 0x00ff_f172

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:24]|RO|RSV|Reserved bit, return 0s when read.|0x00|
|[23:0]|WO|hbf_para_tap_coef_6|hbf_para_tap_coef_6,pdm input hbf filter coefficient|0xfff172|

<a id="hbf_para_tap_coef_7"></a>
hbf_para_tap_coef_7 is hbf filter coefficient.<br>
Offset Address: 0x464, Total Reset Value: 0x0000_141d

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:24]|RO|RSV|Reserved bit, return 0s when read.|0x00|
|[23:0]|WO|hbf_para_tap_coef_7|hbf_para_tap_coef_7,pdm input hbf filter coefficient|0x00141d|

<a id="hbf_para_tap_coef_8"></a>
hbf_para_tap_coef_8 is hbf filter coefficient.<br>
Offset Address: 0x468, Total Reset Value: 0x00ff_e498

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:24]|RO|RSV|Reserved bit, return 0s when read.|0x00|
|[23:0]|WO|hbf_para_tap_coef_8|hbf_para_tap_coef_8,pdm input hbf filter coefficient|0xffe498|

<a id="hbf_para_tap_coef_9"></a>
hbf_para_tap_coef_9 is hbf filter coefficient.<br>
Offset Address: 0x46c, Total Reset Value: 0x0000_24ca

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:24]|RO|RSV|Reserved bit, return 0s when read.|0x00|
|[23:0]|WO|hbf_para_tap_coef_9|hbf_para_tap_coef_9,pdm input hbf filter coefficient|0x0024ca|

<a id="hbf_para_tap_coef_10"></a>
hbf_para_tap_coef_10 is hbf filter coefficient.<br>
Offset Address: 0x470, Total Reset Value: 0x00ff_cf3c

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:24]|RO|RSV|Reserved bit, return 0s when read.|0x00|
|[23:0]|WO|hbf_para_tap_coef_10|hbf_para_tap_coef_10,pdm input hbf filter coefficient|0xffcf3c|

<a id="hbf_para_tap_coef_11"></a>
hbf_para_tap_coef_11 is hbf filter coefficient.<br>
Offset Address: 0x474, Total Reset Value: 0x0000_3fdc

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:24]|RO|RSV|Reserved bit, return 0s when read.|0x00|
|[23:0]|WO|hbf_para_tap_coef_11|hbf_para_tap_coef_11,pdm input hbf filter coefficient|0x003fdc|

<a id="hbf_para_tap_coef_12"></a>
hbf_para_tap_coef_12 is hbf filter coefficient.<br>
Offset Address: 0x478, Total Reset Value: 0x00ff_ad4d

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:24]|RO|RSV|Reserved bit, return 0s when read.|0x00|
|[23:0]|WO|hbf_para_tap_coef_12|hbf_para_tap_coef_12,pdm input hbf filter coefficient|0xffad4d|

<a id="hbf_para_tap_coef_13"></a>
hbf_para_tap_coef_13 is hbf filter coefficient.<br>
Offset Address: 0x47c, Total Reset Value: 0x0000_6a04

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:24]|RO|RSV|Reserved bit, return 0s when read.|0x00|
|[23:0]|WO|hbf_para_tap_coef_13|hbf_para_tap_coef_13,pdm input hbf filter coefficient|0x006a04|

<a id="hbf_para_tap_coef_14"></a>
hbf_para_tap_coef_14 is hbf filter coefficient.<br>
Offset Address: 0x480, Total Reset Value: 0x00ff_7954

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:24]|RO|RSV|Reserved bit, return 0s when read.|0x00|
|[23:0]|WO|hbf_para_tap_coef_14|hbf_para_tap_coef_14,pdm input hbf filter coefficient|0xff7954|

<a id="hbf_para_tap_coef_15"></a>
hbf_para_tap_coef_15 is hbf filter coefficient.<br>
Offset Address: 0x484, Total Reset Value: 0x0000_a9bb

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:24]|RO|RSV|Reserved bit, return 0s when read.|0x00|
|[23:0]|WO|hbf_para_tap_coef_15|hbf_para_tap_coef_15,pdm input hbf filter coefficient|0x00a9bb|

<a id="hbf_para_tap_coef_16"></a>
hbf_para_tap_coef_16 is hbf filter coefficient.<br>
Offset Address: 0x488, Total Reset Value: 0x00ff_2b83

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:24]|RO|RSV|Reserved bit, return 0s when read.|0x00|
|[23:0]|WO|hbf_para_tap_coef_16|hbf_para_tap_coef_16,pdm input hbf filter coefficient|0xff2b83|

<a id="hbf_para_tap_coef_17"></a>
hbf_para_tap_coef_17 is hbf filter coefficient.<br>
Offset Address: 0x48c, Total Reset Value: 0x0001_089d

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:24]|RO|RSV|Reserved bit, return 0s when read.|0x00|
|[23:0]|WO|hbf_para_tap_coef_17|hbf_para_tap_coef_17,pdm input hbf filter coefficient|0x01089d|

<a id="hbf_para_tap_coef_18"></a>
hbf_para_tap_coef_18 is hbf filter coefficient.<br>
Offset Address: 0x490, Total Reset Value: 0x00fe_b791

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:24]|RO|RSV|Reserved bit, return 0s when read.|0x00|
|[23:0]|WO|hbf_para_tap_coef_18|hbf_para_tap_coef_18,pdm input hbf filter coefficient|0xfeb791|

<a id="hbf_para_tap_coef_19"></a>
hbf_para_tap_coef_19 is hbf filter coefficient.<br>
Offset Address: 0x494, Total Reset Value: 0x0001_9729

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:24]|RO|RSV|Reserved bit, return 0s when read.|0x00|
|[23:0]|WO|hbf_para_tap_coef_19|hbf_para_tap_coef_19,pdm input hbf filter coefficient|0x019729|

<a id="hbf_para_tap_coef_20"></a>
hbf_para_tap_coef_20 is hbf filter coefficient.<br>
Offset Address: 0x498, Total Reset Value: 0x00fe_0641

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:24]|RO|RSV|Reserved bit, return 0s when read.|0x00|
|[23:0]|WO|hbf_para_tap_coef_20|hbf_para_tap_coef_20,pdm input hbf filter coefficient|0xfe0641|

<a id="hbf_para_tap_coef_21"></a>
hbf_para_tap_coef_21 is hbf filter coefficient.<br>
Offset Address: 0x49c, Total Reset Value: 0x0002_7807

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:24]|RO|RSV|Reserved bit, return 0s when read.|0x00|
|[23:0]|WO|hbf_para_tap_coef_21|hbf_para_tap_coef_21,pdm input hbf filter coefficient|0x027807|

<a id="hbf_para_tap_coef_22"></a>
hbf_para_tap_coef_22 is hbf filter coefficient.<br>
Offset Address: 0x4A0, Total Reset Value: 0x00fc_e06b

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:24]|RO|RSV|Reserved bit, return 0s when read.|0x00|
|[23:0]|WO|hbf_para_tap_coef_22|hbf_para_tap_coef_22,pdm input hbf filter coefficient|0xfce06b|

<a id="hbf_para_tap_coef_23"></a>
hbf_para_tap_coef_23 is hbf filter coefficient.<br>
Offset Address: 0x4A4, Total Reset Value: 0x0004_0a20

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:24]|RO|RSV|Reserved bit, return 0s when read.|0x00|
|[23:0]|WO|hbf_para_tap_coef_23|hbf_para_tap_coef_23,pdm input hbf filter coefficient|0x040a20|

<a id="hbf_para_tap_coef_24"></a>
hbf_para_tap_coef_24 is hbf filter coefficient.<br>
Offset Address: 0x4A8, Total Reset Value: 0x00fa_9112

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:24]|RO|RSV|Reserved bit, return 0s when read.|0x00|
|[23:0]|WO|hbf_para_tap_coef_24|hbf_para_tap_coef_24,pdm input hbf filter coefficient|0xfa9112|

<a id="hbf_para_tap_coef_25"></a>
hbf_para_tap_coef_25 is hbf filter coefficient.<br>
Offset Address: 0x4AC, Total Reset Value: 0x0007_de27

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:24]|RO|RSV|Reserved bit, return 0s when read.|0x00|
|[23:0]|WO|hbf_para_tap_coef_25|hbf_para_tap_coef_25,pdm input hbf filter coefficient|0x07de27|

<a id="hbf_para_tap_coef_26"></a>
hbf_para_tap_coef_26 is hbf filter coefficient.<br>
Offset Address: 0x4B0, Total Reset Value: 0x00f2_96cf

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:24]|RO|RSV|Reserved bit, return 0s when read.|0x00|
|[23:0]|WO|hbf_para_tap_coef_26|hbf_para_tap_coef_26,pdm input hbf filter coefficient|0xf296cf|

<a id="hbf_para_tap_coef_27"></a>
hbf_para_tap_coef_27 is hbf filter coefficient.<br>
Offset Address: 0x4B4, Total Reset Value: 0x0028_afcd

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:24]|RO|RSV|Reserved bit, return 0s when read.|0x00|
|[23:0]|WO|hbf_para_tap_coef_27|hbf_para_tap_coef_27,pdm input hbf filter coefficient|0x28afcd|

<a id="hbf_para_tap_coef_28"></a>
hbf_para_tap_coef_28 is hbf filter coefficient.<br>
Offset Address: 0x4B8, Total Reset Value: 0x0040_0000

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:24]|RO|RSV|Reserved bit, return 0s when read.|0x00|
|[23:0]|WO|hbf_para_tap_coef_28|hbf_para_tap_coef_28,pdm input hbf filter coefficient|0x400000|

<a id="pdm_channel_enable"></a>
pdm_channel_enable is to control pdm channel number and pdm data valid clock edge.<br>
Offset Address: 0x4BC, Total Reset Value: 0x0000_0000

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:6]|RO|RSV|Reserved bit, return 0s when read.|0x0000000|
|[5:4]|RW|pdm_pn_sel|2'b10: posedge 2'b11: negedge others: double edge|0x0|
|[3:0]|RW|pdm_chl_num|pdm input channel num, the serial numbers of enabled channels are from small to big.|0x0|

<a id="pdm2pcm_out_data"></a>
pdm2pcm_out_data is pdm out data valid data width 28bits
Offset Address: 0x4C0, Total Reset Value: 0x0000_0000

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:0]|RO|pdm2pcm_out_data|pdm out data valid data width 28bits: [27:24] is channel number, [23:0] is pcm data|0x0000_0000|

<a id="pdm_interrupt"></a>
pdm_interrupt is pdm error interrupt.
Offset Address: 0x4C4, Total Reset Value: 0x0000_0000

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:1]|RO|RSV|Reserved bit, return 0s when read.|0x0000_0000|
|[0]|W0C|pdm_intr|pdm interrupt register, means pdm input fifo is overflow, write 0 to clear. (no interrupt status register)|0x0|

<a id="pdmin_clk_spike"></a>
pdmin_clk_spike is pdm clock debounce configure register.
Offset Address: 0x640, Total Reset Value: 0x_0x0000_0008

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:4]|RO|RSV|Reserved bit, return 0s when read.|0x0000000|
|[3:2]|RW|pdmin_clk_spike_th|debounce window number while using pclk to debounce audio_dev_clk: 0:2 windows 1:3 windows 2:4 windows 3:5 windows |0x2|
|[1:0]|RW|pdmin_clk_spike_cnt|debounce window granularity of pclk cycle while using pclk to debounce audio_dev_clk: 0:1 pclk cycle 1:2 pclk cycle 2:3 pclk cycle 3:4 pclk cycle|0x0|

<a id="pdmin_ch_spike"></a>
pdmin_ch_spike is pdm input data debounce configure register.
Offset Address: 0x644, Total Reset Value: 0x0000_cccc

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:16]|RO|RSV|Reserved bit, return 0s when read.|0x0000|
|[15:14]|RW|pdmin_ch3_spike_th|debounce window number while using pclk to debounce pdm_in3: 0:2 windows 1:3 windows 2:4 windows 3:5 windows|0x3|
|[13:12]|RW|pdmin_ch3_spike_cnt|debounce window granularity of pclk cycle while using pclk to debounce pdm_in3: 0:1 pclk cycle 1:2 pclk cycle 2:3 pclk cycle 3:4 pclk cycle|0x0|
|[11:10]|RW|pdmin_ch2_spike_th|debounce window number while using pclk to debounce pdm_in2: 0:2 windows 1:3 windows 2:4 windows 3:5 windows|0x3|
|[9:8]|RW|pdmin_ch2_spike_cnt|debounce window granularity of pclk cycle while using pclk to debounce pdm_in2: 0:1 pclk cycle 1:2 pclk cycle 2:3 pclk cycle 3:4 pclk cycle|0x0|
|[7:6]|RW|pdmin_ch1_spike_th|debounce window number while using pclk to debounce pdm_in1: 0:2 windows 1:3 windows 2:4 windows 3:5 windows|0x3|
|[5:4]|RW|pdmin_ch1_spike_cnt|debounce window granularity of pclk cycle while using pclk to debounce pdm_in1: 0:1 pclk cycle 1:2 pclk cycle 2:3 pclk cycle 3:4 pclk cycle|0x0|
|[3:2]|RW|pdmin_ch0_spike_th|debounce window number while using pclk to debounce pdm_in0: 0:2 windows 1:3 windows 2:4 windows 3:5 windows|0x3|
|[1:0]|RW|pdmin_ch0_spike_cnt|debounce window granularity of pclk cycle while using pclk to debounce pdm_in0: 0:1 pclk cycle 1:2 pclk cycle 2:3 pclk cycle 3:4 pclk cycle|0x0|

<a id="pdm2pcm_fltr_bypass"></a>
pdm2pcm_fltr_bypass is pdm filters bypass control signal.<br>
Offset Address: 0x448, Total Reset Value: 0x0000_0000

|bits|Access|Name|Description|Reset|
|----|----|------|-----------|-----|
|[31:3]|RO|RSV|Reserved bit, return 0s when read.|0x00000000|
|[2]|RW|cic_dsmpl_fir_bypass|bypass input cic filter|0x0|
|[1]|RW|cic_mp_dsmpl_fir_bypass|bypass input cic compensate filter|0x0|
|[0]|RW|hbf_dsmpl_fir_bypass|bypass input HBF fileter|0x0|

### 11.1.6 Interface Description

The following table shows the audio interface description.<br>
<a id="Table_11-6"></a>Table 11-6 Audio Interface Description

|Module Pin                    | Direction | Pad Name  | IOMUX Setting    | Audio Setting|
|:-:                           | :-:       | :-        | :-               | :-|
|audio_in[0](pdm_in0)          | I/O       | PAD_IO_27 | io_27_sel = 3'h3 | NA|
|audio_in[0](pdm_in0)          | I/O       | PAD_IO_37 | io_37_sel = 3'h2 | audio_in_mode != 2'h2|
|audio_in[1](pdm_in1)          | I/O       | PAD_IO_28 | io_28_sel = 3'h3 | NA|
|audio_in[1](pdm_in1)          | I/O       | PAD_IO_35 | io_35_sel = 3'h2 | audio_in_mode != 2'h2|
|audio_in[2](i2s_sdi1/pdm_in2) | I/O       | PAD_IO_36 | io_36_sel = 3'h2 | NA|
|audio_in[3](i2s_sdi0/pdm_in3) | I/O       | PAD_IO_34 | io_34_sel = 3'h2 | NA|
|audio_out[0](i2s_sdo0)        | I/O       | PAD_IO_35 | io_35_sel = 3'h2 | audio_in_mode = 2'h2|
|audio_out[1](i2s_sdo1)        | I/O       | PAD_IO_37 | io_37_sel = 3'h2 | audio_in_mode = 2'h2|
|audio_clk                     | I/O       | PAD_IO_32 | io_32_sel = 3'h2 | NA|
|i2s_ws_out                    | I/O       | PAD_IO_33 | io_33_sel = 3'h2 | NA|
|pdm_clk                       | I/O       | PAD_IO_26 | io_26_sel = 3'h3 | NA|

### 11.1.7 Application Notes

#### 11.1.7.1 PDM Receiver

1. Set registers according to senario in [Application Description](#Application_Description);
2. Set pdm_out_endian of [PDM_CONTROL_REG_0](#PDM_CONTROL_REG_0), set oversamle rate in [PDM_CONTROL_REG_1](#PDM_CONTROL_REG_1) and [hbf_dsmpl_fir_bypass](#pdm2pcm_fltr_bypass) according to working mode.
3. If work in DMA mode, pdm_fifo_th should be configured according to configuration in peripheral DMA.
4. If coefficient of filters in pdm2pcm_filter need to be changed, [mp_para_tap_coef_0](#mp_para_tap_coef_0)--[mp_para_tap_coef_15](#mp_para_tap_coef_15) and [hbf_para_tap_coef_0](#hbf_para_tap_coef_0)--[hbf_para_tap_coef_28](#hbf_para_tap_coef_28) should be written with dedicated value.
5. If a fine adjustment of capture clock edge related to PDM input data need to be taken, value of pdmin_clk_spike_th in [pdmin_clk_spike](#pdmin_clk_spike) and pdmin_chx_spike_th(x is 0-7 channel number) in [pdmin_ch_spike](#pdmin_ch_spike).
6. Clear pdmin_fifo by asserting pdm_fifo_clr(bit4 of [PDM_CONTROL_REG_0](#PDM_CONTROL_REG_0)), then deassert pdm_fifo_clr.
7. Enable PDM receiver by setting bit2-bit0 of [PDM_CONTROL_REG_0](#PDM_CONTROL_REG_0) to 0x7.

#### 11.1.7.2 I2S Receiver

1. Enable the DW_apb_i2s by setting bit 0 of the DW_apb_i2s Enable Register (IER) to 1.
2. Enable the I2S Receiver block by writing a 1 in bit 0 (RXEN) of the I2S Receiver Block Enable Register (IRER).
3. Enable the I2S Clock Generation block by writing a 1 in bit 0 (CLKEN) of the Clock Enable Register (CER).
4. Read bit 0 (RXDA) of the Interrupt Status Register (ISR). When bit 0 of the goes high, the default trigger has been reached.
5. Read the contents of the Left Receive Buffer Register (LRBR) and Right Receive Buffer Register (RRBR). The bit is dependent on how you have configured (or programmed) the trigger level.
When RX DMA is enabled, the data contents will be read from [RXDMA](#RXDMA) instead of the Left Receive Buffer Register (LRBR) and the Right Receive Buffer Register (RRBR), as defined in step 5 of the previous procedure (receiver, master mode).

#### 11.1.7.3 I2S Transmitter

1. Enable the DW_apb_i2s by setting bit 0 of the DW_apb_i2s Enable Register ([IER](#IER)) to 1.
2. If it works in non-DMA mode, fill the TX-FIFO by writing data to the Left Transmit Holding Register (LTHR) and the Right Transmit Holding Register (RTHR), respectively. Keep writing in this order—left and then right— until the FIFO is filled with data. The DW_apb_i2s starts transmitting stereo data on the first left cycle when the ws signal goes low.
3. Enable the I2S Transmitter block by writing a 1 in bit 0 (TXEN) of the 2S Transmitter Block Enable Register (ITER).
4. If it works in DMA mode, fill the TX-FIFO by writing to the Transmitter Block DMA Register (TXDMA).
5. Enable the I2S Clock Generation block by writing a 1 in bit 0 (CLKEN) of the Clock Enable Register (CER).

#### 11.1.7.4 Disable-enable audio

&#8195; &#8195;Audio can be disable at any stage of process by pdm_en(bit0 of [PDM_CONTROL_REG_0](#PDM_CONTROL_REG_0) 0x0400) or by reset. If reenable audio is needed, reset audio(write 0x1 to bit0 of [AUDIO_RST_CTL](#AUDIO_RST_CTL), and confirm reset done by observing bit31 of [AUDIO_RST_CTL](#AUDIO_RST_CTL) to be set) first to clear datapath(if not reset before), after release reset, initialize and enable audio.

## 11.2 Audio Codec

### 11.2.1 Overview

&#8195; &#8195;Codec is a low power, high resolution, stereo CODEC solution which employs Sigma-Delta noise-shaping technique. The ADC, DAC and power amplifier are integrated to provide total solutions. With 24 bits resolution for DAC and 24 bits resolution for ADC, Codec is suitable for applications in high end consumer digital audio systems, automobile audio, multimedia and digital systems.

### 11.2.2 Block Diagram

&#8195; &#8195;The block diagram of Codec IP is shown in Figure 11-1.The default Codec IP contains 2 DAC channels for stereo playback and 2 ADC channels for stereo recording from microphone.
[Figure 11-2-1](#Figure_11-2-1) CODEC IP Block Diagram
<div align=center>
<a id=Figure_11-2-1></a>

![](./pictures/images/codec_block_diagram.jpg)

</div>

### 11.2.3 FEATURE

- 24 bits DAC with 94dB SNR
- Support 16 to 32Ω headphone output or line output
- Low power: 4mA for stereo playback
- 24 bits ADC with 92dB SNR
- Support differential and single-ended microphone or line input
- Low power: 4mA for stereo recording
- Automatic Level Control (ALC) for smooth audio recording
- TSMC 12nm FFC process
- Small die size:
  - 0.18mm2 for per DAC path
  - 0.19mm2 for per ADC path
  - 0.77mm2(810µm×948µm) for entire stereo application
- Low power: less than 0.05mA for standby
- Support Mono, Stereo, 5.1 and 7.1 HiFi channel performance
- Programmable input and output analog gains
- Digital interpolation and decimation filter integrated
- Sampling rate of 8kHz/12kHz/16kHz/24kHz/32kHz/44.1KHz/48KHz/96KHz/192KHz
- 1.8V supply for analog and 0.8V supply for digital

### 11.2.4 Function Description

&#8195; &#8195;This section describes some function configuration for operation. Meanwhile this section provides some application guide. Please refer to section 8 to obtain the detail information of relevant registers.

#### 11.2.4.1 MICROPHONE INPUT

[Figure 11-2-2](#Figure_11-2-2) MIC Diagram

<div align=center>
<a id=Figure_11-2-2></a>

![](./pictures/images/codec_MIC%20Diagram.jpg)

</div>

&#8195; &#8195;There are two inputs channels named left ADC channel and right ADC channel.In the each channel,there are two inputs which are configured as differential input by the microphone PGA (MICL and MICR).

In the left channel,microphone inputs are MICPL and MICNL.In the right channel,microphone inputs are MICPR and MICRL.

Microphone PGA has a gain range from 0dB to 20dB.

#### 11.2.4.2 ALC

&#8195; &#8195;Automatic Level Control (ALC) function is included to adjust the signal level,which is input into ADC.ALC will measure the signal magnitude and compare it to defined threshold.Then it will adjust the ALC controlled PAG (ALC_L and ALC_R) gain according to the comparison result.

The programmable gain range of ALC controlled PAG is from -18dB to +28.5dB.The tuning step is 1.5dB.

#### 11.2.4.3 DAC OUTPUT

&#8195; &#8195;Codec supports headphone output or line output configurations.The output can drive load through DC-blocking capacitor.In the configuration using DC-blocking capacitor,shown in the following figure,the headphone ground is connected to the real ground.The capacitance and the load resistance determine the lower cut-off frequency.For instance,if 600Ω load and 4.7uF DC-blocking capacitor are used,the lower cut-off frequency is: f = 56.5Hz

The DC-blocking capacitor can be increased to lower the cut-off frequency for better bass response.
[Figure 11-2-3](#Figure_11-2-3) Headphone Output Configuration

<div align=center>
<a id=Figure_11-2-3></a>

![](./pictures/images/Headphone%20Output%20Configuration.jpg)

</div>

The out driver has a gain range from -39dB to +6dB with a tuning step of 1.5dB.

#### 11.2.4.4 MICROPHONE BIAS

&#8195; &#8195;The output of the Microphone bias is used for bias external microphones.The bias voltage can vary from 0.8\*AVDD to 0.975\*AVDD with a step of 0.025*AVDD.

#### 11.2.4.5 FREQUENCY AMPLITUDE RESPONSE

&#8195; &#8195;With high pass filter and low pass filter which can be independently controlled,the overall filter amplitude response will be much better than PCM4 specification.The in-band ripple is within 0.1db and output of band rejection is over 93dB.
[Figure 11-2-4](#Figure_11-2-4) ADC filter performance (<0.1dB ripple achieved)

<div align=center>
<a id=Figure_11-2-4></a>

![](./pictures/images/ADC_filter_performance.jpg)

</div>

[Figure 11-2-5](#Figure_11-2-5) DAC filter performance (<0.1dB ripple achieved)

<div align=center>
<a id=Figure_11-2-5></a>

![](./pictures/images/DAC%20filter%20performance.jpg)

</div>

#### 11.2.4.6 PCB LAYOUT GUIDE

The typical connection of Innosilicon Codec is shown in the following figure.Customer can modify the connection according to the practical application.
[Figure 11-2-6](#Figure_11-2-6) PCB Layout

<div align=center>
<a id=Figure_11-2-6></a>

![](./pictures/images/PCB%20Layout.jpg)

</div>

HPOUTL and HPOUTR are connected to jack through DC-blocking capacitors.

VCM is recommended to be connected to ground through 4.7uF and 0.1uF decoupling capacitor for better noise performance.The capacitor should be placed as close as possible to VCM pin.

MICPL and MICNL,MICPR and MICNR are connected to microphones or lien input through
DC-blocking capacitor.

MICBIAS is used for bias the microphone through a bias resistor.The resistor value should be adjusted according to the microphone type.

AVDD and AVDDRV should be connected to 3.3V supply with 4.7uF and 0.1uF decoupling
capacitor.The decoupling capacitor should be placed as close as possible to AVDD and
AVDDRV pin.

### 11.2.5 Register Description

#### 11.2.5.1 Register Summary

Table 11-1 describes CODEC registers.

**Table 11-1** Summary of CODEC registers (base address: 9140_E000)

| Offset Address | Register | DESCRIPTIONS |
| -------------- | -------- | ------------ |
| 0x0000         | [RST_CFG](#RST_CFG )    | RST configuration register        |
| 0x0004         | [DAC_MUTE_CFG](#DAC_MUTE_CFG )   | DAC MUTE configuration register   |
| 0x0008         | [ADC_I2S_TX_CFG](#ADC_I2S_TX_CFG ) | ADC I2S TX configuration register |
| 0x000C         | [I2S_CFG](#I2S_CFG )        | I2S configuration register        |
| 0x0010         | [DAC_I2S_CFG](#DAC_I2S_CFG )    | DAC I2S configuration register    |
| 0x0014         | [CODEC_0014_CFG](#CODEC_0014_CFG ) |               -                   |
| 0x0018         | [DAC_VOL_CFG](#DAC_VOL_CFG )    | DAC digital gain selection        |
| 0x001C         | [DAC_BIST_SEL](#DAC_BIST_SEL )  | DAC left and right Channel Bist Mode select |
| 0x0020         | [ADCL_VOL_CFG](#ADCL_VOL_CFG )   | Left ADC Digital Volume Control   |
| 0x0024         | [ADCR_VOL_CFG](#ADCR_VOL_CFG )   | Right ADC Digital Volume Control  |
| 0x0028         | [CODEC_0028_CFG](#CODEC_0028_CFG ) |               -                   |
| 0x002C         |     -     |  Reserved Register            |
| 0x0030         |     -     |  Reserved Register            |
| 0x0034         |     -     |  Reserved Register            |
| 0x0038         |     -     |  Reserved Register            |
| 0x003C         |     -     |  Reserved Register            |
| 0x0040         |     -     |  Reserved Register            |
| 0x0044         |     -     |  Reserved Register            |
| 0x0048         |     -     |  Reserved Register            |
| 0x004C         |     -     |  Reserved Register            |
| 0x0050         |     -     |  Reserved Register            |
| 0x0054         |     -     |  Reserved Register            |
| 0x0058         |     -     |  Reserved Register            |
| 0x005C         |     -     |  Reserved Register            |
| 0x0060         |     -     |  Reserved Register            |
| 0x0064         |     -     |  Reserved Register            |
| 0x0068         |     -     |  Reserved Register            |
| 0x006C         |     -     |  Reserved Register            |
| 0x0070         |     -     |  Reserved Register            |
| 0x0074         |     -     |  Reserved Register            |
| 0x0078         |     -     |  Reserved Register            |
| 0x007C         |     -     |  Reserved Register            |
| 0x0080         | [CODEC_0080_CFG](#CODEC_0080_CFG )|      -       |
| 0x0084         | [SEL_VREF](#SEL_VREF )   | The control signal to select current to pre-charge/discharge. |
| 0x0088         | [SEL_IBIAS](#SEL_IBIAS ) | The signal to adjust ADC and DAC bias current Ibias.          |
| 0x008C         | [CODEC_008C_CFG](#CODEC_008C_CFG ) |      -       |
| 0x0090         | [CODEC_0090_CFG](#CODEC_0090_CFG ) |      -       |
| 0x0094         | [CODEC_0094_CFG](#CODEC_0094_CFG ) |      -       |
| 0x0098         | [CODEC_0098_CFG](#CODEC_0098_CFG ) |      -       |
| 0x009C         | [CODEC_009C_CFG](#CODEC_009C_CFG ) |      -       |
| 0x0100         | [CODEC_0100_CFG](#CODEC_0100_CFG ) |      -       |
| 0x0104         | [CODEC_0104_CFG](#CODEC_0104_CFG ) |      -       |
| 0x0108         | [HPOUTL_CFG](#HPOUTL_CFG )     | HPOUTL module configuration register. |
| 0x010C         | [GAIN_HPOUTL_CFG](#GAIN_HPOUTL_CFG )| Select gain of HPOUTL module configuration register. |
| 0x0110         | [CODEC_0110_CFG](#CODEC_0110_CFG ) |      -       |
| 0x0114         | [HPOUTR_CFG](#HPOUTR_CFG )     | HPOUTR module configuration register. |
| 0x0118         | [GAIN_HPOUTR_CFG](#GAIN_HPOUTR_CFG )| Select gain of HPOUTR module configuration register. |
| NOTE: From the 0x011C to 0x0154 is the description of the agc register for the left channel. The right channel has the same registers but different address from 0x0158 to 0x0190. |||
| 0x011C         | [CODEC_011C_CFG](#CODEC_011C_CFG ) |      -        |
| 0x0120         | [Decay_Attack_Time_CFG](#Decay_Attack_Time_CFG ) | Decay and Attack (gain ramp-up) time configuration register. |
| 0x0124         | [CODEC_0124_CFG](#CODEC_0124_CFG ) |      -        |
| 0x0128         | [Left_PGA_CFG](#Left_PGA_CFG )   | Left channel input PGA configuration register. |
| 0x012C         | [CODEC_012C_CFG](#CODEC_012C_CFG ) |      -        |
| 0x0130         | [CODEC_0130](#CODEC_0130 )         |  The low 8 bits of the AGC maximum level. |
| 0x0134         | [CODEC_0134](#CODEC_0134 )         |  The high 8 bits of the AGC maximum level.|
| 0x0138         | [CODEC_0138](#CODEC_0138 )         |  The low 8 bits of the AGC minimum level. |
| 0x013C         | [CODEC_013C](#CODEC_013C )         |  The high 8 bits of the AGC minimum level.|
| 0x0140         | [CODEC_0140](#CODEC_0140 )         |        -      |
| 0x0144         | [CODEC_0144](#CODEC_0144 )         |  Reserved Registers. |
| 0x0148         | [CODEC_0148](#CODEC_0148 )         |  Peak detect value decrease rate. |
| 0x014C         | [CODEC_014C](#CODEC_014C )         | Timeout counter for slow clock when zero cross not occur.|
| 0x0150         | [CODEC_0150](#CODEC_0150 )         | Time delay for noise judge when ALC gain changed. |
| 0x0154         | [CODEC_0154](#CODEC_0154 )         | AGC gain probe signal.|

#### 11.2.5.2 Detail Register Description

**RST_CFG** <a id="RST_CFG"></a><br>
RST_CFG is RESET configuration register.

Offset Address: 0x0000   Total Reset Value: 0x0000_0003

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:8] | -  | reserved | Reserved | - |
| [7]   | RW | BIST_RSTN | Bist module reset.<br>0: Reset <br>1: Work | 0x0 |
| [6:2] | -  | reserved | Reserved | - |
| [1]   | RW | DIGCORE_RSTN | Codec digital core reset. This reset only reset the codec data path. <br>0: Reset <br>1: Work| 0x1 |
| [0]   | RW | SYS_RSTN | Codec system reset. This signal will reset the registers which control all the digital and analog part. <br>0: Reset <br>1: Work| 0x1 |

**DAC_MUTE_CFG** <a id="DAC_MUTE_CFG"></a><br>
DAC_MUTE_CFG is DAC MUTE configuration register.

Offset Address: 0x0004   Total Reset Value: 0x0000_0050

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:8] | -  | reserved | Reserved | - |
| [7]   | RW | DAC_MUTE_EN | DAC digital volume change flow control. <br>0: update immediately <br>1: update step by step to reduce POP | 0x0 |
| [6:4] | RW  | DAC_MUTE_SR [2:0] | The DAC sample rate indication to DAC digital volume change step selection when DAC_MUTE_EN is set to 1. <br>000: 8K <br>001: 16K <br>010: 24K <br>011: 32K <br>100: 44.1K <br>101: 48K <br>110: 88.2K <br>111: 96K | 0x5 |
| [3:0] | -   | reserved | Reserved | - |

**ADC_I2S_TX_CFG** <a id="ADC_I2S_TX_CFG"></a><br>
ADC_I2S_TX_CFG is ADC I2S TX configuration register.

Offset Address: 0x0008   Total Reset Value: 0x0000_0050

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:8] | -  | reserved | Reserved | - |
| [7]   | RW | I2S_TX_LRP | ADC I2S Configuration Register[7].  <br>LRC Polarity <br>0: Normal <br>1: Reversal | 0x0 |
| [6:5] | RW | I2S_TX_WL [1:0] | ADC I2S Configuration Register[6:5]. <br>Valid Word Length in one 1/2Frame <br>11: 32 bits <br>10: 24 bits <br>01: 20 bits <br>00: 16 bits| 0x2 |
| [4:3] | RW | I2S_TX_FMT [1:0] | ADC I2S Configuration Register[4:3]. <br>Mode <br>11: PCM Mode <br>10: I2S Mode <br>01: Left Justified Mode <br>00: Right Justified Mode  <br>Note: Same word length in 1/2frame and valid data is not supported in Right Justified Mode. For example, 32/24 or 24/20 is supported, but 32/32 or 24/24 is not supported. (1/2frame length/valid data length) | 0x2 |
| [2] | - | reserved | Reserved | - |
| [1:0] | RW | I2S_TX_DATSEL [1:0] | I2S adc data select <br>00: left data=left ADC; right data =right ADC <br>01: left data =left ADC; right data = left ADC <br>10: left data = right ADC; right data =right ADC <br>11: left data = right ADC; right data = left ADC | 0x0 |

**I2S_CFG** <a id="I2S_CFG"></a><br>
I2S_CFG is I2S configuration register.

Offset Address: 0x000C   Total Reset Value: 0x0000_000E

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:8] | -  | reserved | Reserved | - |
| [7] | RW | I2S_RX_PIN_MST | DAC I2S Mode Select for IO pin. <br>1: Master mode <br>0: Slave mode | 0x0 |
| [6] | RW | I2S_RX_FUN_MST | DAC I2S Mode Select for inner module. <br>1: Master mode <br>0: Slave mode | 0x0 |
| [5] | RW | I2S_TX_PIN_MST | ADC I2S Mode Select for IO pin. <br>1: Master mode <br>0: Slave mode | 0x0 |
| [4] | RW | I2S_TX_FUN_MST | ADC I2S Mode Select for inner module. <br>1: Master mode <br>0: Slave mode | 0x0 |
| [3:2] | RW | I2S_TX_LEN [1:0] | ADC I2S Configuration Register[11:10]. <br>1/2Frame Word Length <br>11: 32 bits <br>10: 24 bits <br>01: 20 bits <br>00: 16 bits | 0x3 |
| [1]   | RW | I2S_TX_RSTN | ADC I2S Configuration Register[9]. <br>0: Reset <br>1: Work | 0x1 |
| [0] | RW | I2S_TX_BCLKINV | ADC I2S Configuration Register[8]. <br>Bit Clock Polarity <br>0: Normal <br>1: Reversal| 0x0 |

**DAC_I2S_CFG** <a id="DAC_I2S_CFG"></a><br>
DAC_I2S_CFG is DAC I2S configuration register.

Offset Address: 0x0010   Total Reset Value: 0x0000_0050

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:8] | -  | reserved | Reserved | - |
| [7]   | RW | I2S_RX_LRP | DAC I2S Configuration Register[7]. <br>LRC Polarity <br>0: Normal <br>1: Reversal | 0x0 |
| [6:5] | RW | I2S_RX_WL | DAC I2S Configuration Register[6:5]. <br>Valid Word Length in one 1/2Frame <br>11: 32 bits <br>10: 24 bits <br>01: 20 bits <br>00: 16 bits | 0x2 |
| [4:3] | RW | I2S_RX_FMT | DAC I2S Configuration mode <br>11: PCM Mode <br>10: I2S Mode <br>01: Left Justified Mode <br>00: Right Justified Mode <br>Note-1: Same word length in 1/2frame and valid data is not supported in Right Justified Mode. For example, 32/24 or 24/20 is supported, but 32/32 or 24/24 is not supported. (1/2frame length/valid data length) | 0x2 |
| [2]   | RW | I2S_LR_SWAP| DAC Left-Right SWAP <br>0: Normal <br>1: Swap | 0x0 |
| [1:0] | -  | reserved | Reserved | - |

**CODEC_0014_CFG** <a id="CODEC_0014_CFG"></a><br>
Offset Address: 0x0014   Total Reset Value: 0x0000_0002

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:8] | -  | reserved | Reserved | - |
| [7:6]  | - | reserved |  Reserved | - |
| [5:4] | RW | DAC_DEM [1:0] | DAC de-emphasis filter selection. <br>00: No de-emphasis filter work <br>01: 32K sample de-emphasis filter <br>10: 44.1K sample de-emphasis filter <br>11: 48K sample de-emphasis filter | 0x0 |
| [3:2]  | - | reserved |  Reserved | - |
| [1]   | RW | I2S_RX_RSTN| DAC I2S Configuration Register[9]. <br>0: Reset <br>1: Work | 0x1 |
| [0]   | RW | I2S_RX_BCLKINV | DAC I2S Configuration Register[8]. <br>Bit Clock polarity <br>0: Normal <br>1: Reversal | 0x0 |

**DAC_VOL_CFG** <a id="DAC_VOL_CFG"></a><br>
DAC_VOL_CFG is DAC digital gain selection configuration register.

Offset Address: 0x0018   Total Reset Value: 0x0000_00F1

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:8] | -  | reserved | Reserved | - |
| [7:0] | RW | DAC_VOL [7:0] | DAC digital gain selection, every step 0.5dB. <br>11110001: 0dB  <br>11111111: 7dB  <br>11111110: 6.5dB <br>...  <br>00000001: -120dB  <br>00000000: Digital mute | 0xf1 |

**DAC_BIST_SEL** <a id="DAC_BIST_SEL"></a><br>
DAC_BIST_SEL is DAC left and right Channel Bist Mode selection configuration register.

Offset Address: 0x001C   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:8] | -  | reserved | Reserved | - |
| [7:6] | RW | DACR_BIST_SEL [1:0] | DAC Right Channel Bist Mode select. <br>01: Sine Wave to the PCM(bist mode enable and need to set 0x00[7] to 1) <br>Other: Normal Right Channel data to the PCM（normal mode）| 0x0 |
| [5:4] | RW | DACL_BIST_SEL [1:0] | DAC Left Channel Bist Mode select. <br>01: Sine Wave to the PCM(bist mode enable and need to set 0x00[7] to 1) <br>Other: Normal Left Channel data to the PCM（normal mode）|0x0 |
| [3:0]  | - | reserved |  Reserved | - |

**ADCL_VOL_CFG** <a id="ADCL_VOL_CFG"></a><br>
ADCL_VOL_CFG is Left ADC Digital Volume Control configuration register.

Offset Address: 0x0020   Total Reset Value: 0x0000_00C3

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:8] | -  | reserved | Reserved | - |
| [7:0] | RW | ADCL_VOL [7:0] | Left ADC Digital Volume Control. <br>00000000 = Digital Mute <br>00000001 = -97dB <br>00000010 = -96.5dB <br>... 0.5dB steps up to <br>11111111 = +30dB | 0xc3 |

**ADCR_VOL_CFG** <a id="ADCR_VOL_CFG"></a><br>
ADCR_VOL_CFG is Right ADC Digital Volume Control configuration register.

Offset Address: 0x0024   Total Reset Value: 0x0000_00C3

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:8] | -  | reserved | Reserved | - |
| [7:0] | RW | ADCR_VOL [7:0] | Right ADC Digital Volume Control. <br>00000000 = Digital Mute <br>00000001 = -97dB <br>00000010 = -96.5dB <br>... 0.5dB steps up to <br>11111111 = +30dB| 0xc3 |

**CODEC_0028_CFG** <a id="CODEC_0028_CFG"></a><br>
Offset Address: 0x0028   Total Reset Value: 0x0000_0004

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:8] | -  | reserved | Reserved | - |
| [7:6] | - | reserved |  Reserved | - |
| [5] | RW | ALCR_EN | 1'b0: choose the register0x27[4:0] to control the gain of the PGA <br>1'b1: choose the ALCL module to control the gain of the PGA | 0x0 |
| [4] | RW | ALCL_EN | 1'b0: choose the register0x28[4:0] to control the gain of the PGA <br>1'b1: choose the ALCR module to control the gain of the PGA| 0x0 |
| [3] | - | reserved |  Reserved | - |
| [2] | RW | ADC_HPF_DIS | ADC HPF disable control <br>1: Disable HPF <br>0: Enable HPF | 0x1 |
| [1] | RW | ADCR_POL | ADC right channel data polarity invert. <br>1: Right channel data polarity invert <br>0: Right channel data polarity not inverted | 0x0 |
| [0] | RW | ADCL_POL | ADC left channel data polarity invert. <br>1: left channel data polarity invert <br>0: left channel data polarity not inverted | 0x0 |

**Note**: 0x002C~0x007C is Reserved Register.

**CODEC_0080_CFG** <a id="CODEC_0080_CFG"></a><br>
Offset Address: 0x0080   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:8] | -  | reserved | Reserved | - |
| [7] | - | reserved |  Reserved | - |
| [6] | RW | EN_VREF | The enable signal of reference voltage module <br>0: Disable <br>1: Enable | 0x0 |
| [5] | RW | EN_IBIAS_ADC | The enable signal of current source for ADC. <br>0: Disable <br>1: Enable | 0x0 |
| [4] | RW | EN_IBIAS_DAC | The enable signal of current source for DAC. <br>0: Disable <br>1: Enable | 0x0 |
| [3] | RW | EN_MICBIAS | The enable signal of MIC bias voltage (MICBIAS) buffer <br>0: Stop Working <br>1: Work |0x0 |
| [2:0] | RW | GAIN_MICBIAS | The level range control signal of MIC bias voltage (MICBIAS) <br>000: 1.6\*VREF <br>111: 1.95\*VREF <br>Step: 0.05\*VREF <br>VREF = AVDD/2 | 0x0 |

**SEL_VREF** <a id="SEL_VREF"></a><br>
SEL_VREF is the control register to select current to pre-charge/discharge.

Offset Address: 0x0084   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:8] | -  | reserved | Reserved | - |
| [7] | RW | SEL_VREF[7] | 0: Choose the Current 128\*I0 <br> 1: Don't choose the current 128\*I0 | 0x0 |
| [6] | RW | SEL_VREF[6] | 0: Choose the Current 64\*I0 <br> 1: Don't choose the current 64\*I0 | 0x0 |
| [5] | RW | SEL_VREF[5] | 0: Choose the Current 32\*I0 <br> 1: Don't choose the current 32\*I0 | 0x0 |
| [4] | RW | SEL_VREF[4] | 0: Choose the Current 16\*I0 <br> 1: Don't choose the current 16\*I0 | 0x0 |
| [3] | RW | SEL_VREF[3] | 0: Choose the Current 8\*I0 <br> 1: Don't choose the current 8\*I0 | 0x0 |
| [2] | RW | SEL_VREF[2] | 0: Choose the Current 4\*I0 <br> 1: Don't choose the current 4\*I0 | 0x0 |
| [1] | RW | SEL_VREF[1] | 0: Choose the Current 2\*I0 <br> 1: Don't choose the current 2\*I0 | 0x0 |
| [0] | RW | SEL_VREF[0] | 0: Choose the Current I0 <br> 1: Don't choose the current I0 | 0x0 |

**SEL_IBIAS** <a id="SEL_IBIAS"></a><br>
SEL_IBIAS is the control register to adjust ADC and DAC bias current Ibias.

Offset Address: 0x0088   Total Reset Value: 0x0000_0077

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:8] | -  | reserved | Reserved | - |
| [7:4] | RW | SEL_IBIAS_ADC | The signal to adjust ADC bias current Ibias_ADC = I0\*(BIT[3]*8+BIT[2]*4+BIT[1]*2+BIT[0]+1) | 0x7 |
| [3:0] | RW | SEL_IBIAS_DAC | The signal to adjust DAC bias current Ibias_DAC = I0\*(BIT[3]*8+BIT[2]*4+BIT[1]*2+BIT[0]+1) | 0x7 |

**CODEC_008C_CFG** <a id="CODEC_008C_CFG"></a><br>
Offset Address: 0x008C   Total Reset Value: 0x0000_0077

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:8] | -  | reserved | Reserved | - |
| [7] | RW | EN_BUF_ADCL | The enable signal of reference voltage buffer of ADCL. <br>0: Disable <br>1: Enable | 0x0 |
| [6] | RW | EN_MICL | The enable signal of MIC module in the ADCL. <br>0: Disable <br>1: Enable | 0x0 |
| [5] | RW | EN_ALCL | The enable signal of ALCL module <br>0: Stop Working <br>1: Work | 0x0 |
| [4] | RW | EN_CLK_ADCL | The enable signal of CLOCK for ADCL module <br>0: Set to logic “1” <br>1: Work| 0x0 |
| [3] | RW | EN_ADCL | The enable signal of ADC module in the ADCL. <br>0: Disable <br>1: Enable | 0x0 |
| [2] | RW | INITIAL_ADCL | The initial signal of ADC module in the ADCL. <br>0: Initialization <br>1: Work | 0x0 |
| [1] | RW | INITIAL_ALCL | The initial signal of ALC module in the ADCL. <br>0: Initialization <br>1: Work | 0x0 |
| [0] | RW | INITIAL_MICL| The initial signal of MIC module in the ADCL. <br>0: Initialization <br>1: Work | 0x0 |

**CODEC_0090_CFG** <a id="CODEC_0090_CFG"></a><br>
Offset Address: 0x0090   Total Reset Value: 0x0000_000C

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:8] | -  | reserved | Reserved | - |
| [7] | RW | MUTE_MICL | The mute signal of MIC module in the ADCL. <br>0: Mute <br>1: Work | 0x0 |
| [6:5] | RW | GAIN_MICL [1:0] | The gain signal of MIC module in the ADCL. <br>Gain: <br>00: 0dB <br>01: 6dB <br>10: 20dB <br>11: 30dB | 0x0 |
| [4:0] | RW | GAIN_ALCL | The gain control of ALCL module <br>00000: -18dB <br>01100: 0dB <br>11111: 28.5dB <br>Step: 1.5dB | 0x0c |

**CODEC_0094_CFG** <a id="CODEC_0094_CFG"></a><br>
Offset Address: 0x0094   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:8] | -  | reserved | Reserved | - |
| [7:2] | - | reserved |  Reserved | - |
| [1] | RW | EN_ZERODET_ADCL | The enable signal of the ADCL input zero-crossing detection module: <br>0: Stop Working  <br>1: Working | 0x0 |
| [0] | RW | - | Gain_alcl_det0_bp | 0x0 |

**CODEC_0098_CFG** <a id="CODEC_0098_CFG"></a><br>
Offset Address: 0x0098   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:8] | -  | reserved | Reserved | - |
| [7] | RW | EN_BUF_ADCR | The enable signal of reference voltage buffer of ADCR. <br>0: Disable <br>1: Enable | 0x0 |
| [6] | RW | EN_MICR | The enable signal of MIC module in the ADCR. <br>0: Disable <br>1: Enable | 0x0 |
| [5] | RW | EN_ALCR | The enable signal of ALCR module <br>0: Stop Working <br>1: Work | 0x0 |
| [4] | RW | EN_CLK_ADCR | The enable signal of CLOCK for ADCR module <br>0: Set to logic “1” <br>1: Work| 0x0 |
| [3] | RW | EN_ADCR | The enable signal of ADC module in the ADCR. <br>0: Disable <br>1: Enable | 0x0 |
| [2] | RW | INITIAL_ADCR | The initial signal of ADC module in the ADCR. <br>0: Initialization <br>1: Work | 0x0 |
| [1] | RW | INITIAL_ALCR | The initial signal of ALC module in the ADCR. <br>0: Initialization <br>1: Work | 0x0 |
| [0] | RW | INITIAL_MICR| The initial signal of MIC module in the ADCR. <br>0: Initialization <br>1: Work | 0x0 |

**CODEC_009C_CFG** <a id="CODEC_009C_CFG"></a><br>
Offset Address: 0x009C   Total Reset Value: 0x0000_000C

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:8] | -  | reserved | Reserved | - |
| [7] | RW | MUTE_MICR | The mute signal of MIC module in the ADCR. <br>0: Mute <br>1: Work | 0x0 |
| [6:5] | RW | GAIN_MICR [1:0] | The gain signal of MIC module in the ADCR. <br>Gain: <br>00: 0dB <br>01: 6dB <br>10: 20dB <br>11: 30dB | 0x0 |
| [4:0] | RW | GAIN_ALCR | The gain control of ALCR module <br>00000: -18dB <br>01100: 0dB <br>11111: 28.5dB <br>Step: 1.5dB | 0x0c |

**CODEC_0100_CFG** <a id="CODEC_0100_CFG"></a><br>
Offset Address: 0x0100   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:8] | -  | reserved | Reserved | - |
| [7:2] | - | reserved | Reserved | - |
| [1] | RW | EN_ZERODET_ADCR | The enable signal of the ADCR input zero-crossing detection module: <br>0: Stop Working  <br>1: Working | 0x0 |
| [0] | RW | - | Gain_alcr_det0_bp | 0x0 |

**CODEC_0104_CFG** <a id="CODEC_0104_CFG"></a><br>
Offset Address: 0x0104   Total Reset Value: 0x0000_0010

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:8] | -  | reserved | Reserved | - |
| [7] | RW | MUTE_HPOUTL | The mute signal of HPOUTL module <br>0: Mute <br>1: Work | 0x0 |
| [6] | RW | EN_BUF_DACL | The enable signal of reference voltage buffer in the left DAC channel. <br>0: Disable <br>1: Enable | 0x0 |
| [5:4] | RW | POP_CTRL_DACL [1:0] | The control signal of POP sound in the left DAC channel. <br>01: Initialization <br>10: Work | 0x1 |
| [3] | RW | EN_VREF_DACL | The enable signal of reference voltage of DACL module. <br>0: Disable <br>1: Enable | 0x0 |
| [2] | RW | EN_CLK_DACL | The enable signal of CLOCK module for DACL <br>0: Set CLOCK to logic “1” <br>1: Work | 0x0 |
| [1] | RW | EN_DACL | The enable signal of DACL module <br>0: Stop working <br>1: Work | 0x0 |
| [0] | RW | INITIAL_DACL | The Initial signal of DACL module <br>0: Initialization <br>1: Work | 0x0 |

**HPOUTL_CFG** <a id="HPOUTL_CFG"></a><br>
HPOUTL_CFG is the HPOUTL module configuration register.

Offset Address: 0x0108   Total Reset Value: 0x0000_0008

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:8] | -  | reserved | Reserved | - |
| [7:6] | - | reserved |  Reserved | - |
| [5] | RW | EN_HPOUTL | The enable signal of HPOUTL module <br>0: Initialization <br>1: Work | 0x0 |
| [4] | RW | INITIAL_HPOUTL | The initial signal of HPOUTL module <br>0: Disable <br>1: Enable | 0x0 |
| [3:0] | RW | SEL_HPOUTL | The signal to adjust HPOUTL driver strength <br>0001 100% <br>0010 60.1% <br>0011 44.2% <br>0100 35.5% <br>0101 29.7% <br>0110 25.7% <br>0111 22.7% <br>1000 20.4% | 0x8 |

**GAIN_HPOUTL_CFG** <a id="GAIN_HPOUTL_CFG"></a><br>
GAIN_HPOUTL_CFG is the register selecting gain of HPOUTL module.

Offset Address: 0x010C   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:8] | -  | reserved | Reserved | - |
| [7:5] | - | reserved |  Reserved | - |
| [4:0] | RW | GAIN_HPOUTL | The signal to select gain of HPOUTL module: <br>00000: -39dB <br>11010: 6dB <br>11111: 0dB <br>Step: 1.5dB | 0x00 |

**CODEC_0110_CFG** <a id="CODEC_0110_CFG"></a><br>
Offset Address: 0x0110   Total Reset Value: 0x0000_0010

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:8] | -  | reserved | Reserved | - |
| [7] | RW | MUTE_HPOUTR | The mute signal of HPOUTR module <br>0: Mute <br>1: Work | 0x0 |
| [6] | RW | EN_BUF_DACR | The enable signal of reference voltage buffer in the right DAC channel. <br>0: Disable <br>1: Enable | 0x0 |
| [5:4] | RW | POP_CTRL_DACR [1:0] | The control signal of POP sound in the right DAC channel. <br>01: Initialization <br>10: Work | 0x1 |
| [3] | RW | EN_VREF_DACR | The enable signal of reference voltage of DACR module. <br>0: Disable <br>1: Enable | 0x0 |
| [2] | RW | EN_CLK_DACR | The enable signal of CLOCK module for DACR <br>0: Set CLOCK to logic “1” <br>1: Work | 0x0 |
| [1] | RW | EN_DACR | The enable signal of DACR module <br>0: Stop working <br>1: Work | 0x0 |
| [0] | RW | INITIAL_DACR | The Initial signal of DACR module <br>0: Initialization <br>1: Work | 0x0 |

**HPOUTR_CFG** <a id="HPOUTR_CFG"></a><br>
HPOUTR_CFG is the HPOUTR module configuration register.

Offset Address: 0x0114   Total Reset Value: 0x0000_0008

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:8] | -  | reserved | Reserved | - |
| [7:6] | - | reserved |  Reserved | - |
| [5] | RW | EN_HPOUTR | The enable signal of HPOUTR module <br>0: Initialization <br>1: Work | 0x0 |
| [4] | RW | INITIAL_HPOUTR | The initial signal of HPOUTR module <br>0: Disable <br>1: Enable | 0x0 |
| [3:0] | RW | SEL_HPOUTR | The signal to adjust HPOUTR driver strength <br>0001 100% <br>0010 60.1% <br>0011 44.2% <br>0100 35.5% <br>0101 29.7% <br>0110 25.7% <br>0111 22.7% <br>1000 20.4% | 0x8 |

**GAIN_HPOUTR_CFG** <a id="GAIN_HPOUTR_CFG"></a><br>
GAIN_HPOUTR_CFG is the register Selecting gain of HPOUTR module.

Offset Address: 0x0118   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:8] | -  | reserved | Reserved | - |
| [7:5] | - | reserved |  Reserved | - |
| [4:0] | RW | GAIN_HPOUTR | The signal to select gain of HPOUTR module: <br>00000: -39dB <br>11010: 6dB <br>11111: 0dB <br>Step: 1.5dB | 0x00 |

**NOTE**: From the 0x011C to 0x0154 is the description of the agc register for the left channel. The right channel has the same registers but different address from 0x0158 to 0x0190.

**CODEC_011C_CFG** <a id="CODEC_011C_CFG"></a><br>
Offset Address: 0x011C   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:8] | -  | reserved | Reserved | - |
| [7] | - | reserved |  Reserved | - |
| [6] | RW | - | Choose the method to control the gain attack <br>0 : Normal way <br>1 : Jack way | 0x0 |
| [5:4] | RW | - | There are four methods to generate the control signals <br>00: Normal way <br>01: Jack way 1 <br>10: Jack way 2 <br>11: Jack way 3 <br>This register is used to choose the method to generate the control signals according to the actual situation. | 0x0 |
| [3:0] | RW | - | AGC hold time before gain is increased in normal mode. <br>0000: 0ms <br>0001: 2ms <br>0010: 4ms <br>0011: 8ms <br>0100: 16ms <br>0101: 32ms <br>0110: 64ms <br>0111: 128ms <br>1000: 256ms <br>1001: 512ms <br>1010: 1s <br>1011~1111 0ms| 0x0 |

**Decay_Attack_Time_CFG** <a id="Decay_Attack_Time_CFG"></a><br>
Decay_Attack_Time_CFG is the Decay and Attack (gain ramp-up/down) time configuration register.

Offset Address: 0x0120   Total Reset Value: 0x0000_0046

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:8] | -  | reserved | Reserved | - |
| [7:4] | RW | - | In Normal MODE(reg_agc_mode =0),  Decay (gain ramp-up) time: <br>0000: 500us <br>0001: 1ms <br>0010: 2ms <br>0011: 4ms <br>0100: 8ms <br>0101: 16ms <br>0110: 32ms <br>0111: 64ms <br>1000: 128ms <br>1001: 256ms <br>1010: 512ms <br>1011~1111: 512ms <br>In Limter MODE(reg_agc_mode =1),  Decay (gain ramp-up) time: <br>0000: 125us <br>0001: 250us <br>0010: 500us <br>0011: 1ms <br>0100: 2ms <br>0101: 4ms <br>0110: 8ms <br>0111: 16ms <br>1000: 32ms <br>1001: 64ms <br>1010: 128ms <br>1011~1111: 128ms | 0x4 |
| [3:0] | RW | - |  In Normal MODE(reg_agc_mode =0),  Attack  (gain ramp-down) time: <br>0000: 125us <br>0001: 250us <br>0010: 500us <br>0011: 1ms <br>0100: 2ms <br>0101: 4ms <br>0110: 8ms <br>0111: 16ms <br>1000: 32ms <br>1001: 64ms <br>1010: 128ms <br>1011~1111: 125us <br>In Limter MODE(reg_agc_mode =1),  Decay (gain ramp-up) time: <br>0000: 32us <br>0001: 64us <br>0010: 125us <br>0011: 250us <br>0100: 500us <br>0101: 1ms <br>0110: 2ms <br>0111: 4ms <br>1000: 8ms <br>1001: 16ms <br>1010: 32ms <br>1011~1111: 32us| 0x6 |

**CODEC_0124_CFG** <a id="CODEC_0124_CFG"></a><br>
Offset Address: 0x0124   Total Reset Value: 0x0000_0041

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:8] | -  | reserved | Reserved | - |
| [7] | RW | - | Determines the AGC mode of operation: <br>0 = AGC mode(normal mode) <br>1 = Limiter mode | 0x0 |
| [6] | RW | - | AGC users zero cross enable. <br>0 = Disabled <br>1 = Enabled, the AGC gain will update at zero cross enable | 0x1 |
| [5] | RW | - | When in the limiter mode, the low amplitude signal will recovery in two modes: <br>0 = The gain will recovery to the value of the reg_pga_lvol <br>1 = The gain will recovery to the gain at the moment when the mode changes from AGC to Limiter. | 0x0 |
| [4] | RW | - | When the amplitude of the signal is more than 87.5% of the Full scale, use this signal to control the fast decrement: <br>0 = Disabled <br>1 = Enabled | 0x0 |
| [3] | RW | - | AGC noise gate function enable: <br>0 = Disabled <br>1 = Enabled | 0x0 |
| [2:0] | RW | - | AGC noise gate threshold: <br>000: -39dB  <br>001: -45dB  <br>010: -51dB  <br>011: -57dB <br>000: -63dB  <br>001: -69dB  <br>010: -75dB  <br>011: -81dB| 0x1 |

**Left_PGA_CFG** <a id="Left_PGA_CFG"></a><br>
 Left_PGA_CFG is the left channel input PGA configuration register.

Offset Address: 0x0128   Total Reset Value: 0x0000_002C

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:8] | -  | reserved | Reserved | - |
| [7:6] | - | reserved |  Reserved | - |
| [5] | RW | - | Left channel input PGA zero cross enable: <br>0 = Update gain when gain register changes. <br>1 = Update gain on 1st zero cross after gain register write. | 0x1 |
| [4:0] | RW | - | Left channel input PGA gain: <br>0_0000: -18dB  <br>0_0001: -16.5dB <br>...  ...  <br>0_1100: 0dB <br>0_1101: +1.5dB  <br>0_0110: +3dB <br>...  ...  <br>0_1111: 28.5dB| 0x0c |

**CODEC_012C_CFG** <a id="CODEC_012C_CFG"></a><br>
Offset Address: 0x012C   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:8] | -  | reserved | Reserved | - |
| [7:4] | - | reserved |  Reserved | - |
| [3] | RW | - | Slow clock enabled, used for the zero cross timeout. | 0x0 |
| [2:0] | RW | - | Approximate sample rate: <br>000: 96kHz <br>001: 48kHz <br>010: 44.1kHz <br>011: 32kHz <br>100: 24kHz <br>101: 16kHz <br>110: 12kHz <br>111: 8kHz <br>**Note**: According to the sample rate to choose the right configuration.| 0x0 |

**CODEC_0130** <a id="CODEC_0130"></a><br>
 CODEC_0130 is the low 8 bits of the AGC maximum level configuration register.

Offset Address: 0x0130   Total Reset Value: 0x0000_0026

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:8] | -  | reserved | Reserved | - |
| [7:0] | RW | - | The low 8 bits of the AGC maximum level | 0x26 |

**CODEC_0134** <a id="CODEC_0134"></a><br>
 CODEC_0134 is the high 8 bits of the AGC maximum level configuration register.

Offset Address: 0x0134   Total Reset Value: 0x0000_0040

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:8] | -  | reserved | Reserved | - |
| [7:0] | RW | - | The high 8 bits of the AGC maximum level | 0x40 |

**CODEC_0138** <a id="CODEC_0138"></a><br>
 CODEC_0138 is the low 8 bits of the AGC minimum level configuration register.

Offset Address: 0x0138   Total Reset Value: 0x0000_0036

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:8] | -  | reserved | Reserved | - |
| [7:0] | RW | - | The low 8 bits of the AGC minimum level | 0x36 |

**CODEC_013C** <a id="CODEC_013C"></a><br>
 CODEC_013C is the high 8 bits of the AGC minimum level configuration register.

Offset Address: 0x013C   Total Reset Value: 0x0000_0020

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:8] | -  | reserved | Reserved | - |
| [7:0] | RW | - | The high 8 bits of the AGC minimum level | 0x20 |

**CODEC_0140** <a id="CODEC_0140"></a><br>
Offset Address: 0x0140   Total Reset Value: 0x0000_0038

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:8] | -  | reserved | Reserved | - |
| [7] | - | reserved |  Reserved | - |
| [6] | RW | - | AGC function select <br>0: AGC function off <br>1: AGC function enable | 0x0 |
| [5:3] | RW | - | Set maximum gain of PGA  | 0x7 |
| [2:0] | RW | - | Set minimum gain of PGA  | 0x0 |

**CODEC_0144** <a id="CODEC_0144"></a><br>
CODEC_0144 is the reserved Registers.

Offset Address: 0x0144   Total Reset Value: -

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:8] | -  | reserved | Reserved | - |
| [7:0] | - | reserved |  Reserved | - |

**CODEC_0148** <a id="CODEC_0148"></a><br>
CODEC_0148 is the Peak detect value decrease rate Registers.

Offset Address: 0x0148   Total Reset Value: 0x0000_0001

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:8] | -  | reserved | Reserved | - |
| [7:5] | - | reserved |  Reserved | - |
| [4:0] | RW | - | Peak detect value decrease rate | 0x01 |

**CODEC_014C** <a id="CODEC_014C"></a><br>
CODEC_014C is the Timeout counter for slow clock when zero cross not occur.

Offset Address: 0x014C   Total Reset Value: 0x0000_0010

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:8] | -  | reserved | Reserved | - |
| [7:0] | RW | - | Timeout counter for slow clock when zero cross not occur | 0x10 |

**CODEC_0150** <a id="CODEC_0150"></a><br>
CODEC_0150 is Time delay for noise judge when ALC gain changed registers.

Offset Address: 0x0150   Total Reset Value: 0x0000_0002

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:8] | -  | reserved | Reserved | - |
| [7:5] | - | reserved |  Reserved | - |
| [4:0] | RW | - | Time delay for noise judge when ALC gain changed | 0x02 |

**CODEC_0154** <a id="CODEC_0154"></a><br>
CODEC_0154 is the AGC gain probe signal registers.

Offset Address: 0x0154   Total Reset Value: 0x0000_0000

| Bits | Access | Name | Description | Reset |
|------|--------|------|-------------|-------|
| [31:8] | -  | reserved | Reserved | - |
| [7:5] | - | reserved |  Reserved | - |
| [4:0] | RO | - | AGC gain probe signal. <br>Only read register. It shows the current value of the agc gain value of left channel. When the agc function is disabled, this value is 0x0c. | 0x00 |

### 11.2.6 Interface Description

&#8195; &#8195;The following table shows the Audio Codec interface description.<br>

**Table 11-2** Audio Codec interface description

|Module Pin     | Direction                 | Pad Name          |
|:-:            | :-:                       | :-                |
|MICPL          |  I                        | ANA_codec_MICINPL |
|MICNL          |  I                        | ANA_codec_MICINNL |
|MICPR          |  I                        | ANA_codec_MICINPR |
|MICNR          |  I                        | ANA_codec_MICINNR |
|HPOUTL         |  O                        | ANA_codec_HPOUTL  |
|HPOUTR         |  O                        | ANA_codec_HPOUTR  |
|MICBIAS        |  O                        | ANA_codec_MICBIAS |
|VCM            |  O                        | ANA_codec_VCM     |

### 11.2.7 Application Notes

&#8195; &#8195;This chapter will give some reference register configurations about how to power up/off CODEC, make the codec in the standby state and how to control the DAC, ADC, AGC and Inner-Bist Wave to integrate the CODEC with you environment.

Note: The every configuration step is better to keep more than 10ms.

#### 11.2.7.1 POWER UP

&#8195; &#8195;This section will give the suggest configuration steps to power up the CODEC.

step 0: Supply the power of the digital part and reset the audio codec.

step 1: Configure the register [CODEC_0104_CFG](#CODEC_0104_CFG) bit[5:4] to 2'b01, to setup the output dc voltage of DAC left channel. Configure the register [CODEC_0110_CFG](#CODEC_0110_CFG) bit[5:4] to 2'b01, to setup the output dc voltage of DAC right channel.

step 2: Configure the register [SEL_VREF](#SEL_VREF) bit[7:0] to 8'b0000_0001.

step 3: Supply the power of the analog part.

step 4: Configure the register [CODEC_0110_CFG](#CODEC_0110_CFG) bit[6] to 1 to setup reference voltage.

step 5: Change the register [SEL_VREF](#SEL_VREF) bit[7:0] from the 8'b0000_0001 to 8'b1111_1111 step by step or configure the [SEL_VREF](#SEL_VREF) bit[7:0] to 7'b1111_1111 directly. The suggestion slot time of the step is 20ms.

step 6: Wait until the voltage of VCM keeps stable at the AVDD/2.

step 7: Configure the register [SEL_VREF](#SEL_VREF) bit[7:0] to the appropriate value(except 8'b0000_0000) for reducing power.

#### 11.2.7.2 POWER OFF

This section will give the suggest configuration steps to power off the CODEC.

step 0: Keep the power on and disable the DAC and ADC path according to the description of section 11.2.7.4 and 11.2.7.6.

step 1: Configure the register [SEL_VREF](#SEL_VREF) bit[7:0] to 8'b0000_0001.

step 2: Configure the register [CODEC_0110_CFG](#CODEC_0110_CFG) bit[6] to 1'b0 to disable reference voltage.

step 3: Change the register [SEL_VREF](#SEL_VREF) bit[7:0] from the 8'b0000_0001 to 8'b111_1111 step by step or configure the [SEL_VREF](#SEL_VREF) bit[7:0] to 8'b111_1111 directly. The suggestion slot time of the step is 20ms.

step 4: Wait until the voltage of VCM keep stable at AGND.

step 5: Power off the analog power supply.

step 6: Power off the digital power supply.

#### 11.2.7.3 ENABLE ADC

This section will give the suggest configuration steps to enable ADC.

step 0: Power up the CODEC according to the section 11.2.7.1.

step 1: Configure the register [CODEC_0090_CFG](#CODEC_0090_CFG) bit[7] to 1, to end the mute station of the left ADC channel. Configure the register [CODEC_009C_CFG](#CODEC_009C_CFG) bit[7] to 1, to end the mute station of the right ADC channel.

step 2: Configure the register [CODEC_0080_CFG](#CODEC_0080_CFG) bit[5] to 1, to enable the current source of ADC.

step 3:Configure the register CODEC_0080_CFG bit[3] to 1, to enable signal of MIC bias voltage(MICBIAS) buffer.

step 4: Configure the register [CODEC_0090_CFG](#CODEC_0090_CFG) bit[7] to 1, to enable the reference voltage buffer in ADC left channel. Configure the register [CODEC_0098_CFG](#CODEC_0098_CFG) bit[7] to 1, to enable the reference voltage buffer in ADC right channel.

step 5: Configure the register [CODEC_008C_CFG](#CODEC_008C_CFG) bit[6] to 1, to enable the MIC module in ADC left channel.
Configure the register [CODEC_0098_CFG](#CODEC_0098_CFG) bit[6] to 1, to enable the MIC module in ADC right channel.

step 6: Configure the register [CODEC_008C_CFG](#CODEC_008C_CFG) bit[5] to 1, to enable the ALC module in ADC left channel.
Configure the register [CODEC_0098_CFG](#CODEC_0098_CFG) bit[5] to 1, to enable the ALC module in ADC right channel.

step 7: Configure the register [CODEC_008C_CFG](#CODEC_008C_CFG) bit[4] to 1, to enable the clock module in ADC left channel. Configure the register [CODEC_0098_CFG](#CODEC_0098_CFG) bit[4] to 1, to enable the clock module in ADC right channel.

step 8: Configure the register [CODEC_008C_CFG](#CODEC_008C_CFG) bit[3] to 1, to enable the ADC module in ADC left channel.
Configure the register [CODEC_0098_CFG](#CODEC_0098_CFG) bit[3] to 1, to enable the ADC module in ADC right channel.

step 9: Configure the register [CODEC_008C_CFG](#CODEC_008C_CFG) bit[2] to 1, to end the initialization of the ADCL module. Configure the register [CODEC_0098_CFG](#CODEC_0098_CFG) bit[2] to 1, to end the initialization of the ADCR module.

step 10: Configure the register [CODEC_008C_CFG](#CODEC_008C_CFG) bit[1] to 1, to end the initialization of the left ALC module. Configure the register [CODEC_0098_CFG](#CODEC_0098_CFG) bit[1] to 1, to end the initialization of the right ALC module.

step 11: Configure the register [CODEC_008C_CFG](#CODEC_008C_CFG) bit[0] to 1, to end the initialization of the left MIC module. Configure the register [CODEC_0098_CFG](#CODEC_0098_CFG) bit[0] to 1, to end the initialization of the right MIC module.

step 12: Configure the register [CODEC_0090_CFG](#CODEC_0090_CFG) bit[7] to 1, to end the mute station of the ADC left channel. Configure the register [CODEC_009C_CFG](#CODEC_009C_CFG) bit[7] to 1, to end the mute station of the ADC right channel.

step 13: Configure the register [CODEC_0090_CFG](#CODEC_0090_CFG) bit[6:5], to select the gain of the left MIC module.
Configure the register [CODEC_009C_CFG](#CODEC_009C_CFG) bit[6:5], to select the gain of the right MIC module.

step 14: Configure the register [CODEC_0094_CFG](#CODEC_0094_CFG) bit[4:0], to select the gain of the left ALC module.
Configure the register [CODEC_0100_CFG](#CODEC_0100_CFG) bit[4:0], to select the gain of the right ALC module.

step 15: Configure the register [CODEC_0094_CFG](#CODEC_0094_CFG) bit[1] to 1, to enable the zerocrossing detection function in ADC left channel. Configure the register [CODEC_0100_CFG](#CODEC_0100_CFG) bit[1] to 1, to enable the zerocrossing detection function in ADC right channel.

step 16: Begin recording.

#### 11.2.7.4 DISABLE ADC

This section will give the suggestion configuration steps to disable the ADC channel.

step 0: Keep ADC channel work and stop recording.

step 1: Configure the register [CODEC_0094_CFG](#CODEC_0094_CFG) bit[1] to 0, to disable the zerocrossing detection function in ADC left channel. Configure the register [CODEC_0100_CFG](#CODEC_0100_CFG) bit[1] to 0, to disable the zerocrossing detection function in ADC right channel

step 2: Configure the register [CODEC_008C_CFG](#CODEC_008C_CFG) bit[3] to 0, to disable the ADC module in ADC left channel.
Configure the register [CODEC_0098_CFG](#CODEC_0098_CFG) bit[3] to 0, to disable the ADC module in ADC right channel.

step 3: Configure the register [CODEC_008C_CFG](#CODEC_008C_CFG) bit[4] to 0, to disable the clock module in ADC left channel. Configure the register [CODEC_0098_CFG](#CODEC_0098_CFG) bit[4] to 0, to disable the clock module in ADC right channel.

step 4: Configure the register [CODEC_008C_CFG](#CODEC_008C_CFG) bit[5] to 0, to disable the ALC module in ADC left channel.
Configure the register [CODEC_0098_CFG](#CODEC_0098_CFG) bit[5] to 0, to disable the ALC module in ADC right channel.

step 5: Configure the register [CODEC_008C_CFG](#CODEC_008C_CFG) bit[6] to 0, to disable the MIC module in ADC left channel.
Configure the register [CODEC_0098_CFG](#CODEC_0098_CFG) bit[6] to 0, to disable the MIC module in ADC right channel.

step 6: Configure the register [CODEC_008C_CFG](#CODEC_008C_CFG) bit[7] to 0, to disable the reference voltage buffer in ADC left channel. Configure the register [CODEC_0098_CFG](#CODEC_0098_CFG) bit[7] to 0, to disable the reference voltage buffer in ADC right channel.

step 7: Configure the register [CODEC_0080_CFG](#CODEC_0080_CFG) bit[5] to 0, to disable the current source of ADC.

step 8: Configure the register [CODEC_008C_CFG](#CODEC_008C_CFG) bit[2] to 0, to begin the initialization of the ADCL module. Configure the register [CODEC_0098_CFG](#CODEC_0098_CFG) bit[2] to 0, to begin the initialization of the ADCR module.

step 9: Configure the register [CODEC_008C_CFG](#CODEC_008C_CFG) bit[1] to 0, to begin the initialization of the left ALC module. Configure the register [CODEC_0098_CFG](#CODEC_0098_CFG) bit[1] to 0, to begin the initialization of the right ALC module.

step 10: Configure the register [CODEC_008C_CFG](#CODEC_008C_CFG) bit[4] to 0, to disable the clock module in ADC left channel. Configure the register [CODEC_0098_CFG](#CODEC_0098_CFG) bit[4] to 0, to disable the clock module in ADC right channel.

step 11: Configure the register [CODEC_008C_CFG](#CODEC_008C_CFG) bit[0] to 0, to begin the initialization of the left MIC module. Configure the register [0] to 0, to begin the initialization of the right MIC module.

#### 11.2.7.5 ENABLE DAC

This section will give the suggest configuration steps to enable DAC.

step 0: Power up the CODEC according to the section 11.2.7.1 and input the mute signal.

step 1: Configure the register [CODEC_0080_CFG](#CODEC_0080_CFG) bit[4] to 1, to enable the current source of DAC.

step 2: Configure the register [CODEC_0104_CFG](#CODEC_0104_CFG) bit[6] to 1, to enable the reference voltage buffer of the DAC left channel. Configure the register [CODEC_0110_CFG](#CODEC_0110_CFG) bit[6] to 1, to enable the reference voltage buffer of the DAC right channel.

step 3: Configure the register [CODEC_0104_CFG](#CODEC_0104_CFG) bit[5:4] to 2'b10, to enable POP sound in the DAC left channel. Configure the register [CODEC_0110_CFG](#CODEC_0110_CFG) bit[5:4] to 2'b10, to enable POP sound in the DAC right channel.

step 4: Configure the register [HPOUTL_CFG](#HPOUTL_CFG) bit[5] to 1, to enable the HPDRV module in the DAC left channel. Configure the register [HPOUTR_CFG](#HPOUTR_CFG) bit[5] to 1, to enable the HPDRV module in the DAC right channel.

step 5: Configure the register [HPOUTL_CFG](#HPOUTL_CFG) bit[4] to 1, to end the initialization of the HPDRV module in the DAC left channel. Configure the register [HPOUTR_CFG](#HPOUTR_CFG) bit[4] to 1, to end the initialization of the HPDRV module in the DAC right channel.

step 6: Configure the register [CODEC_0104_CFG](#CODEC_0104_CFG) bit[3] to 1, to enable the reference voltage of DACL module. Configure the register [CODEC_0110_CFG](#CODEC_0110_CFG) bit[3] to 1, to enable the reference voltage of DACR module.

step 7: Configure the register [CODEC_0104_CFG](#CODEC_0104_CFG) bit[2] to 1, to enable the clock module of DACL module.
Configure the register [CODEC_0110_CFG](#CODEC_0110_CFG) bit[2] to 1, to enable the clock module of DACR module.

step 8: Configure the register [CODEC_0104_CFG](#CODEC_0104_CFG) bit[1] to 1, to enable the DACL module. Configure the register [CODEC_0110_CFG](#CODEC_0110_CFG) bit[1] to 1, to enable the DACR module.

step 9: Configure the register [CODEC_0104_CFG](#CODEC_0104_CFG) bit[0] to 1, to end the initialization of the DACL module. Configure the register [CODEC_0110_CFG](#CODEC_0110_CFG) bit[0] to 1, to end the initialization of the DACR module.

step 10: Configure the register [CODEC_0104_CFG](#CODEC_0104_CFG) bit[7] to 1, to end the mute station of the HPDRV module in the DAC left channel. Configure the register [CODEC_0110_CFG](#CODEC_0110_CFG) bit[7] to 1, to end the mute station of the HPDRV module in the DAC right channel.

step 11: Configure the register [GAIN_HPOUTL_CFG](#GAIN_HPOUTL_CFG) bit[4:0], to select the gain of HPDRV module in the DAC left channel. Configure the register [GAIN_HPOUTR_CFG](#GAIN_HPOUTR_CFG) bit[4:0], to select the gain of HPDRV module in the DAC right channel.

step 12: Play the music.

#### 11.2.7.6 DISABLE DAC

This section will give the suggestion configuration steps to disable the ADC channel.

step 0: Keep the DAC channel work and input the mute signal.

step 1: Configure the register [GAIN_HPOUTL_CFG](#GAIN_HPOUTL_CFG) bit[4:0] to 5'b0_0000, to select the gain of the HPDRV in the DAC left channel. Configure the register GAIN_HPOUTR_CFG bit[4:0] to 5'b0_0000, to select the gain of the HPDRV in the DAC right channel.

step 2: Configure the register [CODEC_0104_CFG](#CODEC_0104_CFG) bit[7] to 0, to mute the HPDRV module in the DAC left channel. Configure the register [CODEC_0110_CFG](#CODEC_0110_CFG) bit[7] to 0, to mute the HPDRV module in the DAC right channel.

step 3: Configure the register [HPOUTL_CFG](#HPOUTL_CFG) bit[4] to 0, to begin the initialization of the HPDRV module in the DAC left channel. Configure the register [HPOUTR_CFG](#HPOUTR_CFG) bit[4] to 0, to begin the initialization of the HPDRV module in the DAC right channel.

step 4: Configure the register [HPOUTL_CFG](#HPOUTL_CFG) bit[5] to 0, to disable the HPDRV module in the DAC left channel. Configure the register [HPOUTR_CFG](#HPOUTR_CFG) bit[5] to 0, to disable the HPDRV module in the DAC right channel.

step 5: Configure the register [CODEC_0104_CFG](#CODEC_0104_CFG) bit[1] to 0 to disable the DACL module. Configure the register [CODEC_0110_CFG](#CODEC_0110_CFG) bit[1] to 0 to disable the DACR module.

step 6: Configure the register [CODEC_0104_CFG](#CODEC_0104_CFG) bit[2] to 0, to disable the clock module of DACL module.
Configure the register [CODEC_0110_CFG](#CODEC_0110_CFG) bit[2] to 0, to disable the clock module of DACR module.

step 7: Configure the register [CODEC_0104_CFG](#CODEC_0104_CFG) bit[3] to 0, to disable the reference voltage of DACL module. Configure the register [CODEC_0110_CFG](#CODEC_0110_CFG) bit[3] to 0, to disable the reference voltage of DACR module.

step 8: Configure the register [CODEC_0104_CFG](#CODEC_0104_CFG) bit[5:4] to 2'b01 to initialize the POP sound in the DAC left channel. Configure the register [CODEC_0110_CFG](#CODEC_0110_CFG) bit[5:4] to 2'b01 to initialize
the POP sound in the DAC right channel.

step 9: Configure the register [CODEC_0104_CFG](#CODEC_0104_CFG) bit[6] to 0, to disable the reference voltage buffer of the DAC left channel. Configure the register [CODEC_0110_CFG](#CODEC_0110_CFG) bit[6] to 0, to disable the reference voltage buffer of the DAC right channel.

step 10: Configure the register [CODEC_0080_CFG](#CODEC_0080_CFG) bit[4] to 0 to disable the current source of DAC.

step 11: Configure the register [CODEC_0104_CFG](#CODEC_0104_CFG) bit[0] to 0, to initialize the DAC module in the DAC left channel. Configure the register [CODEC_0110_CFG](#CODEC_0110_CFG) bit[0] to 0, to initialize the DAC module in the DAC right channel.

#### 11.2.7.7 ENABLE ALC

&#8195; &#8195;The CODEC has the ALC function which can adjust the amplitude of the input analog signal automatically. You can use the register to enable or disable this function. We will give you some application reference about how to use this function.

The register's address which related to the ALCL function arrange from 0x011C to 0x0130.

The register's address which related to the ALCR function arrange from 0x0158 to 0x0170.

The steps which can enable the ALC function list below.

Step1: Set the Max level and Min level of the ALC need to control.

The register 0x114 and 0x118 control the max level of the ALC.

max_level = {reg0x118, reg0x114};

The relationship between the max_level and the signal amplitude (dB) is equal to:

amplitude (dB) = 20log(max_level/16'h7fff), 16'7fff means the full scale amplitude.

The register 0x11C and 0x120 control the min level of the ALC.

min_level = {reg0x120, reg0x11C};

The relationship between the min_level and the signal amplitude (dB) is equal to:

amplitude(dB) = 20log(min_level/16'h7fff), 16'7fff means the full scale amplitude.

Step2: According to the sample rate to choose the configuration, related to the register 0x110[2:0].

Note: Before we enable the ALC function, we should accord to the sample rate to choose the right configuration.

Step3: Enable the ALC module.

Set the reg0x124[6] to 1 to enable the ALC module.

Step4: Choose the ALC module to control the gain of the PGA.

Set the reg0x28[4] to 1 to choose the ALCL module to control the gain of the left channel PGA, Set the reg0x28[5] to 1 to choose the ALCL module to control the gain of the right channel PGA.

Step5: Observe the current ALC output gain, related to the register 0x138[4:0].

#### 11.2.7.8 DISABLE ALC

&#8195; &#8195;If we want to disable the ALC function, please reference the following steps.

Step1: Disable the ALC module.

Set the reg0x124[6] to 0 to disable the ALC module, then the ALC output gain will keep to the last value.

Step2: Choose to use the register to control the gain of the PGA.

Set the reg0x28[5] to 0 to choose to use the register to control the gain of the PGA, then we can use the register 0x9C.

The ALC has two modes to control the gain of the PGA. If we use the register 0x49 to enable the automatically adjustment function of the ALC, the gain of the PGA will change automatically according to the amplitude of the input signal. If we don't use this function, we can use the register 0x10C to change the gain of the PGA manual. The prerequisite of these two modes is that we use the register 0x28 to choose to use the ALC module to control the gain of the PGA.
