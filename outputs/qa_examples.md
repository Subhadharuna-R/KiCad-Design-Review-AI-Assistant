# KiCad AI Assistant – Example Q&A Results

These examples demonstrate the question-answering functionality of the KiCad AI Design Assistant using the uploaded sample KiCad project.

## Example 1 – Net Connectivity

**Question:** Which components are connected to the +5V net?

**Answer:**

The following components are connected to the +5V net:

| Component | Connected Pin |
|---|---|
| C1 | Pin 1 |
| J1 | Pin 1 (Pin_1_1) |
| U1 | Pin 3 (VIN_3) |

These are the only entries listed under the +5V net in the supplied netlist.

## Example 2 – Component Value and Purpose

**Question:** What is the resistance value of R1 and what is its purpose?

**Answer:**

- **Resistance value:** R1 has a value of 4.7 kΩ.
- **Connections:**
  - Pin 1 → +3V3
  - Pin 2 → /SDA

The /SDA net also connects to PB0 (pin 5) of the ATtiny85 (U2) and the SDA pin (pin 3) of the temperature sensor (U3).

Based on these connections and the I²C bus configuration, the assistant identifies R1 as a 4.7 kΩ pull-up resistor for the SDA line, providing a high-level bias to +3.3 V.

## Example 3 – Component Inventory

**Question:** What components are present in the schematic?

**Answer:**

The assistant identified 13 unique components from the BOM:

| Reference | Component | Value / Part Number |
|---|---|---|
| C1 | Capacitor | 10 µF |
| C2 | Capacitor | 22 µF |
| C3 | Capacitor | 100 nF |
| D1 | LED | LED_GREEN |
| J1 | Connector | Power_In |
| L1 | Inductor | BLM18PG121SN1 |
| R1 | Resistor | 4.7 kΩ |
| R2 | Resistor | 4.7 kΩ |
| R3 | Resistor | 330 Ω |
| R4 | Resistor | Unspecified |
| U1 | Voltage regulator | AMS1117-3.3 |
| U2 | Microcontroller | ATtiny85-20S |
| U3 | Sensor | I2C_TempSensor |

## Example 4 – Ground Connectivity

**Question:** Which components are connected to the GND net?

**Answer:**

The following components have pins connected to GND:

- C1 – Pin 2
- C2 – Pin 2
- C3 – Pin 2
- D1 – Pin 1 (K)
- J1 – Pin 2
- U1 – Pin 1
- U2 – Pin 4
- U3 – Pin 2

These connections are extracted from the supplied netlist.

## Example 5 – Design Review

**Question:** Are there any potential design issues in this schematic?

**Answer:**

The assistant identified the following potential design observations using the BOM and netlist:

1. **Unspecified resistor value:** R4 has no defined resistance value.
2. **Sensor interrupt connection:** The /SENS_INTR net contains only U2 pin 6, with no sensor connection shown.
3. **Unconnected MCU pins:** ATtiny85 pins PB4 and PB5 are listed as unconnected.
4. **Decoupling capacitors:** The available BOM and netlist do not establish whether capacitors are placed close to U2 and U3.
5. **LED driver configuration:** The LED is connected through R3 (330 Ω) to the MCU-driven net.
6. **Reverse-polarity protection:** No protection component is identified in the supplied netlist.
7. **Ferrite bead specifications:** L1's current rating and DC resistance should be verified.

**Summary:** R4's unspecified value and the apparently unconnected sensor interrupt signal are notable observations that require further investigation.
