# 2 Introduction to Harmonics and Mitigation

## 2.1 Harmonics and Mitigation

### 2.1.1 Linear Loads

On a sinusoidal AC supply, a purely resistive load, such as an incandescent light bulb, draws a sinusoidal current in phase with the supply voltage. The power dissipated by the load is:

###### P = U * I

For reactive loads, such as an induction motor, the current is no longer in phase with the voltage, but lags the voltage creating a lagging true power factor with a value less than 1. In the case of capacitive loads, the current is in advance of the voltage, creating a leading true power factor with a value less than 1.

![](_img/p0014-07.png){width=682px}

**Figure 3: Current Creating a True Power Factor**

In this case, the AC power has 3 components:

- Real power (P)

- Reactive power (Q)

- Apparent power (S)

The apparent power is:

###### S = U * I

where S = [kVA], P = [kW], and Q = [kVAR]

In the case of a perfectly sinusoidal waveform, P, Q, and S can be expressed as vectors that form a triangle:

S<sup>2</sup> = P<sup>2</sup> + Q<sup>2</sup>

![](_img/p0014-18.png){width=682px}

**Figure 4: Sinusoidal Waveform**

The displacement angle between current and voltage is φ. The displacement power factor is the ratio between the active power (P) and apparent power (S):

### 2.1.2 Non-linear Loads

Non-linear loads (such as diode rectifiers) draw a non-sinusoidal current. The current drawn by a 6-pulse rectifier on a 3-phase supply is shown in Figure 5.

<span id="page-15"></span>

A non-sinusoidal waveform can be decomposed in a sum of sinusoidal waveforms with periods equal to integer multiples of the fundamental waveform.

![](_img/p0015-02.png){width=682px}

**Figure 5: Sinusoidal Waveforms**

The integer multiples of the fundamental frequency ω1 are called harmonics. The RMS value of a non-sinusoidal waveform (current or voltage) is expressed as:

The amount of harmonics in a waveform gives the distortion factor, or total harmonic distortion (THD), represented by the ratio of RMS of the harmonic content to the RMS value of the fundamental quantity, expressed as a percentage of the fundamental:

![](_img/p0015-06.png){width=124px}

Using the THD, the relationship between the RMS current IRMS and the fundamental current I1 can be expressed as:

The same applies for voltage. The true power factor PF (λ) is:

In a linear system the true power factor is equal to the displacement power factor:

<span id="page-16"></span>

PF = DPF = cos (φ)

In non-linear systems the relationship between true power factor and displacement power factor is:

The power factor is decreased by reactive power and harmonic loads. Low power factor results in a high RMS current that produces higher losses in the supply cables and transformers. In the power quality context, the total demand distortion (TDD) term is often encountered. The TDD does not characterize the load, but it is a system parameter. TDD expresses the current harmonic distortion in percentage of the maximum demand current IL.

![](_img/p0016-04.png){width=124px}

Another term often encountered in literature is the partial weighted harmonic distortion (PWHD). PWHD represents a weighted harmonic distortion that contains only the harmonics between the 14<sup>th</sup> and the 40<sup>th</sup> , as shown in the following definition.

![](_img/p0016-06.png){width=133px}

### 2.1.3 The Effect of Harmonics in a Power Distribution System

In <u>Figure 6, a transformer is connected on the primary side to a point of common coupling PCC1 on the medium voltage supply. The</u> transformer has an impedance Zxfr and feeds several loads. The point of common coupling where all loads are connected together is PCC2. Each load is connected through cables that have an impedance Z1, Z2, Z3.

![](_img/p0016-09.png){width=682px}

**Figure 6: Small Distribution System**

Harmonic currents drawn by non-linear loads cause distortion of the voltage because of the voltage drop on the impedances of the distribution system. Higher impedances result in higher levels of voltage distortion.

Current distortion relates to apparatus performance and it relates to the individual load. Voltage distortion relates to system performance. It is not possible to determine the voltage distortion in the PCC knowing only the load’s harmonic performance. To predict the distortion in the PCC, the configuration of the distribution system and relevant impedances must be known.

