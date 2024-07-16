
##### How will this drone "go" anywhere?, see [[Requirements#^go-somewhere]]
* Floating
	* Travel of any non-trivial distance done in-ocean
	* Letting currents take the drone
	* Mostly unpowered travel
	* Simplest control environment (none)
* Underwater travel (swimming)
	* Lesser efficiency of solar panels
	* Loss of ability to sail?
		* Could still have a sail.
	* Craft could therefore dive
		* Possibility of losing control while in negative or zero buoyancy state (permanent loss of control)
	* More difficult control system
		* Must be controlled autonomously
	* Perhaps save this one for v2?
	* Third simplest control environment (at least 4 DoF)
* Sailing
	* Travel of any non-trivial distance done in-ocean
	* Floats in ocean always but is not always powered
	* Second simplest control environment (3 DoF)
* Flying
	* Travel of most non-trivial distances done in-air
	* Floats in ocean when not flying
	* Most complex control environment

##### What is wrong with floating?
In an emergency, immediate control of the position and trajectory of the craft is limited.

Scenarios:
* Being (or going to be) in restricted areas
* Being in path of other craft
* Wanting to go in a direction that is opposite an ocean current

Expected speed of ocean currents
"A characteristic surface speed is about **5 to 50 cm (about 2 to 20 inches) per second**."
Between 0.1 and 1 knots.

Sailors routinely expect long-term average sailing speeds of 5 knots in poor conditions - *Saw this on a sailing forum*

Beyond lack of control, the ocean current speed is nothing to sniff at.

Being a "sea drone" does not require sailing!
Why is **my gut-feeling preferred method of travel** sailing?

##### Comparison of sailing and flying

| Issue                                                 | Sailing                                                                                | Flying                                                                                                                                                    |
| ----------------------------------------------------- | -------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Propulsion methods                                    | Underwater propeller<br>Sail                                                           | Propeller<br>Wind to glide on                                                                                                                             |
| Things that can be hit                                | Boats<br>Wildlife<br>People in water                                                   | Planes<br>Buildings<br>People                                                                                                                             |
| Power demands                                         | Propeller - Low-High<br>Sail - None-Low                                                | Propeller - High (?)<br>Soaring - Low                                                                                                                     |
| Power sources                                         | Solar<br>Wind                                                                          | Solar<br>Wind gradients                                                                                                                                   |
| How is the craft suspended?                           | Buoyancy<br>Hydrofoil                                                                  | Buoyancy<br>Lift from wings                                                                                                                               |
| Level of active control required                      | Lesser real time reaction to changes in wind direction + attitude + water turbulence   | Real time reaction to attitude + turbulence                                                                                                               |
| Maintenance factors                                   | Salt water<br>Waves causing repeated stress                                            | Salt water (unless permanently flying)<br>Air stresses                                                                                                    |
| Design optimization requirements                      | Lower                                                                                  | Higher                                                                                                                                                    |
| Difficulty supporting extra weight                    | Lower                                                                                  | Higher                                                                                                                                                    |
| Required size of craft (not considering antenna size) | Proportional to mass with smaller factor as water is denser                            | Ground effect: large (>3m)<br>Buoyant: Proportional to mass with large factor due to density of air<br>Normal: Large due to power production requirements |
| How is ability to travel maintained?                  | Water-tightness of hull with potential bilge pump<br>Ability to control sail/propeller | For lift flight: Integrity of wings and propulsion<br>For buoyant: Retention/regeneration of lifting fluid                                                |
| Number of moving parts                                | Rudder - low speed<br>Sail - low speed                                                 | Control surfaces<br>Propeller                                                                                                                             |

##### Discussion of methods of flying:
* Ground effect
	* "When an aircraft flies at or below approximately half the length of the aircraft's [wingspan](https://en.wikipedia.org/wiki/Wingspan "Wingspan") above the ground or water there occurs an often-noticeable _ground effect."
	* "The most frequent wave height will be 8½ ft. (2½ m). The average wave height will be **11 ft.** **(3 m)**."
	* To use the ground effect reliably above the waves while maintaining a constant altitude should then require the wingspan to be some factor of the average wave height.
	* What happens when the craft crashes into a wave it couldn't avoid?
		* Probably done for unless we design for this.
* Buoyant (air balloon)
	* Lifting fluids:
		* Heated air
			* May be 100 degrees C higher than ambient
		* Lighter-than-air
			* Helium
			* Hydrogen
* Normal flight
	* Does not have to fly the whole time
	* Can touch down and lift off periodically as power is regenerated
	* Could take advantage of wind gradients for dynamic soaring
		* https://en.wikipedia.org/wiki/Albatross
		* https://en.wikipedia.org/wiki/Dynamic_soaring
		* Keep in mind that there are the "doldrums" at the equator and the albatross distribution map does not include the Atlantic.
		* This sort of craft would have to be able to land and take off multiple times on the way to areas of sea that support dynamic soaring.

Advantages of each method:

