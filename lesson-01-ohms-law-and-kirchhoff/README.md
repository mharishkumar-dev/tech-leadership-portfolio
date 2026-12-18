# Lesson 1: Ohm's Law and Kirchhoff's Laws

## What I built
### Python program: ohms_law.py

ohms_law.py is a Python program that asks the user for a resistor value and a voltage. It calculates the current with I = V / R and the power with P = V × I, then prints both results.

How to run it:

```
py ohms_law.py
```

Sample run:

```
enter the resistor value:330
enter the voltage value:9
current I: 0.02727272727272727
power: 0.24545454545454545
```

### LED circuit
![LED circuit](led_circuit.png)

I built an LED circuit in Tinkercad. This circuit consists of a 9-volt battery, a multimeter, a resistor and an LED. The multimeter is connected to the battery's positive terminal to measure the current. I used three resistors, 330, 470 and 1000 ohms, one at a time. The resistor limits the current that enters the LED. The other end of the resistor is connected to the LED's anode, and the LED's cathode goes back to the battery's negative terminal. Everything is connected in series. As the resistance increases, the current decreases and the LED becomes dimmer.

### Kirchhoff's voltage law circuit
![Kirchhoff voltage law circuit](kirchhoff_voltage_law.png)

This circuit demonstrates Kirchhoff's voltage law, which says that the algebraic sum of the voltages around a closed loop is zero. It has a 9 V battery, a 100 Ω resistor, a 200 Ω resistor and two multimeters. The resistors are connected in series, and each multimeter is connected in parallel with one resistor. The 100 Ω resistor has a voltage of 2.99 V, and the 200 Ω resistor has 5.97 V. Together they add up to 8.96 V, which is close to the 9 V battery voltage.

## Files
- ohms_law.py: asks for a resistor and voltage, then calculates current and power
- led_circuit.png: LED circuit with a multimeter
- kirchhoff_voltage_law.png: two resistors in series, with voltages measured

## Results: Kirchhoff's voltage law
|       Part       | Measured voltage |
|------------------|------------------|
| 100 ohm resistor |      2.99 V      |
| 200 ohm resistor |      5.97 V      |
|       Sum        |      8.96 V      |
|     Battery      |         9 V      |

## Results: LED circuit
Battery: 9 V. Calculated current assumes about 2 V across the LED

| Resistance | Calculated current | Measured current |
|------------|--------------------|------------------|
| 330 ohm    | 21.2 mA            | 20.9 mA          |
| 470 ohm    | 14.9 mA            | 14.8 mA          |
| 1000 ohm   | 7.0 mA             | 7.04 mA          |

## What I learned 
From the LED circuit experiment it made me to understand how the current behaves as it passes through the resistor that is as resistance increases the current started to decrease.
From the Kirchhoff's voltage law experiment it helped me understand how the voltage drop occurs in a resistor with higher or lower resistance and made me to understand the law too
From the python program i came to know about how to use the function especially user defined function , print and then the arithmetic operations