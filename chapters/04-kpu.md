# 4 KPU

## 4.1 Overview

&#8195; &#8195;Based on the structure of neural network, KPU is a special acceleration engine for deep learning. Supports various basic operators of neural networks, which can be used in scenarios such as object detection, image classification, and liveness detection. Figure 4-1 shows the location of the KPU in the system.

[Figure 4-1-1](#Figure_4-1-1) The location of the KPU in the system
<a id=Figure_4-1-1></a>

![](./pictures/others/KPU.png)

## 4.2 Function Description

- Support weight decompression (compression is done offline by compiler)
- ​Support convolution operator data precision INT8/INT16
- Support some non-convolutional operators to support fp16
- Support ordinary convolution (sliding window maximum width 8, unlimited height)
- Support group convolution, dw convolution
- Support dilation convolution, deconvolution
- Support matrix multiplication
- Support FC
- Support MatMul
- Support Shuffle_channel
- Support pooling (max, min, avg, add operations)
- Support LSTM, GRU
- Support Transpose
- Support Momoryset/Memorycopy
- Support Upsample
- Support Map/Broadcast
- Support REDUCE (max, min, add, sub, mult operations)
- Support batch normalization (BN)
- Support ReLU, ReLU6, LeakyReLU, PReLU, Swish/HardSwish, Mish, sigmoid
- Support Concat
- Support stride slice
- Support slice padding
- Support Reshape, Convert
- Support Cast
- Support Quant/Dequant
- Support SpaceToBatch/BatchToSpace
- Support Permute

**NOTE**
    - Note1: Other operators such as element-wise, softmax, and Gather are calculated by CPU software and can be accelerated by SIMD.
    - Note2: Crop, resize, and padding can be completed by the AI-2D acceleration engine.
