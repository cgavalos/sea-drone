
At what distance must the operator be able to communicate with the drone?
12,450 mi or 20000km, see [[Requirements#^other-side-of-planet]]

**What methods of communication are available at this distance?**

| Method             | Pros                                                                                           | Cons                                                                                                         |
| ------------------ | ---------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| Radio              | Long range<br>Lowest cost                                                                      | Used by everyone<br>Limited bandwidth                                                                        |
| Underwater sonar   | Long range<br>                                                                                 | **Used by military**<br>Requires deep depth?<br>Small bandwidth                                              |
| Satellite          | Full-globe coverage                                                                            | High Cost<br>Receiver size<br>**Identifies the operator**<br>                                                |
| International cell | Low cost<br>Huge bandwidth<br>International plans cheap<br>Antenna small enough to fit in hull | Limited range from shore (<25mi)<br>Per-time-period cost (1 day, 3 day, etc.)<br>**Identifies the operator** |
| WiFi               | High bandwidth                                                                                 | Very short range                                                                                             |
[Cell can be used through PVC](https://superuser.com/a/1610660)

**Viable methods for regular updates (daily):**
* Radio
* Underwater sonar
* Satellite

Cell and won't work as it will be out of range for any non-trivial location (not next to coast)

**Viable for large (GB+) uplink:**
* Satellite
* International cell
* WiFi

This craft must be able to operate in the open ocean and must allow the operator to remain anonymous.

Required communication methods:
* Radio

**Radio design:**
* Shortwave
	* [Olivia MFSK](https://en.wikipedia.org/wiki/Olivia_MFSK)
		* Known to have worked between Europe and Australia (~14,000km)
		* Works by sending 7-bit ASCII characters
* Quarter-wave antenna using electric shortening
	* [Electrically short antennas](https://en.wikipedia.org/wiki/Electrical_length#Electrical_lengthening_and_shortening)
	* [Radiation pattern](https://en.wikipedia.org/wiki/Monopole_antenna#Radiation_pattern)
	* If the craft is to be held in the arms, it must be no taller than 6ft, likely much shorter at 3ft.
	* 20m band antenna should be 5m tall even for quarter-wavelength
* [Transceiver kit](https://www.qrp-labs.com/qdx.html)

**Limitations:**
* Shortwave bands are in high demand and short supply.
	* "Since Olivia signals can be decoded even when received signals are extremely weak, ([signal-to-noise ratio](https://en.wikipedia.org/wiki/Signal-to-noise_ratio "Signal-to-noise ratio") of −14 [dB](https://en.wikipedia.org/wiki/Decibel "Decibel")),[[1]](https://en.wikipedia.org/wiki/Olivia_MFSK#cite_note-olylink-1) signals strong enough to be decoded are sometimes below the [noise floor](https://en.wikipedia.org/wiki/Noise_floor "Noise floor") and therefore impossible to search for manually." from Wikipedia
	* We must be a kind user of the shared airspace to avoid attention
	* We should not consume the same band at the same time all the time
	* We should not use more air time than is necessary
	* We cannot know which bands will be in use without monitoring the organization band and understanding whatever language is used there.
		* In the event that we trample someone else's communication, 
	* Olivia transfer rate is 150 characters per minute (1050 bits per minute, 17.5 bps)
		* Any long message is out of the question as it is more likely to disturb other operators
* Shortwave propagation depends on time of day, season, solar conditions, etc.
	* The craft won't know if the operator can hear it

**Algorithms:**
* Frequency hopping (hourly)
	* Communication over randomized bands based on fixed algorithm and time
* Compression of messages/binary specification
* Implement IP without transmitting all the extra fields (address, etc.)

**Problems to keep in mind:**
* https://en.wikipedia.org/wiki/Replay_attack
* Authentication in general
* Encryption

##### What will the regular update include?

**Location:**
* https://stackoverflow.com/questions/385132/proper-best-type-for-storing-latitude-and-longitude
* https://stackoverflow.com/a/12226557
* 7 digits (float) gives ~1cm precision
* To transmit latitude and longitude will be 64 bits

**Moisture/Temperature:**
* Temperature ranges:
	* Fahrenheit: 28 - 212
	* Celsius: -2 - 100
	* Can be stored in 7 bits
* Moisture (percent) in 7 bits too

**Time:**
* Unix time
* Unsigned 32-bit time since unix epoch
	* Works until 2106

**Simple message layout:**

```c
struct message {
	float latitude;
	float longitude;
	uint8_t temperature;
	uint8_t moisture;
	uint32_t time;
}
// sizeof(struct message) = 14 bytes / 112 bits
```

###### Requirements for messages sent:
* Message can only be read by operator
	* Known as privacy
* Message cannot be tampered with by adversaries + message is guaranteed to have come from drone
	* Known as authenticity
* Immune to replay attacks

To meet these requirements, we can:
* Use [Authenticated Encryption (AE)](https://en.wikipedia.org/wiki/Authenticated_encryption#See_also)
* Include time in the message (avoid replays)
	* Repeating a status update with the same time is just fine!

Looking at [TLS 1.3](https://en.wikipedia.org/wiki/Transport_Layer_Security#Data_integrity) we find that AES GCM (and CCM) is secure for this purpose.