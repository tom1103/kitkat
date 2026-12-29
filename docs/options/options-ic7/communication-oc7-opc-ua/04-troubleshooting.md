# 4 Troubleshooting

**Table 13: Troubleshooting OPC UA**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Problem</strong></th><th><strong>Solution</strong></th></tr>
<tr><td rowspan="2">Locked out of the device</td><td>If a previously created certificate prevents OPC UA communication from being established, use MyDrive® In-sight to restore security settings to factory default settings.</td></tr>
<tr><td>For forgotten account passwords, use an administrative account with the SecurityAdmin role to modify the settings for the account. When no administrative accounts are accessible, use the control panel to restore factory default settings. See the application guide for instructions.</td></tr>
<tr><td rowspan="2">Unable to push certifi-cates to the device</td><td>Make sure that OPC UA is running and in provisioning mode on the device. Use the OPC UA status report to see the status of OPC UA of the device.</td></tr>
<tr><td>Make sure that certificates are pushed to the device using an account that has the SecurityAdmin role.</td></tr>
<tr><td rowspan="3">Unable to log in from OPC UA</td><td>Check that the user account exists on the device. Log in to MyDrive® Insight using an account with the Se-curityAdmin role to see the full list of user accounts.</td></tr>
<tr><td>Make sure that the correct password is used for the user account. Check that the same user name and pass-word can be used to log into MyDrive® Insight.</td></tr>
<tr><td>Some OPC UA clients do not allow using empty passwords. Make sure that a password has been configured for the user account.</td></tr>
<tr><td rowspan="7">Unable to establish se-cure communication with the device from client</td><td>Make sure that the device has received a valid device certificate.</td></tr>
<tr><td>Verify that the certificate of the device is valid for the device. For example, if the IP address or name of the device is changed, a new certificate needs to be created for the device.</td></tr>
<tr><td>Make sure that the system clock is set to the correct time.</td></tr>
<tr><td>Make sure that the certificate of the device has not expired.</td></tr>
<tr><td>Check whether the certificate has been revoked.</td></tr>
<tr><td>Check that the certificate is trusted by the client.</td></tr>
<tr><td>Make sure that the client has access to the full certificate chain to validate the signature of the device certifi-cate.</td></tr>
<tr><td rowspan="3">The client is unable to connect to the drive.</td><td>Make sure that the device supports OPC UA. Drives that support OPC UA have the OPC UA parameters shown in parameter group 10.3.6 OPC UA. If no manifest is available, the drive or application does not sup-port OPC UA.</td></tr>
<tr><td>Check that the device can be reached through ping. If no reply is received:<br>• Check the IP address configured for the device and client.<br>• Check the cables and link.</td></tr>
<tr><td>Check that OPC UA is enabled for the interface connected to the client. For information on changing the ac-tive OPC UA interface, see 3.3.1 Configuring OPC UA.</td></tr>
<tr><td rowspan="3">The client is unable to modify the data of nodes</td><td>Only authorized users are allowed to modify the data of the device. Make sure that the user account used to log in is an authorized user.</td></tr>
<tr><td>Not all data is modifiable through OPC UA. Make sure that the data is writable.</td></tr>
<tr><td>Some clients require an additional apply to write the data configured. Make sure that the client sends the write request as expected.</td></tr>
<tr><td rowspan="2">X1/X2 interface is not available in the selection list for the parameter</td><td>The X1/X2 interface is not available on the drive. Use X0 instead.</td></tr>
<tr><td>The fieldbus configured for the X1/X2 interface does not support IP traffic. Use the X0 interface for OPC UA communication.</td></tr>
</table>
</div>

![](_img/p0036-04.png){width=701px}

<span id="page-37"></span>

<span id="page-38"></span>

![](_img/p0038-00.png){width=131px}

**Danfoss A/S** Ulsnaes 1 DK-6300 Graasten drives.danfoss.com

Any information, including, but not limited to information on selection of product, its application or use, product design, weight, dimensions, capacity or any other technical data in product manuals, catalog descriptions, advertisements, etc. and whether made available in writing, orally, electronically, online or via download, shall be considered informative, and is only binding if and to the extent, explicit reference is made in a quotation or order confirmation. Danfoss cannot accept any responsibility for possible errors in catalogs, brochures, videos and other material. Danfoss reserves the right to alter its products without notice. This also applies to products ordered but not delivered provided that such alterations can be made without changes to form, fit or function of the product. All trademarks in this material are property of Danfoss A/S or Danfoss group companies. Danfoss and the Danfoss logo are trademarks of Danfoss A/S. All rights reserved.
