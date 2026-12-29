# 4 Security Measures and Management

## 4.1 Overview

A security management process according to IEC 62443-4-1:2018 and ISO 27001 forms the basis for implementation of industrial cybersecurity.

## 4.2 Product Defense-in-Depth Strategy

The Defense-in-Depth strategy for iC7-Automation frequency converters, system modules, and enclosed drives includes:

- Defining the intended use and operating environment.

- Identifying threats and mitigations.

- Implementing countermeasures.

- Documenting residual risk.

- Ensuring efficient incident management.

IEC 62443-4-1:2018 defines the secure development lifecycle, while IEC 62443-4-2:2019 specifies the cybersecurity capabilities implemented in the products.

The customer is a vital part of this defense strategy and must monitor updates and notifications from Danfoss to ensure that securityrelated updates and patches are installed in a timely manner.

To report a security incident, contact Danfoss:

- Email: <u>[security@danfoss.com](mailto:security@danfoss.com)</u>

- Website:

   - a. <u>[Report a vulnerability (danfoss.com)](https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/report-a-vulnerability)</u>

   - b. https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/report-a-vulnerability

## 4.3 Security Context

### 4.3.1 iC7-Automation Applications and Industries

The iC7-Automation product portfolio frequency converters, system modules, and enclosed drives are designed as a high-performance, multi-purpose industrial drive platform for demanding applications across a wide range of industries.

##### Typical target industries

- Food and beverage

- Chemical and process industry

- Water and wastewater

- HVAC and building infrastructure

- Metals and mining

- Oil, gas, and energy

- Marine and offshore

- General manufacturing and OEM applications

##### Typical applications

- Pumps, fans, and compressors

- Conveyors and material handling systems

<span id="page-15"></span>

- Extruders, mixers, and process equipment

- Hoisting, cranes, and heavy-duty motions

- High-performance motor control and single-axis motion

- Energy optimization and power conversion (for example, regenerative drives)

### 4.3.2 Interfaces of iC7-Automation

<u>Figure 1 shows the iC7-Automation interfaces and categories. The integrator must consider all relevant interfaces when performing a</u> system-level risk assessment. Some interfaces are internal and not intended to be exposed outside of the enclosure.

![](_img/p0015-07.png){width=682px}

**Figure 1: Interfaces of the iC7-Automation**

### 4.3.3 Primary Applications and Intended Environment

iC7-Automation frequency converters, system modules, and enclosed drives are intended for installation in industrial and infrastructure environments.

Typically in:

- Electrical rooms and control cabinets.

- Industrial plants and production facilities.

- OEM machines and skid-based systems.

- Utility and infrastructure installations.

Trained personnel must operate and maintain the products, for example, electricians or automation engineers.

To ensure secure operation:

- Place installations in access-controlled areas.

- Restrict physical access to control panels and external interfaces.

- Implement appropriate physical security measures.

<u>Figure 2 shows an example of a production system with equipment and processes for filling, sealing, labeling, and packaging products in</u> PET containers.

<span id="page-16"></span>

![](_img/p0016-01.png){width=682px}

**Figure 2: PET Filling and Packaging Installation (Example)**

### 4.3.4 Secondary Applications and Intended Environment

In addition to standard industrial environments, iC7-Automation can be used in other applications while maintaining a high level of cybersecurity, if the following criteria are observed:

- The products are installed in an enclosure within an access-controlled area, accessible only to authorized, and trained personnel, see <u>Figure 3. Or the products are installed in an area with no access control or enclosure, see Figure 4. In the latter case, additional</u> security hardening or countermeasures may be required, based on the risk assessment.

- Equipment connected to local interfaces and instrumentation and control interfaces is contained within a secured area.

- Internal and module-to-module interfaces remain protected inside an enclosure.

- Unauthorized physical access to the control panel or physical interfaces are prevented.

- Mains power connections to the device are protected.

External communication interfaces, for example, Ethernet, fieldbus may cross security boundaries or connect to wider networks. As a result:

- Monitor, filter network traffic, or protect it by external cybersecurity measures.

- Do not use the iC7-Automation products as a boundary device or conduit, according to IEC 62443-1-1:2009.

