# 9 Application Examples

## 9.1 Overview of Application Examples

The following sections give typical examples of applications.

## 9.2 Variable Air Volume

VAV, or variable air volume systems, control both the ventilation and temperature to satisfy the requirements of a building. Central VAV systems are considered to be the most energy-efficient method to air condition buildings. By designing central systems instead of distributed systems, a greater efficiency can be obtained.

The efficiency comes from utilizing larger fans and larger chillers which have much higher efficiencies than small motors and distributed air-cooled chillers. Savings are also seen from the decreased maintenance requirements.

###### The VLT Solution

While dampers and IGVs work to maintain a constant pressure in the ductwork, a drive solution saves much more energy and reduces the complexity of the installation. Instead of creating an artificial pressure drop or causing a decrease in fan efficiency, the drive decreases the speed of the fan to provide the flow and pressure required by the system.

Centrifugal devices such as fans behave according to the centrifugal laws. This means that the fans decrease the pressure and flow they produce as their speed is reduced. Their power consumption is thereby significantly reduced. The PI controller of the drive can be used to eliminate the need for additional controllers.

![](_img/p0096-10.png){width=684px}

**Figure 94: Variable Air Volume**

## 9.3 Constant Air Volume

CAV, or constant air volume systems, are central ventilation systems used to supply large common zones with the minimum amounts of fresh, tempered air. They preceded VAV systems and are therefore found in older multi-zoned commercial buildings as well. These systems preheat amounts of fresh air using air handling units (AHUs) with a heating coil, and many are also used to air condition buildings and have a cooling coil. Fan coil units are frequently used to assist in the heating and cooling requirements in the individual zones.

###### The VLT Solution

<span id="page-97"></span>

With a drive, significant energy savings can be obtained while maintaining decent control of the building. Temperature sensors or CO2 sensors can be used as feedback signals to drives. Whether controlling temperature, air quality, or both, a CAV system can be controlled to operate based on actual building conditions. As the number of people in the controlled area decreases, the need for fresh air decreases. The CO2 sensor detects lower levels and decreases the supply fans speed. The return fan modulates to maintain a static pressure setpoint or fixed difference between the supply and return airflows.

Temperature control is especially used in air conditioning systems. As the outside temperature varies, and the number of people in the controlled zone changes, different cooling requirements exist. As the temperature decreases below the setpoint, the supply fan can decrease its speed. The return fan modulates to maintain a static pressure setpoint. By decreasing the airflow, energy used to heat or cool the fresh air is also reduced, adding further savings.

Several features of the Danfoss dedicated drive can be used to improve the performance of the CAV system. One concern of controlling a ventilation system is poor air quality. The programmable minimum frequency can be set to maintain a minimum amount of supply air regardless of the feedback or reference signal. The drive also includes a PI controller, which allows monitoring of both temperature and air quality. Even if the temperature requirement is fulfilled, the drive maintains enough supply air to satisfy the air quality sensor. The controller can monitor and compare 2 feedback signals to control the return fan by maintaining a fixed differential airflow between the supply and return ducts as well.

![](_img/p0097-04.png){width=684px}

**Figure 95: Constant Air Volume**

## 9.4 Cooling Tower Fan

Cooling tower fans cool condenser water in water-cooled chiller systems. Water-cooled chillers provide the most efficient means of creating chilled water. They are as much as 20% more efficient than air-cooled chillers. Depending on the climate, cooling towers are often the most energy-efficient method of cooling the condenser water from chillers.

They cool the condenser water by evaporation. The condenser water is sprayed into the cooling tower until the cooling towers fill to increase its surface area. The tower fan blows air through the fill and sprayed water to aid in the evaporation. Evaporation removes energy from the water dropping its temperature. The cooled water collects in the cooling towers basin where it is pumped back into the chillers condenser and the cycle is repeated.

###### The VLT Solution

With a drive, the cooling towers fans can be controlled to the required speed to maintain the condenser water temperature. The drives can also be used to turn the fan on and off as needed.

<span id="page-98"></span>

Several features of the Danfoss dedicated drive can be used to improve the performance of cooling tower fans applications. As the cooling tower fans drop below a certain speed, the effect the fan has on cooling the water becomes small. Also, when using a gearbox to frequency control the tower fan, a minimum speed of 40–50% is required.

The customer-programmable minimum frequency setting is available to maintain this minimum frequency even as the feedback or speed reference calls for lower speeds.

Also as a standard feature, the drive can be programmed to enter a sleep mode and stop the fan until a higher speed is required. Also, some cooling tower fans have undesirable frequencies that may cause vibrations. These frequencies can easily be avoided by programming the bypass frequency ranges in the drive.

