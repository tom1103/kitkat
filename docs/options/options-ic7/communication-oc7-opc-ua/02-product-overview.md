# 2 Product Overview

## 2.1 Overview

The iC7 drives and power converters support fieldbus protocols for horizontal communication to control devices and monitoring protocols for providing data vertically to SCADA and/or Cloud.

The OPC UA monitoring protocol can be ordered as an add-on to a fieldbus protocol when ordering a drive, or alternatively, it can be activated later by a proof-of-purchase token.

**Table 3: OPC UA Model Codes**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Model code</strong></th><th><strong>Description</strong></th></tr>
<tr><td>+BBUC</td><td>OPC UA OS7UC</td></tr>
</table>
</div>

OPC UA is an Ethernet-based monitoring protocol and can be used together with fieldbus protocols based on standard Ethernet. Interface selection depends on the fieldbus protocol. Some fieldbus protocols change the Ethernet layer and as a result, OPC UA is only available for interface X0. For more information on the interface selection, see 3.3.1 <u>Configuring OPC UA.</u>

## 2.2 iC7 Series OPC UA OS7UC Features

### 2.2.1 OPC UA Server

iC7 series OPC UA OS7UC implements an OPC UA server providing the features listed in <u>Table 4</u> and supports authentication methods listed in <u>Table 5.</u>

**Table 4: Server Features**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Category</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Encoding</td><td>OPC UA Binary</td><td>Supports UA Binary Encoding. Values of these data types are encoded in compact binary formats, contiguously and without tagging, that is, the re-ceiver is assumed to understand the structure it is decoding.</td></tr>
<tr><td>Transport</td><td>UA-TCP UA-SC UA Binary</td><td>This transport facet defines a combination of network protocol, security pro-tocol, and message encoding that is optimized for low resource consump-tion and high performance. It combines the simple TCP-based network pro-tocol UA-TCP 1.0 with the binary security protocol UA-SecureConversation 1.0 and the binary message encoding UA-Binary 1.0.</td></tr>
<tr><td rowspan="3">Security Policy</td><td>Basic256Sha256</td><td>This security facet defines a security policy used for configurations with high security needs. The security facet requires a PKI infrastructure.</td></tr>
<tr><td>Aes256Sha256RsaPss</td><td>This security facet defines a security policy used for configurations with av-erage security needs. The security facet requires a PKI infrastructure.</td></tr>
<tr><td>Aes128Sha256RsaOeap</td><td>This security facet defines a security policy used for configurations with high security needs. The security facet requires a PKI infrastructure.</td></tr>
<tr><td rowspan="2">Message Security Mode</td><td>Sign</td><td>Provides authenticity and no confidentiality. Used when confidentiality is of no concern.</td></tr>
<tr><td>Sign &amp; Encrypt</td><td>Provides authenticity and confidentiality to the level provided by the se-lected security policy.</td></tr>
</table>
</div>

<span id="page-10"></span>

**Table 5: Authentication Methods**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Anonymous</td><td>A user that is not yet authenticated.</td></tr>
<tr><td>Username Password</td><td>Authentication of the users defined on the device using username and password.</td></tr>
</table>
</div>

For more information on user accounts and roles, see 3.2 <u>User Management.</u>

### 2.2.2 Supported Services

iC7 series OPC UA OS7UC supports services listed in Table 6.

**Table 6: Supported Services**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Category</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td rowspan="2">Discovery</td><td>FindServers()</td><td>This service returns the servers known to a server or discovery server. The behavior of discovery servers is described in detail in OPC 10000-12.</td></tr>
<tr><td>GetEndpoints()</td><td>This service returns the endpoints supported by a server and all of the con-figuration information required to establish a secure channel and a session.</td></tr>
<tr><td rowspan="2">Secure Channel</td><td>OpenSecureChannel()</td><td>This service is used to open or renew a secure channel that can be used to ensure confidentiality and integrity for message exchange during a session. This service requires the communication stack to apply the various security algorithms to the messages as they are sent and received. Specific imple-mentations of this service for different communication stacks are described in OPC 10000-6.</td></tr>
<tr><td>CloseSecureChannel()</td><td>This service is used to terminate a secure channel.</td></tr>
<tr><td rowspan="3">Session</td><td>CreateSession()</td><td>This service is used by an OPC UA client to create a session, and the server returns 2 values which uniquely identify the session.</td></tr>
<tr><td>CloseSession()</td><td>This service is used to terminate a session.</td></tr>
<tr><td>ActivateSession()</td><td>This service is used by the client to specify the identity of the user associated with the session.</td></tr>
<tr><td rowspan="5">View</td><td>Browse()</td><td>This service is used to discover the references of a specified node. The browse can be further limited by the use of a View. This Browse service also supports a primitive filtering capability.</td></tr>
<tr><td>BrowseNext()</td><td>This service is used to request the next set of Browse or BrowseNext re-sponse information that is too large to be sent in a single response.</td></tr>
<tr><td>TranslateBrowsePathsToNodeIds()</td><td>This service is used to request that the server translates 1 or more browse paths to NodeIds.</td></tr>
<tr><td>RegisterNodes()</td><td>A server often has no direct access to the information that it manages. Vari-ables or services might be in underlying systems where additional effort is required to establish a connection to these systems. The RegisterNodes ser-vice can be used by clients to register the nodes that they know they access repeatedly (for example, Write or Call). It allows servers to set up anything needed so that the access operations are more efficient.</td></tr>
<tr><td>UnregisterNodes()</td><td>This service is used to unregister NodeIds that have been obtained via the RegisterNodes service.</td></tr>
<tr><td rowspan="2">Attribute</td><td>Read()</td><td>This service is used to read 1 or more attributes of 1 or more nodes.</td></tr>
<tr><td>Write()</td><td>This service is used to write values to 1 or more attributes of 1 or more nodes.</td></tr>
</table>
</div>