<u>Figure 3 shows that the product is in an access-controlled area, optionally inside a cabinet/enclosure.</u>

<span id="page-17"></span>

![](_img/p0017-01.png){width=682px}

**Figure 3: Generalization of Supported Applications.**

<u>Figure 4 shows that the product is installed in an accessible location with no restricted access, for example, no locked electrical room, no</u> key-controlled area, and no dedicated cabinet or protective enclosure.

![](_img/p0017-04.png){width=682px}

**Figure 4: Environment with no Access-controlled Area or Cabinet/Enclosure**

Secondary applications include, but are not limited to:

- Oil and Gas

- Mining, tunneling, and underground infrastructure

- Construction and heavy industry

- Machinery and OEM equipment

- Data centers and energy infrastructure

Secondary applications require the asset owner to perform a risk assessment and may require additional countermeasures.

## 4.4 Interfaces

### 4.4.1 Overview

<u>Figure 5 is an overview of the iC7-Automation frequency converters and enclosed drives interfaces.</u>

<span id="page-18"></span>

![](_img/p0018-01.png){width=682px}

**Figure 5: Overview of Available Interfaces**

- 1 Fieldbus 2 24 V DC supply terminals 3 Basic I/O board 4 Dip-switches for IP address

   - 4 Dip-switches for IP address

- 5 Common (options, control panel, configurable dual port 6 Bus connector fieldbus, and application software.)

- 7 Option boards

   - 8 I/O and relay option (2xDI, 2xDO, 1xAO, 2xAI, 2x relay NO/ NC, 1x relay NO, 1x PTC thermistor input)

- 9 Control board (24 V backup, STO, SD card, HMI connectivity, fieldbus, battery backup, service port)

2 Ethernet ports (X1, X2) are used for fieldbus connections, PC connections, and also support OPC UA.

- 1 Ethernet service port (X0) is used for PC tool connections or OPC UA.

### 4.4.2 Control Panel

The control panel is typically the standard user interface. It enables easy setup via parameters and can show monitor status and notifications.

<span id="page-19"></span>

![](_img/p0019-01.png){width=682px}

**Figure 6: The Optional Control Panel Interface**

To avoid unintended interaction via the control panel, the control panel display can be locked. To lock the control panel, press the [ _Back_ ] button for 3 s. After 3 s, the following screen is shown.

![](_img/p0019-04.png){width=682px}

**Figure 7: Control Panel Lock Screen**

When the control panel is locked, pressing the control panel buttons has no effect. To unlock the control panel, press the [ _Back_ ] button for 3 s.

Use the [ _REM/LOC_ ] button to switch between remote and local control of the system module. When remote control is active, the fieldbus or I/O terminals control the system module. When local control is active, the control panel controls the system module.

### 4.4.3 Functional Extensions

Additional functional extensions can be added to the modular control unit.

![](_img/p0019-10.png){width=682px}

**Figure 8: Example of the Modular Control Unit**

<span id="page-20"></span>

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>Mounting plate</td><td>2</td><td>Base grounding plate</td></tr>
<tr><td>3</td><td>Grounding plate extension</td><td>4</td><td>I/O and relay option</td></tr>
<tr><td>5</td><td>Control board</td><td>6</td><td>Option board</td></tr>
<tr><td>7</td><td>Option connectors</td><td></td><td></td></tr>
</table>
</div>

Examples of functional extensions:

- (+CAC0) General Purpose I/O (OC7C0)

- (+CAC1) I/O and Relay Option (OC7C1)

- (+CAR0) Relay Option (OC7R0)

- (+CAT0) Temperature measurement option (OC7T0)

- (+CAV0) Voltage measurement option (OC7V0)

- (+CAM0) Encoder/Resolver Option (OC7M0)

- And so forth

For further information about the option boards, see:

- _iC7 Series Functional Extension Options Installation Guide (AN389824059610)_ .

- _iC7 Series Functional Extension Options Operating Guide (AQ390830267692)_ .

- _iC7 Series Voltage Measurement Option OC7V0 Operating Guide (AQ476649821259)_ .

<span id="page-21"></span>
