# 2 Safety

## 2.1 Safety Symbols

The following symbols are used in Danfoss documentation and products.

**DANGER**

Indicates a hazardous situation which, if not avoided, will result in death or serious injury.

**WARNING**

Indicates a hazardous situation which, if not avoided, could result in death or serious injury.

**CAUTION**

Indicates a hazardous situation which, if not avoided, could result in minor or moderate injury.

**NOTICE**

Indicates information considered important, but not hazard-related (for example, messages relating to property damage).

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td></td><td>ISO warning symbol for general warnings</td></tr>
<tr><td></td><td>ISO warning symbol for hot surfaces and burn hazard</td></tr>
<tr><td></td><td>ISO warning symbol for high voltage and electric shock</td></tr>
<tr><td></td><td>Symbol for indicating the required discharge time of the capacitors in the product</td></tr>
<tr><td></td><td>ISO action symbol for referring to the instructions</td></tr>
</table>
</div>

## 2.2 Qualified Personnel for Working with Functional Safety

Only qualified personnel can install, configure, commission, maintain, and decommission functional safety features and functions. Qualified personnel for working with functional safety features are qualified electrical engineers, or persons who have received training from qualified electrical engineers, and are suitably experienced to operate devices, systems, plants, and machinery in accordance with the general standards and guidelines for safety technology.

Furthermore, they must:

- Be familiar with the basic regulations concerning health and safety/accident prevention.

- Have read and understood the safety guidelines given in this guide.

- Have a good knowledge of the generic and specialist standards applicable to the specific application.

Installers and system integrators of systems incorporating power drive systems (safety-related) are responsible for:

- Hazard and risk analysis of the application.

- The overall safety of the application.

<span id="page-11"></span>

- Identifying safety functions required and allocating SIL or PL to each of the functions, other subsystems, and the validity of signals and commands from them.

- Designing appropriate safety-related control systems, such as hardware, software, and parameterization.

## 2.3 General Safety Considerations

When installing or operating the drive, pay attention to the safety information given in the instructions. For more information about safety guidelines for installation, see the product-specific safety guide that is included in the drive shipment. For more information about safety guidelines for operating the drive, see the product-specific guides.

**WARNING**

##### RISK OF ELECTRIC SHOCK

The STO safety function does not provide electrical safety. The STO function itself is not sufficient to implement the Emergency-Off function as defined by IEC 60204-1:2018. Using the STO function to implement Emergency-Off may lead to death or personal injury.

l Emergency-Off requires measures of electrical isolation, for example, by switching off mains via an extra contactor.

**NOTICE**

##### COMMISSIONING TEST

After installing the safety functions, perform a commissioning test.

A successful commissioning test is required after the initial installation, and after each change to the installation or application involving functional safety.

If the commissioning test fails, safe operation cannot be guaranteed.

<span id="page-12"></span>