<span id="page-11"></span>

**Table 6: Supported Services -** (continued)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Category</strong></th><th><strong>Name</strong></th><th><strong>Description</strong></th></tr>
<tr><td>Method</td><td>Call()</td><td>This service is used to call (invoke) a list of methods.</td></tr>
<tr><td rowspan="5">MonitoredItems</td><td>CreateMonitoredItems()</td><td>This service is used to create and add 1 or more MonitoredItems to a sub-scription.</td></tr>
<tr><td>DeleteMonitoredItems()</td><td>This service is used to remove 1 or more MonitoredItems of a subscription.</td></tr>
<tr><td>ModifyMonitoredItems()</td><td>This service is used to modify MonitoredItems of a subscription. Changes<br>to the MonitoredItem settings shall be applied immediately by the Server. They take effect when practical but not later than twice the new re-visedSamplingInterval.</td></tr>
<tr><td>SetMonitoringMode()</td><td>This service is used to set the monitoring mode for 1 or more Moni-toredItems of a subscription.</td></tr>
<tr><td>SetTriggering()</td><td>This service is used to create and delete triggering links for a triggering item.</td></tr>
<tr><td rowspan="7">Subscription</td><td>CreateSubscription()</td><td>This service is used to create a subscription. Subscriptions monitor a set of MonitoredItems for notifications and return them to the client in response to publish requests.</td></tr>
<tr><td>ModifySubscription()</td><td>This service is used to modify a subscription.</td></tr>
<tr><td>SetPublishingMode()</td><td>This service is used to enable sending of notifications on 1 or more subscrip-tions.</td></tr>
<tr><td>Publish()</td><td>This service is used for 2 purposes:<br>• To acknowledge the receipt of NotificationMessages for 1 or more subscriptions.<br>• To request the server to return a NotificationMessage or a keep-<br>alive message. Since publish requests are not directed to a specific subscription, they may be used by any subscription.</td></tr>
<tr><td>Republish()</td><td>This service requests the subscription to republish a NotificationMessage from its retransmission queue. If the server does not have the requested message in its retransmission queue, it returns an error response.</td></tr>
<tr><td>DeleteSubscriptions()</td><td>This service is invoked to delete 1 or more subscriptions that belong to the client's session.</td></tr>
<tr><td>TransferSubscriptions()</td><td>This service is used to transfer a subscription and its MonitoredItems from 1 session to another. For example, a client may need to reopen a session and then transfer its subscriptions to that session. It may also be used by 1 client to take over a subscription from another client by transferring the subscrip-tion to its session.</td></tr>
</table>
</div>

### 2.2.3 Information Models

iC7 series OPC UA OS7UC supports namespaces listed in Table 7.

**Table 7: Supported Information Models**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Information model</strong></th><th><strong>Namespace</strong></th><th><strong>Specification</strong></th></tr>
<tr><td>OPC UA</td><td>http://opcfoundation.org/UA/</td><td>–</td></tr>
<tr><td>Device integration</td><td>http://opcfoundation.org/UA/DI/</td><td>OPC 10000-100 Devices</td></tr>
<tr><td>Machinery</td><td>http://opcfoundation.org/UA/Machinery/</td><td>OPC 40001-1 Machinery Basic Building Blocks</td></tr>
</table>
</div>

<span id="page-12"></span>

## 2.3 OPC Standard

### 2.3.1 OPC Technologies

OPC ranges different technologies:

- OPC Classic

- OPC Unified Architecture

- OPC UA Field eXchange

The iC7 series OPC UA OS7UC supports the OPC UA protocol used to communicate from Device to Compute.

OPC UA is intended to be used for the following use cases:

- Controller-to-Controller

- Controller-to-Compute

![](_img/p0012-11.png){width=682px}

**Figure 1: OPC UA Architecture in Applications with iC7 Drives**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>Cloud</td><td>2</td><td>OEM edge</td></tr>
<tr><td>3</td><td>HMI</td><td>4</td><td>PC</td></tr>
<tr><td>5</td><td>Switch</td><td>6</td><td>Configuring fieldbus</td></tr>
<tr><td>7</td><td>Sensors, I/Os, and other devices</td><td>8</td><td>iC7 drives</td></tr>
</table>
</div>

### 2.3.2 OPC UA Communication Model

Conformance units, also known as facets, in OPC UA server implementations define the specific features and functionalities supported by the server. The conformance units are defined by the OPC Foundation. For more information, see <u>[https://opcfoundation.org/.](https://opcfoundation.org/)</u>

<span id="page-13"></span>

OPC UA profiles, such as the Micro Embedded Device 2022 Server Profile, define a selection of conformance units for certain devices. See <u>Figure 2 and Figure 3.</u>

![](_img/p0013-03.png){width=682px}

**Figure 2: Example of OPC UA Profiles**

![](_img/p0013-05.jpg){width=662px}

**Figure 3: Example of Conformance Units in an OPC UA Profile**

<span id="page-14"></span>

### 2.3.3 OPC UA Information Models

Each server supports data through information models. Information models are defined at different levels. <u>Figure 4</u> shows how the different types of information models are combined into products.

![](_img/p0014-03.png){width=682px}

**Figure 4: OPC UA Information Modeling**

- Core information models define standard features of OPC UA, for example, device information (DI).

- Companion information models are typically defined by industries to standardize the data provided for machines.

- Vendor Specific Extensions define vendor-specific behavior that is not covered by core information models or companion information models.

<span id="page-15"></span>