![](_img/p0098-04.png){width=684px}

**Figure 96: Cooling Tower Fan**

## 9.5 Condenser Pumps

Condenser water pumps are primarily used to circulate water through the condenser section of water-cooled chillers and their associated cooling tower. The condenser water absorbs the heat from the chiller's condenser section and releases it into the atmosphere in the cooling tower. These systems are used to provide the most efficient means of creating chilled water, they are as much as 20% more efficient than air-cooled chillers.

###### The VLT Solution

Drives can be added to condenser water pumps instead of balancing the pumps with a throttling valve or trimming the pump impeller.

<span id="page-99"></span>

Using a drive instead of a throttling valve simply saves the energy that would have been absorbed by the valve. This can amount to savings of 15–20% or more. Trimming the pump impeller is irreversible, thus if the conditions change and higher flow is required, the impeller must be replaced.

![](_img/p0099-02.png){width=684px}

**Figure 97: Condenser Pumps**

## 9.6 Primary Pumps

Primary pumps in a primary/secondary pumping system can be used to maintain a constant flow through devices that encounter operation or control difficulties when exposed to variable flow. The primary/secondary pumping technique decouples the primary production loop from the secondary distribution loop. This allows devices such as chillers to obtain constant design flow and operate properly while allowing the rest of the system to vary in flow.

As the evaporator flow rate decreases in a chiller, the chilled water begins to become overchilled. As this happens, the chiller attempts to decrease its cooling capacity. If the flow rate drops far enough, or too quickly, the chiller cannot shed its load sufficiently, and the chiller’s safety trips the chiller requiring a manual reset. This situation is common in large installations, especially when 2 or more chillers in parallel are installed if primary/secondary pumping is not used.

###### The VLT Solution

Depending on the size of the system and the size of the primary loop, the energy consumption of the primary loop can become substantial.

A drive can be added to the primary system to replace the throttling valve and/or trimming of the impellers, leading to reduced operating expenses. 2 control methods are common:

###### Flow meter

<span id="page-100"></span>

Because the desired flow rate is known and is constant, a flow meter installed at the discharge of each chiller can be used to control the pump directly. Using the built-in PI controller, the drive always maintains the appropriate flow rate, even compensating for the changing resistance in the primary piping loop as chillers and their pumps are staged on and off.

###### Local speed determination

The operator simply decreases the output frequency until the design flow rate is achieved.

Using a drive to decrease the pump speed is similar to trimming the pump impeller, except it does not require any labor, and the pump efficiency remains higher. The balancing contractor simply decreases the speed of the pump until the proper flow rate is achieved and leaves the speed fixed. The pump operates at this speed anytime the chiller is staged on. Because the primary loop does not have control valves or other devices that can cause the system curve to change, and the variance due to staging pumps and chillers on and off is small, this fixed speed remains appropriate. If the flow rate needs to be increased later in the system’s life, the drive can simply increase the pump speed instead of requiring a new pump impeller.

![](_img/p0100-05.png){width=684px}

**Figure 98: Primary Pumps**

## 9.7 Secondary Pumps

Secondary pumps in a primary/secondary chilled water pumping system distribute the chilled water to the loads from the primary production loop. The primary/secondary pumping system is used to hydronically de-couple 1 piping loop from another. In this case, the primary pump is used to maintain a constant flow through the chillers while allowing the secondary pumps to vary in flow, increase control, and save energy.

<span id="page-101"></span>

If the primary/secondary concept is not used in the design of a variable volume system when the flow rate drops far enough or too quickly, the chiller cannot shed its load properly. The chiller’s low evaporator temperature safety then trips the chiller requiring a manual reset. This situation is common in large installations, especially when 2 or more chillers in parallel are installed.

###### The VLT Solution

While the primary-secondary system with 2-way valves improves energy savings and eases system control problems, the true energy savings and control potential is realized by adding drives.

With the proper sensor location, the addition of drives allows the pumps to vary their speed to follow the system curve instead of the pump curve. This results in the elimination of wasted energy and eliminates most of the overpressurization that 2-way valves can be subjected to.

As the monitored loads are reached, the 2-way valves close down. This increases the differential pressure measured across the load and the 2-way valve. As this differential pressure starts to rise, the pump is slowed to maintain the control head also called setpoint value. This setpoint value is calculated by summing the pressure drop of the load and the 2-way valve together under design conditions.

**NOTICE**

When running multiple pumps in parallel, they must run at the same speed to maximize energy savings, either with individual dedicated drives or 1 drive running multiple pumps in parallel.

![](_img/p0101-08.png){width=684px}

**Figure 99: Secondary Pumps**

<span id="page-102"></span>
