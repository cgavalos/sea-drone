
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

**Power Budget:**
Common cells on amazon are in the range of:
* 0.5V, 400mA, 2"x0.75", meaning 0.133W/in^2 
	* Alternatively, 2V, 160mA, 2"x2", meaning 0.08W/in ^ 2
* For a hull of diameter 4", we can expect a maximum power of 0.532W/in of clear hull length
* If we allow for two feet of solar panels, we can expect a maximum power of 12.768W (more often less)
	* It's looking like we'll have 28" of length for solar panels (3' total clear length - 2" fitting length * 4 fittings)
		* Fittings are rudder tee, dagger tee, sail tee, and cap
* Motors may be the main consumers of power, common powers are 0.5A at 12V (6W)
	* Motors should not be consuming this much at all times as they resist back-driving
* Compute (Raspberry Pi) can consume 9W at max but this should be infrequent

Batteries should be able to supply any power necessary for a limited time
We can put the craft in low-power mode while it charges back up periodically depending on level

**Motor**
Stepper motors consume ([max](https://forum.pololu.com/t/amps-consumed-by-stepper-to-maintain-position-under-load/5540)) power when idle (1-2A typical)
[Worm gearing](https://forum.pololu.com/t/amps-consumed-by-stepper-to-maintain-position-under-load/5540/2) may help with avoiding back-drive and minimizing power usage
As an example, [this type of motor](https://www.amazon.com/Bringsmart-Turbine-Electric-Self-locking-JGY-370/dp/B07FD98N8J/ref=sr_1_4?keywords=Worm%2BGear%2BMotor&th=1) could work but due to size would have to be put in the main column of the hull.