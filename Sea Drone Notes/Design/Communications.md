
At what distance must the operator be able to communicate with the drone?
12,450 mi or 20000km, see [[Requirements#^other-side-of-planet]]

What methods of communication are available at this distance?

| Method             | Pros                                                                                       | Cons                                                                                                 |
| ------------------ | ------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------- |
| Radio              | Long range<br>Cost                                                                         | Used by everyone<br>Limited bandwidth                                                                |
| Underwater sonar   | Long range<br>                                                                             | **Used by military**<br>Requires deep depth?<br>Small bandwidth                                      |
| Satellite          | Full-globe coverage                                                                        | Cost<br>Receiver size<br>**Identifies the operator**<br>                                             |
| International cell | Cost<br>Huge bandwidth<br>International plans cheap<br>Antenna small enough to fit in hull | Limited range from shore<br>Per-time-period cost (1 day, 3 day, etc.)<br>**Identifies the operator** |

Ideas without basis:
* Communication over randomized bands based on fixed algorithm and time
* Infrequent communication
* Requirement that no remote administration be required to carry out mission
* Compression of messages/binary specification
* Implement IP without transmitting all the extra fields (address, etc.)
* Treatment of communication as a scarce resource