| Sailing                                                                                                                                                                                               | Flying                                                                                                              |
| ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------- |
| Lesser control burden<br>Lower value impact targets<br>Simpler design requirements<br>Lower active power demands<br>Cheaper structural materials<br>Smaller required craft size<br>Fewer moving parts | Faster speed<br>Higher POV possible<br>Independence from ocean currents<br>Potentially lower exposure to salt water |
#### Sailing
Properties:
* Hull
	* Should be rugged and strong
	* Material
		* Wood
			* Must be sealed
		* Plastic
			* PVC?
			* Molded
		* Metal
	* Waterproofing
		* Some volume of the craft must be watertight to protect electronics
	* [Stability](https://en.wikipedia.org/wiki/Metacentric_height#Stability)
		* For a cylindrical hull, center of gravity of the craft must be below the cylindrical axis to be stable
			* Should use ballast
			* Hull should be watertight but any small leaks or collection of moisture will pool at the bottom
			* Electronics should be placed as high as possible in the hull to maximize time until electronics are shorted by moisture
	* Should we use a catamaran design?
		* A single hull can be designed to have one stable equilibrium, guaranteeing no fatal capsizing
		* Catamarans can capsize as they have two stable equilibria (sail in air or sail in water)
		* Before capsizing however, catamarans may be more stable than a single hull
		* It may not be possible to add a righting mechanism for this craft
* Sail
	* Fabric sail
		* Normally fabric sails on boats will have sheets to adjust their tack or whatever that's called
		* What sort of drive can sustain this?
			* Tension on the sail must be maintained by this drive, potentially with the expenditure of electrical energy
			* Needs to sustain traumatic torques in poor conditions
	* Vertical airfoil
		* Symmetrical airfoils mounted at the quarter chord can expect to see zero moment at any AoA
		* In normal conditions therefore, a motor can maintain an angle of attack with minimal torque.
* Rudder
* Keel
* Wind measurement, see [[Sensors]]
	* Boats cannot sail into the wind beyond a certain angle
* Propulsion in the absence of wind
	* Propeller
		* Simpler, cheaper components
	* Moving fin
		* May require different drive

**Hull design**
* 6" PVC appears to be a sweet spot for $/ft and volume
* Clean-out adapter + plug on back end
	* Watertight seal + easy open/close
	* Adapter has an ID of 6" allowing internals to slide in and out for easy iteration
* Tee-joints for affixing rudder, sail, and daggerboard
* Flat end caps for coupling motor to sail
	* Some sort of adapter needed to force a rotational constraint on the shafts
* End cap on front
###### Sail design
Sample airfoil ([NACA 0012](http://airfoiltools.com/airfoil/details?airfoil=n0012-il))
Catalogue of wind speeds [here](https://www.weather.gov/media/pqr/beaufort/beaufort.pdf)

```python
air_density = 1.225  
knot_to_mps = 0.51  
air_speed = 15 * knot_to_mps  
in_to_meter = 0.025  
ft_to_meter = 12 * in_to_meter  
dynamic_viscosity = 18.03e-6  
  
# Length of chord of airfoil  
chord = 24 * in_to_meter  
span = 3 * ft_to_meter  
  
re = air_density * air_speed * chord / dynamic_viscosity  
print('re', re)  
# re 176927.31277533047
  
q = 1 / 2 * air_density * air_speed ** 2  
S = chord * span  
  
CL = 1  
  
lift = CL * q * S  
newton_to_pound_force = 0.22  
print('lift', lift * newton_to_pound_force, 'lbf')
# lift 4.258389712500001 lbf
```

Reference:
* https://en.wikipedia.org/wiki/Lift_coefficient
* https://en.wikipedia.org/wiki/Reynolds_number
* https://aviation.stackexchange.com/questions/20798/are-naca-airfoils-used-in-modern-aircraft-design/20832#20832
* https://aviation.stackexchange.com/questions/34607/how-do-i-choose-the-correct-naca-airfoil-for-my-requirements

Something needs to hold the sail
* Depending on airfoil size, we could use PVC as the quarter chord
* Need to find some way of actuating a PVC pipe

###### Sail manufacturing
A Creality CR-10 3D printer has a platter of size 300mm x 300mm yielding a 16.7in diagonal measurement.
The NACA 0012 airfoil (for example) has a max thickness of 12% of chord at the 30% chord point.
For a chord length of 16.7in, the max thickness will be 2.004in.
Thus, the wing can be printed in segments and slid onto a PVC (or metal) pipe used to actuate it.
We can use [PETG or ASA](https://www.quora.com/What-3D-printing-filament-is-saltwater-safe) filament to manufacture the airfoil as it's water and (for ASA) UV resistant.

###### What about the rudder?
[We can use the same airfoil for the rudder too!](https://www.boatdesign.net/threads/naca-airfoil.46426/#:~:text=NACA%200012%2D0018%20is%20often,at%20small%20angle%20of%20attack)
###### What about a daggerboard?
For active righting of the craft this seems crucial as we may have eventual stability from the center of gravity but nothing strong enough to counter the lift from the sail.
###### How are moving components driven?
* [Magnetic coupling](https://en.wikipedia.org/wiki/Magnetic_coupling)
	* Can operate through a hull
	* No complex/leaky seal required
	* Allows for traumatic external torques to be dissipated
* Directly
	* Requires a seal between the outside water and the motor

**Ideas without basis:**
* Camera calibration of sail, rudder, and daggerboard
	* Clear ports above and below water for cameras
* Go/no-go texture of earth based on distance from shore, latitude, and depth of water
	* Simple graph algorithms can be used to plot courses that don't hit land
* Keel attached to hull by pipe clamps
* Rudder as propulsion
* Hull doesn't need to be 6" anymore to fit normal NERMAK battery
	* See [[Electronics#^battery-size-no-issue]]