A commonly used term for describing the impedance of a grid is the short circuit ratio Rsce. This ratio is defined as the ratio between the short circuit apparent power of the supply at the PCC (Ssc) and the rated apparent power of the load (Sequ).

where

<span id="page-17"></span>

![](_img/p0017-01.png){width=701px}

The negative effect of harmonics is twofold

- Harmonic currents contribute to system losses (in cabling, transformer).

- Harmonic voltage distortion causes disturbance to other loads and increases losses in other loads.

![](_img/p0017-05.png){width=682px}

**Figure 7: Negative Effects of Harmonics**

## 2.2 Harmonic Mitigation Standards and Requirements

### 2.2.1 Overview of Harmonic Mitigation Standards and Requirements

The requirements for harmonic limitation can be:

- Application-specific requirements.

- Requirements from standards that have to be observed.

### 2.2.2 Application-specific Requirements

The application-specific requirements are related to a specific installation where there are technical reasons for limiting the harmonics.

###### Example

Two 110 kW motors are connected to a 250 kVA transformer. One motor is connected direct online, and the other is supplied through a frequency converter. If the direct online motor should also be supplied through a frequency converter, the transformer is, in this case, undersized. To retrofit without changing the transformer, mitigate the harmonic distortion from the 2 frequency converters by using VLT® Advanced Harmonic Filters AHF 005/AHF 010.

### 2.2.3 Harmonic Mitigation Standards

There are various harmonic mitigation standards, regulations, and recommendations. Different standards apply in different geographical areas and industries. The following encountered standards are presented:

- IEC/EN 61000-3-2

- IEC/EN 61000-3-12

- IEC/EN 61000-3-4

- IEC 61000-2-2

- IEC 61000-2-4

- IEEE 519

- G5/4

<span id="page-18"></span>

**Table 4: Harmonics Mitigation Standards**

|**Number of**<br>**standard**|**Title**|**Scope**|**Comments**|
|---|---|---|---|
|IEC 61000-3-2|Limits for harmonic cur-<br>rent emissions (equip-<br>ment input current<br>≤16 A per phase).|Equipment connected to<br>the public low-voltage dis-<br>tribution system having an<br>input current up to and in-<br>cluding 16 A per phase.|VLT® drives are in Class A. There are no limits for profes-<br>sional equipment with a total rated power >1 kW.|
|IEC 61000-3-12|Limits for harmonic<br>currents produced by<br>equipment connected<br>to public low-voltage<br>systems with input cur-<br>rent >16 A and ≤75 A.|Equipment connected to<br>the public low-voltage dis-<br>tribution system having an<br>input current >16 A and<br>≤75 A.|The emission limits are currently only for 230/400 V 50 Hz<br>systems. There are requirements for individual harmonics<br>(5th, 7th, 11th, and 13th) and for THD<sup>(1)(1)</sup>and PWHD<sup>(2)(2)</sup>. All<br>drives listed in1.3<br>Intended Use<br>comply with these limits<br>without extra filtering.|
|IEC 61000-3-4|Limits, limitation of<br>emission of harmonic<br>currents in low-volt-<br>age supply systems for<br>equipment with rated<br>current >16 A.|Equipment with rated cur-<br>rent >75 A connected to the<br>public low-voltage distribu-<br>tion system.|A 3-stage assessment procedure is described for the con-<br>nection of equipment to the public supply. Equipment<br>>75 A is limited to stage 3_Connection based on the load's_<br>_agreed power_. The supply authority may accept the con-<br>nection of the equipment based on the agreed active<br>power of the load's installation and local requirements of<br>the supply authority apply. The manufacturer shall provide<br>individual harmonics and the values for THD and PWHD.|
|IEC 61000-2-2/<br>IEC 61000-2-4|Compatibility levels<br>for low-frequency con-<br>ducted disturbances.|Stipulation of compatibil-<br>ity levels for low-frequency<br>conducted disturbances<br>in public low-voltage sup-<br>ply systems (IEC 61000-2-2)<br>and industrial plants (IEC<br>61000-2-4).|Low-frequency disturbances include but are not limited to<br>harmonics. Consider the values prescribed in the standards<br>when planning installations.|

