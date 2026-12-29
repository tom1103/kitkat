# 8.8.7 Group 6.8 Preventive Maintenance

## 8.8.7.1 Setting Up Preventive Maintenance

When setting up the parameters with the control panel or MyDrive Insight, the parameters are grouped in screens as shown in the following picture.

![](../../_img/p0354-04.png){width=682px}

**Figure 134: Preventive Maintenance Parameters in MyDrive Insight**

1. Define the maintenance _Trigger Type_ .

Select how the need for maintenance is determined. There are 4 trigger types:

   - ¢ Disabled (default)

   - ¢ Running Hours (the running hours of the motor)

   - ¢ Operation Hours (the running hours of the drive)

   - ¢ Number of Starts

2. Define the maintenance _Interval_ . The interval is the number of hours or number of motor starts after which maintenance is called for.

3. Press _Apply_ to finish setting the parameters.

When a need for maintenance is triggered, the drive issues a warning and shows the maintenance request in MyDrive Insight and on the control panel.

To remove the maintenance request, the notification must be acknowledged by clicking _OK_ in MyDrive Insight or pressing the [ _OK_ ] button on the control panel. Acknowledging removes the warning and schedules a new service trigger with the same values (for example, 1000 running hours).

<span id="page-355"></span>

![](../../_img/p0355-01.png){width=682px}

**Figure 135: Maintenance Warning in MyDrive Insight**

![](../../_img/p0355-03.png){width=682px}

*Figure 136: Maintenance Warning on the Control Panel*

## 8.8.7.2 Group 6.8.1 Preventive Maintenance Status

### P 6.8.1.1 Preventive Maintenance status word

Shows the current status of the preventive maintenance services. Bit 0 represents item 1, bit 1 represents item 2, and so on.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>NA</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 65535)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>7042</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read Only</td></tr>
</table>
</div>

### P 6.8.1.2 Preventive Maintenance acknowledge word

Acknowledge a preventive maintenance service request. To acknowledge request 1, set bit 0, for request 2, set bit 1, and so on. The bits are automatically reset.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td><strong>Default Value:</strong></td><td>0</td><td><strong>Parameter Type:</strong></td><td>Range (0 — 65535)</td></tr>
<tr><td><strong>Parameter Number:</strong></td><td>7043</td><td><strong>Unit:</strong></td><td>–</td></tr>
<tr><td><strong>Data Type:</strong></td><td>UINT</td><td><strong>Access Type:</strong></td><td>Read/Write</td></tr>
</table>
</div>

## 8.8.7.3 Maintenance Request Notification and Acknowledging by Fieldbus

Preventive maintenance triggers and maintenance interval parameters can be set via the fieldbus with these parameters:

**Table 106: Fieldbus Trigger Parameters**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter name</strong></th><th><strong>Parameter number</strong></th></tr>
<tr><td>Preventive Maintenance Trigger 1</td><td>7002</td></tr>
<tr><td>Preventive Maintenance Trigger 2</td><td>7026</td></tr>
</table>
</div>

<span id="page-356"></span>

**Table 106: Fieldbus Trigger Parameters -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter name</strong></th><th><strong>Parameter number</strong></th></tr>
<tr><td>Preventive Maintenance Trigger 3</td><td>7013</td></tr>
<tr><td>Preventive Maintenance Trigger 4</td><td>7014</td></tr>
<tr><td>Preventive Maintenance Trigger 5</td><td>7029</td></tr>
<tr><td>Preventive Maintenance Trigger 6</td><td>7031</td></tr>
<tr><td>Preventive Maintenance Trigger 7</td><td>7032</td></tr>
<tr><td>Preventive Maintenance Trigger 8</td><td>7033</td></tr>
<tr><td>Preventive Maintenance Trigger 9</td><td>7034</td></tr>
<tr><td>Preventive Maintenance Trigger 10</td><td>7035</td></tr>
</table>
</div>

**Table 107: Fieldbus Maintenance Interval Parameters**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Parameter name</strong></th><th><strong>Parameter number</strong></th></tr>
<tr><td>Preventive Maintenance Interval 1</td><td>7003</td></tr>
<tr><td>Preventive Maintenance Interval 2</td><td>7025</td></tr>
<tr><td>Preventive Maintenance Interval 3</td><td>7017</td></tr>
<tr><td>Preventive Maintenance Interval 4</td><td>7018</td></tr>
<tr><td>Preventive Maintenance Interval 5</td><td>7019</td></tr>
<tr><td>Preventive Maintenance Interval 6</td><td>7037</td></tr>
<tr><td>Preventive Maintenance Interval 7</td><td>7038</td></tr>
<tr><td>Preventive Maintenance Interval 8</td><td>7039</td></tr>
<tr><td>Preventive Maintenance Interval 9</td><td>7040</td></tr>
<tr><td>Preventive Maintenance Interval 10</td><td>7041</td></tr>
</table>
</div>

The maintenance request can also be read via the fieldbus with the Preventive Maintenance Status Word (No. 7042) parameter. The bits of the word represent each of the 10 maintenance items.

**Table 108: Preventive Maintenance Status Word Parameter**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Bit</strong></th><th><strong>Description</strong></th></tr>
<tr><td>0</td><td>Service request item 1</td></tr>
<tr><td>1</td><td>Service request item 2</td></tr>
<tr><td>2</td><td>Service request item 3</td></tr>
<tr><td>3</td><td>Service request item 4</td></tr>
<tr><td>4</td><td>Service request item 5</td></tr>
<tr><td>5</td><td>Service request item 6</td></tr>
<tr><td>6</td><td>Service request item 7</td></tr>
<tr><td>7</td><td>Service request item 8</td></tr>
<tr><td>8</td><td>Service request item 9</td></tr>
<tr><td>9</td><td>Service request item 10</td></tr>
</table>
</div>

<span id="page-357"></span>

The requests can be acknowledged via the fieldbus with the Preventive Maintenance Acknowledge Word (No. 7043) parameter. The bits of the word in the parameter represent each of the 10 maintenance items in the same way.
