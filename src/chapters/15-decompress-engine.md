# 15 Decompress Engine

## 15.1 Overview

&#8195; &#8195;Decompression accelerator is mainly used to implement hardware GZIP decompression function.
 Key features:

- Support GZIP file format version 4.3
- Support DEFLATE compressed file version 1.3
- The maximum dictionary size is 32KB
- Support the minimum word matching length of 3Byte and the maximum word matching length of 258Byte
- Only dynamic huffman compression mode is supported
- Support data stream CRC32 verification
- Support hardware to automatically generate dynamic huffman tree
- The APB3 register interface is used to configure the startup decompression accelerator
- Request the DMA controller to transfer large blocks through hardware, and request to transfer 32Kbyte at most once
- Minimum decompression bandwidth 400MB/s

## 15.2 Block Diagram

[Figure 15-2-1](#Figure_15-2-1)  block diagram
<a id=Figure_15-2-1></a>

![](./pictures/others/decomp.png)

## 15.3 Programming Guideline

- Configure the decompression work enable. The maximum bit of the offset address 0x4 is 1
- Configure the linked list of DMA controller channel 0 and channel 1.
Where channel 0 is written from DDR to decompressed SRAM, and the source address is the address of the stored compressed file The target address is the base address of the decompressed SRAM, the length is the length of the compressed file, and the mode is configured as the hardware request mode. Channel 1 is set to read the DDR from the unzipped SRAM. The source address is the unzipped SRAM address, the target address is the base address stored in the DDR after decompression, and the length is the unzipped length in the packet header.
- Start the DMA controller and wait for the decompression module hardware request.
- Configure the dma of the decompression controller_out_Size (data length after decompression), dma_in_Size (the data length before decompression (this length needs to be 0x80000000)), and then configure the decompression start.
- At this time, the DMA controller and decompression start to shake hands until decompression and DMA are completed. Finally, it is necessary to see the completion interrupt of channel 1. When all the linked lists of channel 1 are completed, decompression is completed.

## 15.4 register summary

| Offset Adress | Register | Description|
| - | - | - |
|0x0  | [DECOMP_START](#DECOMP_START) | start decompression controller|
|0x4  | [GZIP_SRC_SIZE](#GZIP_SRC_SIZE) | source data length register|
|0x8  | [GZIP_OUT_SIZE](#GZIP_OUT_SIZE) | output data length register|
|0xc  | [DECOMP_STAT](#DECOMP_STAT) | decompress status register|

## 15.5 Register Description

**DECOMP_START** <a id=DECOMP_START></a>
DECOMP_START is a register used to start decompression controller<br>
Offset Address : 0x0 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|1 |backpress |0x1 |RW |0x1: When the input buffer is not ready, back pressure the axi bus.|
|0 |decomp_start |0x0 |WO |0x1: Start decompression controller.|

**GZIP_SRC_SIZE** <a id=GZIP_SRC_SIZE></a>
GZIP_SRC_SIZE is a decompress source data length register<br>
Offset Address : 0x4 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31 |decomp_ctrl_en |0x0 |RW |0x1: Decompression controller enable.|
|30:0 |dma_in_size |0x0 |RW |Decompress the input data length of the controller|

**GZIP_OUT_SIZE** <a id=GZIP_OUT_SIZE></a>
GZIP_OUT_SIZE is a decompress output data length register<br>
Offset Address : 0x8 Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|31:0 |dma_out_size |0x0 |RW |Decompress the output data length of the controller|

**DECOMP_STAT** <a id=DECOMP_STAT></a>
DECOMP_STAT is a decompress status register <br>
Offset Address : 0xc Total Reset Value: 0x0<br>

|bits |Name |Reset   |Access   |Descriptions|
|-----|-----|--------|---------|------------|
|10 |crc_ok |0x0 |RO |Crc status flag|
|3:0 |gzip_state |0x0 |RO |gzip  State machine value.|
