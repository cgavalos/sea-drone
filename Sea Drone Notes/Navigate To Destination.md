Back to [[Requirements]]

##### More concrete requirements:
* Navigation types:
	* Go to destination specified by GPS coordinates
	* Travel along heading
	* Travel along path
##### How will this drone "go" anywhere?
* Floating
	* Travel of any non-trivial distance done in-ocean
	* Letting currents take the drone
	* Mostly unpowered travel
* **Underwater travel (swimming)**
	* Lesser efficiency of solar panels
	* Loss of ability to sail?
		* Could still have a sail.
	* Craft could therefore dive
		* Possibility of losing control while in negative or zero buoyancy state (permanent loss of control)
* Sailing
	* Travel of any non-trivial distance done in-ocean
	* Floats in ocean always but is not always powered
* Flying
	* Travel of most non-trivial distances done in-air
	* Floats in ocean when not flying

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
| Propulsion methods                                    | Underwater propeller<br>Sail                                                           | Propeller                                                                                                                                                 |
| Things that can be hit                                | Boats<br>Wildlife<br>People in water                                                   | Planes<br>Buildings<br>People                                                                                                                             |
| Power demands                                         | Propeller - Low-High<br>Sail - None-Low                                                | Propeller - High (?)                                                                                                                                      |
| Power sources                                         | Solar<br>Wind                                                                          | Solar                                                                                                                                                     |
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


Advantages of each method:

| Sailing                                                                                                                                                                                               | Flying                                                                                                              |
| ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------- |
| Lesser control burden<br>Lower value impact targets<br>Simpler design requirements<br>Lower active power demands<br>Cheaper structural materials<br>Smaller required craft size<br>Fewer moving parts | Faster speed<br>Higher POV possible<br>Independence from ocean currents<br>Potentially lower exposure to salt water |
