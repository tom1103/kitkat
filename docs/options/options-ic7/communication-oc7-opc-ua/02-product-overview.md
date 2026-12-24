# 2 Product Overview

## 2.1 Overview

The iC7 drives and power converters support fieldbus protocols for horizontal communication to control devices and monitoring protocols for providing data vertically to SCADA and/or Cloud.

The OPC UA monitoring protocol can be ordered as an add-on to a fieldbus protocol when ordering a drive, or alternatively, it can be activated later by a proof-of-purchase token.

**Table 3: OPC UA Model Codes**

|**Model code**|**Description**|
|---|---|
|+BBUC|OPC UA OS7UC|

OPC UA is an Ethernet-based monitoring protocol and can be used together with fieldbus protocols based on standard Ethernet. Interface selection depends on the fieldbus protocol. Some fieldbus protocols change the Ethernet layer and as a result, OPC UA is only available for interface X0. For more information on the interface selection, see 3.3.1 <u>Configuring OPC UA.</u>

## 2.2 iC7 Series OPC UA OS7UC Features

### 2.2.1 OPC UA Server

iC7 series OPC UA OS7UC implements an OPC UA server providing the features listed in <u>Table 4</u> and supports authentication methods listed in <u>Table 5.</u>

**Table 4: Server Features**

|**Category**|**Name**|**Description**|
|---|---|---|
|Encoding|OPC UA Binary|Supports UA Binary Encoding. Values of these data types are encoded in<br>compact binary formats, contiguously and without tagging, that is, the re-<br>ceiver is assumed to understand the structure it is decoding.|
|Transport|UA-TCP UA-SC UA Binary|This transport facet defines a combination of network protocol, security pro-<br>tocol, and message encoding that is optimized for low resource consump-<br>tion and high performance. It combines the simple TCP-based network pro-<br>tocol UA-TCP 1.0 with the binary security protocol UA-SecureConversation<br>1.0 and the binary message encoding UA-Binary 1.0.|
|Security Policy|Basic256Sha256|This security facet defines a security policy used for configurations with high<br>security needs. The security facet requires a PKI infrastructure.|
||Aes256Sha256RsaPss|This security facet defines a security policy used for configurations with av-<br>erage security needs. The security facet requires a PKI infrastructure.|
||Aes128Sha256RsaOeap|This security facet defines a security policy used for configurations with high<br>security needs. The security facet requires a PKI infrastructure.|
|Message Security<br>Mode|Sign|Provides authenticity and no confidentiality. Used when confidentiality is of<br>no concern.|
||Sign & Encrypt|Provides authenticity and confidentiality to the level provided by the se-<br>lected security policy.|

<span id="page-10"></span>

**Table 5: Authentication Methods**

|**Name**|**Description**|
|---|---|
|Anonymous|A user that is not yet authenticated.|
|Username Password|Authentication of the users defined on the device using username and password.|

For more information on user accounts and roles, see 3.2 <u>User Management.</u>

### 2.2.2 Supported Services

iC7 series OPC UA OS7UC supports services listed in Table 6.

**Table 6: Supported Services**

