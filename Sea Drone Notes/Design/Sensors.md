
Measurements in rough order of importance:
* Image/Video, see [[Requirements#^take-measurements]]
* Location, see [[Requirements#^exact-gps-location]]
* Wind direction relative to keel, see [[Mobility]]
* Heading relative to some fixed direction, see [[Mobility]]
* Speed through water (STW)
	* Important for maintaining control with rudder
* Wind speed?
* Audio?

Should we have sensors for diagnosing failures?
For example, moisture and temperature sensors.
Moisture inside the hull is only relevant when a failure has already occurred.
A temperature+moisture sensor is around $8-$15.
It may be useful for testing seal before departure!

Derived measurements:
* Velocity of water current estimation from repeated GPS and STW measurements

Sensors required to make these measurements:
* Camera(s)
* GPS antenna
* Wind sensor
* Compass
	* **Ensure that magnetic drive does not interfere with compass!!!**

**Ideas without basis:**
* Delta compression (video compression, if applicable) of images taken
* Add microphone for audio
* 360 degree camera?