# 4 Troubleshooting

## 4.1 Warnings and Alarms

PROFINET alarm words and warning words are shown on the drive display in hex format. When there is more than 1 warning or alarm, the sum of all warnings or alarms is shown. Alarm word, warning word, and PROFINET warning word can also be shown using the fieldbus in parameter 16-90 Alarm Word, parameter 16-92 Warning Word, and parameter 9-53 PROFIBUS Warning Word.

For _warning 165, Baud Rate Search_ , refer to Table 7.

**Table 7: Parameter** 9-53 PROFIBUS Warning Word

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit (hex)</strong></th><th><strong>Unit diagnose bit</strong></th><th><strong>PROFIBUS warning word</strong></th></tr>
<tr><td>00000001</td><td>160</td><td>Connection with DP-master is not OK.</td></tr>
<tr><td>00000002</td><td>161</td><td>Unused.</td></tr>
<tr><td>00000004</td><td>162</td><td>Warning 34 due to half duplex being active.</td></tr>
<tr><td>00000008</td><td>163</td><td>Unused.</td></tr>
<tr><td>00000010</td><td>164</td><td>Unused.</td></tr>
<tr><td>00000020</td><td>165</td><td>No link on both ports.</td></tr>
<tr><td>00000040</td><td>166</td><td>Unused.</td></tr>
<tr><td>00000080</td><td>167</td><td>Unused.</td></tr>
<tr><td>00000100</td><td>152</td><td>The drive is tripped.</td></tr>
<tr><td>00000200</td><td>153</td><td>Internal CAN error.</td></tr>
<tr><td>00000400</td><td>154</td><td>Wrong configuration data from PLC.</td></tr>
<tr><td>00000800</td><td>155</td><td>Unused.</td></tr>
<tr><td>00001000</td><td>156</td><td>Unused.</td></tr>
<tr><td>00002000</td><td>157</td><td>Not configured.</td></tr>
<tr><td>00004000</td><td>158</td><td>Timeout active.</td></tr>
<tr><td>00008000</td><td>159</td><td>Warning 34 active.</td></tr>
</table>
</div>

## 4.2 LED Status

The VLT® PROFINET MCA 120 has 3 bicolored LEDs that allow a fast and detailed diagnosis. Each LED is linked to its unique part of the interface, see <u>Table 8.</u>

**Table 8: LED Label**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>LED label</strong></th><th><strong>Description</strong></th></tr>
<tr><td>MS</td><td>Module status: reflects the activity on the option module.</td></tr>
<tr><td>NS1</td><td>Network status 1: reflects the activity on port 1.</td></tr>
<tr><td>NS2</td><td>Network status 2: reflects the activity on port 2.</td></tr>
</table>
</div>

<span id="page-23"></span>

![](_img/p0023-01.png){width=682px}

**Figure 14: Overview of the VLT® PROFINET MCA 120 Option Module**

![](_img/p0023-03.png){width=696px}

**Table 9: MS: Module Status**

![](_img/p0023-05.png){width=698px}

**Table 10: NS1 + NS2: Network Status (1 per Port)**

![](_img/p0023-07.png){width=698px}

<span id="page-24"></span>

**Table 10: NS1 + NS2: Network Status (1 per Port) -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Phase</strong></th><th><strong>Status</strong></th><th><strong>LED</strong></th></tr>
<tr><td rowspan="2">Running</td><td>In data exchange mode.</td><td>Green:</td></tr>
<tr><td>Wrong configuration.</td><td>Red:</td></tr>
<tr><td>Data exchange</td><td>No increment in In Octets counter of the corresponding port in the last 60 s.</td><td>Yellow:</td></tr>
</table>
</div>

During normal operation, the MS and at least 1 NS LED show a constant green light.

##### Wink command

The interface responds to a wink command from the network by flashing all 3 LEDs yellow simultaneously.

## 4.3 Warning 34, Fieldbus Fault Appears

_Warning 34, Fieldbus Fault_ is not related to wiring. The warning appears when:

- there is no master communication for 60 s after power-up.

- the master is in stop mode.

- master communication is not established, or is configured incorrectly.

- the wiring is incorrect.

Troubleshooting:

- Check the master mode and master configuration.

- Check the wiring for correct master mode and communication.

<span id="page-25"></span>
