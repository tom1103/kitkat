# 4 Troubleshooting

**Table 13: Troubleshooting OPC UA**

|**Problem**|**Solution**|
|---|---|
|Locked out of the device|If a previously created certificate prevents OPC UA communication from being established, use MyDrive® In-<br>sight to restore security settings to factory default settings.|
||For forgotten account passwords, use an administrative account with the SecurityAdmin role to modify the<br>settings for the account. When no administrative accounts are accessible, use the control panel to restore<br>factory default settings. See the application guide for instructions.|
|Unable to push certifi-<br>cates to the device|Make sure that OPC UA is running and in provisioning mode on the device. Use the OPC UA status report to<br>see the status of OPC UA of the device.|
||Make sure that certificates are pushed to the device using an account that has the SecurityAdmin role.|
|Unable to log in from<br>OPC UA|Check that the user account exists on the device. Log in to MyDrive® Insight using an account with the Se-<br>curityAdmin role to see the full list of user accounts.|
||Make sure that the correct password is used for the user account. Check that the same user name and pass-<br>word can be used to log into MyDrive® Insight.|
||Some OPC UA clients do not allow using empty passwords. Make sure that a password has been configured<br>for the user account.|
|Unable to establish se-|Make sure that the device has received a valid device certificate.|
|cure communication<br>with the device from<br>client|Verify that the certificate of the device is valid for the device. For example, if the IP address or name of the<br>device is changed, a new certificate needs to be created for the device.|
||Make sure that the system clock is set to the correct time.|
||Make sure that the certificate of the device has not expired.|
||Check whether the certificate has been revoked.|
||Check that the certificate is trusted by the client.|
||Make sure that the client has access to the full certificate chain to validate the signature of the device certifi-<br>cate.|
|The client is unable to<br>connect to the drive.|Make sure that the device supports OPC UA. Drives that support OPC UA have the OPC UA parameters<br>shown in parameter group_10.3.6 OPC UA_. If no manifest is available, the drive or application does not sup-<br>port OPC UA.|
||Check that the device can be reached through ping. If no reply is received:<br>l<br>Check the IP address configured for the device and client.<br>l<br>Check the cables and link.|
||Check that OPC UA is enabled for the interface connected to the client. For information on changing the ac-<br>tive OPC UA interface, see 3.3.1<br>Configuring OPC UA<br>.|
|The client is unable to<br>modify the data of nodes|Only authorized users are allowed to modify the data of the device. Make sure that the user account used to<br>log in is an authorized user.|
||Not all data is modifiable through OPC UA. Make sure that the data is writable.|
||Some clients require an additional apply to write the data configured. Make sure that the client sends the<br>write request as expected.|
|X1/X2 interface is not|The X1/X2 interface is not available on the drive. Use X0 instead.|
|available in the selection<br>list for the parameter|The fieldbus configured for the X1/X2 interface does not support IP traffic. Use the X0 interface for OPC UA<br>communication.|

![](_img/p0036-04.png){width=701px}

<span id="page-37"></span>

<span id="page-38"></span>

![](_img/p0038-00.png){width=131px}

**Danfoss A/S** Ulsnaes 1 DK-6300 Graasten drives.danfoss.com

Any information, including, but not limited to information on selection of product, its application or use, product design, weight, dimensions, capacity or any other technical data in product manuals, catalog descriptions, advertisements, etc. and whether made available in writing, orally, electronically, online or via download, shall be considered informative, and is only binding if and to the extent, explicit reference is made in a quotation or order confirmation. Danfoss cannot accept any responsibility for possible errors in catalogs, brochures, videos and other material. Danfoss reserves the right to alter its products without notice. This also applies to products ordered but not delivered provided that such alterations can be made without changes to form, fit or function of the product. All trademarks in this material are property of Danfoss A/S or Danfoss group companies. Danfoss and the Danfoss logo are trademarks of Danfoss A/S. All rights reserved.
