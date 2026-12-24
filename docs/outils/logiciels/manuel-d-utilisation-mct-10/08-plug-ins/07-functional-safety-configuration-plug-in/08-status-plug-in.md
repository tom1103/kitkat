# 8.7.8 Status Plug-in

The Status plug-in is an online plug-in that shows the digital status words, control words, and alarm words.

![](../../_img/p0160-16.png){width=284px}

**Figure 173: Selecting the Status Plug-in**

<span id="page-161"></span>

The plug-in only shows the available parameters. For each control word and status word, it shows the value in hex, reference, and control word profile. The plug-in shows all bits. Green LEDs indicate active bits (value = 1), while gray LEDs indicate inactive bits. The highlighted text shows the meaning of the bit status.

![](../../_img/p0161-02.png){width=682px}

**Figure 174: Example of Bit Status for Control Word**

An information symbol in the left column of the screen indicates that a parameter has extra information. See Figure 174 for an example. Click the information symbol to get information about a bit.

![](../../_img/p0161-05.png){width=682px}

**Figure 175: Example of Bit Information**

<span id="page-162"></span>

![](../../_img/p0162-01.png){width=605px}

**Figure 176: Example of Maintenance Word**

![](../../_img/p0162-04.png){width=280px}

**Figure 177: Example of Digital Input**

NOTE: When bit 6 is active, the signal on DI 37 is inactive, meaning that there is no signal present on the input.

### Status plug-in used with fieldbuses

All fieldbuses supported by VLT® Motion Control Tool MCT 10 support the Status plug-in. While the plug-in is open, MCT 10 reads the visible parameter constantly. This way, the plug-in updates automatically when values change.

### Loss of communication

If communication is lost, the plug-in turns yellow and sends a notification. The latest values are kept as they were before the communication loss. When communication is recovered, the plug-in recovers automatically.