|**Category**|**Name**|**Description**|
|---|---|---|
|Discovery|FindServers()|This service returns the servers known to a server or discovery server. The<br>behavior of discovery servers is described in detail in OPC 10000-12.|
||GetEndpoints()|This service returns the endpoints supported by a server and all of the con-<br>figuration information required to establish a secure channel and a session.|
|Secure Channel|OpenSecureChannel()|This service is used to open or renew a secure channel that can be used to<br>ensure confidentiality and integrity for message exchange during a session.<br>This service requires the communication stack to apply the various security<br>algorithms to the messages as they are sent and received. Specific imple-<br>mentations of this service for different communication stacks are described<br>in OPC 10000-6.|
||CloseSecureChannel()|This service is used to terminate a secure channel.|
|Session|CreateSession()|This service is used by an OPC UA client to create a session, and the server<br>returns 2 values which uniquely identify the session.|
||CloseSession()|This service is used to terminate a session.|
||ActivateSession()|This service is used by the client to specify the identity of the user associated<br>with the session.|
|View|Browse()|This service is used to discover the references of a specified node. The<br>browse can be further limited by the use of a View. This Browse service also<br>supports a primitive filtering capability.|
||BrowseNext()|This service is used to request the next set of Browse or BrowseNext re-<br>sponse information that is too large to be sent in a single response.|
||TranslateBrowsePathsToNodeIds()|This service is used to request that the server translates 1 or more browse<br>paths to NodeIds.|
||RegisterNodes()|A server often has no direct access to the information that it manages. Vari-<br>ables or services might be in underlying systems where additional effort is<br>required to establish a connection to these systems. The RegisterNodes ser-<br>vice can be used by clients to register the nodes that they know they access<br>repeatedly (for example, Write or Call). It allows servers to set up anything<br>needed so that the access operations are more efficient.|
||UnregisterNodes()|This service is used to unregister NodeIds that have been obtained via the<br>RegisterNodes service.|
|Attribute|Read()|This service is used to read 1 or more attributes of 1 or more nodes.|
||Write()|This service is used to write values to 1 or more attributes of 1 or more<br>nodes.|

<span id="page-11"></span>

**Table 6: Supported Services -** (continued)

|**Category**|**Name**|**Description**|
|---|---|---|
|Method|Call()|This service is used to call (invoke) a list of methods.|
|MonitoredItems|CreateMonitoredItems()|This service is used to create and add 1 or more MonitoredItems to a sub-<br>scription.|
||DeleteMonitoredItems()|This service is used to remove 1 or more MonitoredItems of a subscription.|
||ModifyMonitoredItems()|This service is used to modify MonitoredItems of a subscription. Changes<br>to the MonitoredItem settings shall be applied immediately by the Server.<br>They take effect when practical but not later than twice the new re-<br>visedSamplingInterval.|
||SetMonitoringMode()|This service is used to set the monitoring mode for 1 or more Moni-<br>toredItems of a subscription.|
||SetTriggering()|This service is used to create and delete triggering links for a triggering item.|
|Subscription|CreateSubscription()|This service is used to create a subscription. Subscriptions monitor a set of<br>MonitoredItems for notifications and return them to the client in response<br>to publish requests.|
||ModifySubscription()|This service is used to modify a subscription.|
||SetPublishingMode()|This service is used to enable sending of notifications on 1 or more subscrip-<br>tions.|
||Publish()|This service is used for 2 purposes:<br>l<br>To acknowledge the receipt of NotificationMessages for 1 or more<br>subscriptions.<br>l<br>To request the server to return a NotificationMessage or a keep-<br>alive message. Since publish requests are not directed to a specific<br>subscription, they may be used by any subscription.|
||Republish()|This service requests the subscription to republish a NotificationMessage<br>from its retransmission queue. If the server does not have the requested<br>message in its retransmission queue, it returns an error response.|
||DeleteSubscriptions()|This service is invoked to delete 1 or more subscriptions that belong to the<br>client's session.|
||TransferSubscriptions()|This service is used to transfer a subscription and its MonitoredItems from 1<br>session to another. For example, a client may need to reopen a session and<br>then transfer its subscriptions to that session. It may also be used by 1 client<br>to take over a subscription from another client by transferring the subscrip-<br>tion to its session.|

### 2.2.3 Information Models

iC7 series OPC UA OS7UC supports namespaces listed in Table 7.

**Table 7: Supported Information Models**

|**Information model**|**Namespace**|**Specification**|
|---|---|---|
|OPC UA|http://opcfoundation.org/UA/|–|
|Device integration|http://opcfoundation.org/UA/DI/|OPC 10000-100 Devices|
|Machinery|http://opcfoundation.org/UA/Machinery/|OPC 40001-1 Machinery Basic Building Blocks|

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

|1|Cloud|2|OEM edge|
|---|---|---|---|
|3|HMI|4|PC|
|5|Switch|6|Configuring fieldbus|
|7|Sensors, I/Os, and other devices|8|iC7 drives|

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
