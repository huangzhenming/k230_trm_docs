# 9 ISP

## 9.1 overview

&#8195; &#8195; The image signal processor (ISP) module supports standard sensor image data processing. The ISP module provides basic functions such as automatic white balance, automatic exposure, demosaic, defect pixel correction, and lens shading correction as well as advanced functions such as wide dynamic range, Multi-exposure HDR, and denoising.

## 9.2 Block diagram

[Figure 9-1-1](#Figure_9-1-1) isp core block diagram
<a id=Figure_9-1-1></a>

![](./pictures/picture/isp/ISP.jpeg)

## 9.3 Function description

### 9.3.1 Features

- Test Pattern Generator (TPG)
- Black level Compensation
- Sensor Linear Correction
- Defect Pixel Cluster Correction (DPCC)
- Green Equalization
- Lens Shade Correction (De-Vignetting)
- Digital Gain
- 2-Stage Adaptive Noise Filter (Noise reduction, Sharpness, Blurring)
- Enhanced Color Interpolation (Bayer De-mosaic filter)
- Chromatic Aberration Correction (CAC)
- Color Correction (Xtalk) Matrix (CCM)
- Color Space Conversion (CSC)
- Programmable gamma correction for sensor adaptation and display correction
- Auto Focus measurement (AF)
- Auto White Balance measurement (AWB)
- Auto Exposure measurement (AE)
- Histogram Calculation
- Anti-flicker
- Cropping of the output picture (to crop interpolation artifacts), also used for windowing
- Color Processing: Contrast, Saturation, Brightness, Hue (CPROC)
- Sharpen/Blur Filter
- Flash light control
- Mechanical shutter control
- Image size: horizontal size multiple of 8 and vertical size multiple of 4
- WDR in single wide dynamic frame
- Multi-exposure HDR (Native/Built-in HDR interface, 12~16-bit HDR input). The performance is up to 2960x1666@60fps for DOL2 and 1920x1080@90fps for DOL3 HDR.
- CPD, compand function to support native HDR sensor which performs HDR merging in sensor
- Variable sensor interface for RGB-Bayer Sensors, DOL or stagger HDR sensors
- 20-bit HDR Processing, includes multi exposure stitching and local tone mapping
- Advanced 2DNR spatial noise reduction
- Advanced 3DNR: spatial and temporal noise reduction
- Enhanced Chroma Noise Reduction (CNR)
- Video Stabilization (VSM)
- Multi-Context Management to support three sensors within a single ISP Core (MCM)
- Tile mechanism for 4K resolution
- Configurable 10/12-bit YUV output
- RGB-IR 4x4 pattern

### 9.3.2 module functions

#### 9.3.2.1 Test Pattern Generator

Internal TPG to facilitate the ISP test

- 3x3 color blocks
- Color bar
- Grey bar
- Highlighted Grid
- Random data

#### 9.3.2.2 Bad Pixel Replacement

- State-of-the-art edge-sensitive on-the-fly algorithm
- Additional table based mode
- Uses surrounding neigbours for replacement
- Detection of hot, dead and floating pixels
- Repair of defect pixel clusters
- On-the-fly algorithm for support of ultra low cost sensors

#### 9.3.2.3 Lens Shade Compensation

- Lens shade compensation Block
  - Processing module for 2-D piece-wise bi-linear gain adjustment
  - Optimum compensation parameter set is determined once for each sensor module using VeriSilicon calibration tool
- Adaptive Lens Shade Compensation (SW)
  - Illuminant-adaptively
- Gain-adaptive
  - Compensating for color shading and vignetting
  - Vignetting compensation flows more control on noise in lowlight conditions when analog sensor gain is high

#### 9.3.2.4 De-noising for Low Light Image Capturing

- Applications
  - Efficient reduction of noise for image capturing below 10 lux
  - Digital image stabilization (DIS) by increasing digital gain for shorter shutter speed
- Features
  - Automatic noise detection and selection of filter settings
  - State-of-the-art edge preserving filtering scheme

#### 9.3.2.5 Bayer De-mosaicing and Filtering

- Generate RGB pixel from Bayer pattern RGB data from camera by interpolation
  - Adaptive filter on 5x5 pixel matrix
  - Edge sensitive to prevent artifacts on edges
- Denoising / Sharpening / Blurring Function
  - Denoising with edge preserving filtering
  - Programmable blurring and sharpening filter

#### 9.3.2.6 Chromatic Aberration

- Low-cost lens show visible chromatic aberration
  - Visible color fringes at black / white edges
  - Error increases with distance to image center
- Chromatic aberration correction (CAC) significantly reduces the visible artefacts
- Benefit:Good image quality even with low cost lens

#### 9.3.2.7 Auto Exposure (AE) Control

- AE measurement functions
  - 5x5 matrix measurement and histogram measurement
- AEC Features
  - Scene evaluation for front light / backlight detection
  - Flicker correction for 50/60 Hz environments
  - Support of manual exposure compensation

#### 9.3.2.8 Autowhite Balancing (AWB)

- Measurement of white point of image
- Estimation of a mixture of illuminant sources
- Model-based calculation of probability for the used light source
- Automatic computation of an optimal color profile (aCC)
- Automatic computation of optimal cross-talk removal function (aLSC)
- Fast convergence speed and intelligent temporal damping behavior
- User selectable color profiles (e.g. sunny, cloudy, tungsten, fluorescent, etc.)

#### 9.3.2.9 Autofocus (AF)

- Autofocus Measurement Hardware
  - Focus measurement block
  - 3 measurement windows
- System Control Software
  - Analysis of HW measurements
  - Optimization of image sharpness
- Control of lens system

#### 9.3.2.10 Wide Dynamic Range Processing

- Capturing of high contrast scenes usually leads to
  - Highlight clipping or
  - Lowlight clipping
- Wide dynamic range processing prevents loss of detail
  - Automatic checking for image details in dark and bright areas
  - Scene dependent sensitivity adaptation
  - Improvement of color reproduction

#### 9.3.2.11 Color Processing Features

The following features are provided by the color processing (CPROC) sub module:

- Color depth: 10 bits for each color component
- Operates on 4:2:2 YCbCr format
- Full range and ITU-R BT.601 range are independently programmable for input and output. (Gain adjustment must be done with contrast and saturation settings)
- Contrast adjustment in the range [0..1.992x] (256 steps)
- Brightness adjustment in the range [-512..+508] (256 steps)
- Saturation adjustment in the range [0..1.992x] (256 steps)
- Hue adjustment in the range [-90..+87.788] degrees (256 steps, 8 bit + sign bit sine/cosine coefficients)

#### 9.3.2.12 Resize and Format Conversion Features

- Supports 4:2:2 and 4:2:0 YCbYCr input format
- Different output formats (4:2:2, 4:2:0, 4:4:4) are possible by choosing different scaling factors for luminance and chrominance components and 8-bit and 10-bit YUV color depth.
- Support for RGB888 output
- Support for co-sited and non co-sited output formats by programmable phase offsets.
- Separate bypassing of each sub module possible
- Input and output pictures up to 8192x8192 pixels
- Separate scaling in horizontal and vertical directions, and for chrominance and luminance
components
- Lookup table for programmable up-scaling characteristics
- Shadow registers for on-the-fly reprogramming of control registers
- Cropping of the Output Picture

#### 9.3.2.13 Output Data Format Support

- Main Path Format Support
  - YCbCr 4:2:2 or 4:2:0 either planar, semi-planar or interleaved, configurable 8-bit ,10-bit or 12-bit color depth.
  - RGB888 format
  - 8 to 12 bit RAW data with data end signaling.
- Self Path Format Support
  - YCbCr 4:4:4, 4:2:2 or 4:2:0 either planar or semi-planar, configurable 8-bit ,10-bit or 12-bit color depth.
  - RGB888 format
  - RGB and YCbCr 4:2:2 data can be interleaved.