<span id="page-19"></span>

**Table 4: Harmonics Mitigation Standards -** (continued)

|**Number of**<br>**standard**|**Title**|**Scope**|**Comments**|
|---|---|---|---|
|IEEE 519|IEEE-recommended<br>practices and require-<br>ments for harmonic con-<br>trol in electrical power<br>systems.|Control of the voltage dis-<br>tortion at the PCC to a TDD<br>of 5% and limitation of the<br>maximum individual fre-<br>quency voltage harmonic to<br>3%.|Establishment of goals for the design of electrical systems<br>that include both linear and non-linear loads. Waveform<br>distortion goals are established, and the interface between<br>sources and loads is described as point of common cou-<br>pling (PCC). The current distortion limits depend on the ra-<br>tio ISC/ILwhere ISCis the short-circuit current at the utility<br>PCC and ILis the maximum demand load current. The lim-<br>its are given for individual harmonics up to the 35th and<br>total demand distortion (TDD). The most effective way to<br>meet the harmonic distortion requirements is to mitigate<br>at the individual loads and measure at the PCC.|
|G5/4|Engineering recommen-<br>dation, planning levels<br>for harmonic voltage<br>distortion, and the con-<br>nection of non-linear<br>equipment to transmis-<br>sion systems and distri-<br>bution networks in the<br>United Kingdom.|Setting planning levels for<br>harmonic voltage distortion<br>to be used in the process<br>of connecting non-linear<br>equipment. A process for<br>establishing individual cus-<br>tomer emission limits based<br>on these planning levels is<br>described.|G5/4 is a system level standard. For 400 V, the voltage THD<br>planning level is 5% at the PCC. Limits for odd and even<br>harmonics in 400 V systems are given in Table<br>4<br>.The stan-<br>dard describes a 3-stage assessment procedure for the<br>connection of non-linear equipment. The procedure aims<br>at balancing the level of detail required by the assessment<br>process with the degree of risk that the connection of par-<br>ticular equipment results in unacceptable voltage har-<br>monic distortion. Compliance of a system containing VLT<br>drives depends on the specific topology and population<br>of non-linear loads. To meet the requirements of G5/4, em-<br>ploy AHF 005/AHF 010.|

_1) New definitions are introduced through IEC/EN 61000-3-12:2011 which means that THD is replaced by THC/I_ ref _._

_2) New definitions are introduced through IEC/EN 61000-3-12:2011 which means that PWHD is replaced by PWHC/I_ ref _._

## 2.3 Harmonic Mitigation

There are several ways of mitigating the harmonics caused by the frequency converter 6-pulse rectifier, and they all have their advantages and disadvantages.

Selecting the right solution depends on several factors:

- The grid (background distortion, mains unbalance, resonance, and type of supply transformer/generator).

- Application (load profile, number of loads, and load size).

- Local/national requirements/regulations (for example, IEEE 519, IEC, and ER G5/4).

- Total cost of ownership (for example initial cost, efficiency, and maintenance).

IEC standards are harmonized by various countries or supra-national organizations. All above-mentioned IEC standards are harmonized in the European Union with the prefix “EN”. For example, the European EN 61000-3-2 is the same as IEC 61000-3-2. The situation is similar in Australia and New Zealand, with the prefixes AS/NZS.

Categories of harmonic solutions:

- Passive

- Active

Passive solutions consist of capacitors, inductors, or a combination of the 2 in different arrangements.

<span id="page-20"></span>

The simplest solution is to add inductors/reactors of typically 3–5% in front of the frequency converter. This added inductance reduces the number of harmonic currents produced by the frequency converter. More advanced passive solutions combine capacitors and inductors in trap arrangement specially tuned to eliminate harmonics starting from, for example, the 5th harmonic.

The active solutions determine the exact current that cancels the harmonics present in the circuit and synthesizes and injects that current into the system. Thus, the active solution mitigates the real-time harmonic disturbances, which makes these solutions effective at any load profile. For more details on the Danfoss active solutions, refer to VLT® Low Harmonic Drive Operating Instructions and VLT® Advanced Active Filter AAF 006 Operating Instructions.

<span id="page-21"></span>
