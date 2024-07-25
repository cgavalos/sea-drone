
**Ideas without basis (yet):**
* Large(ish) battery bank (was for the purpose of maintaining time)
	* Separate time-keeping circuit
	* **GPS already keeps time**
* Automatic power cut-off of higher functions when power dips below specified level

**Bill of Materials:**
* Solar Cells: small ones if possible, to allow us to array them along the circumference of the hull for a wider range of operating angles
* Buck-boost converter: Wide voltage range to support variable solar -> battery bank charging voltage
* Battery bank: Some convenient voltage, likely to be 12V with a 14.6V charging voltage
* Buck converter: Battery charge voltage -> 5V
* Boost converter: Battery charge voltage -> Stepper motor voltage, likely 24V
* Stepper motors: Likely 24V (or 12V)

**Current arrangement:**
Solar cells -> buck-boost converter -> battery bank -> buck converter -> raspberry pi
battery bank -> boost converter -> stepper motors

**Solar cells should be arranged to:**
* not exceed buck-boost converter max voltage in full sun
* exceed buck-boost converter min voltage for as great a percentage of the usable range as possible

Buck-boost converter keeps input voltage at the charge voltage for the battery bank

Battery bank wired in parallel with buck-boost converter

buck converter takes battery/charge voltage down to usable 5V for compute module

boost converter takes battery/charge voltage to 24V for stepper motors

**Battery bank can be made of LiFePO4 cells to fit within Size 4 PVC pipe** [example](https://www.amazon.com/Henreepow-18500-Rechargeable-Phosphate-Flashlight/dp/B0CBV8258H/ref=sr_1_6?keywords=LiFePO4%2Bbattery%2B3.2v) ^battery-size-no-issue
Cells are 0.7in diameter by 1.97in length so can easily fit in any reasonable hull.

**Motor**
Stepper motors consume ([max](https://forum.pololu.com/t/amps-consumed-by-stepper-to-maintain-position-under-load/5540)) power when idle (1-2A typical)
[Worm gearing](https://forum.pololu.com/t/amps-consumed-by-stepper-to-maintain-position-under-load/5540/2) may help with avoiding back-drive and minimizing power usage
As an example, [this type of motor](https://www.amazon.com/Bringsmart-Turbine-Electric-Self-locking-JGY-370/dp/B07FD98N8J/ref=sr_1_4?keywords=Worm%2BGear%2BMotor&th=1) could work but due to size would have to be put in the main column of the hull.