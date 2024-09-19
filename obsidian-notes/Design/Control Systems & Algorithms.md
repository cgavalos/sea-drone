
##### Sensor-level:

Orientation of rudder w.r.t. hull
Orientation of sail w.r.t. hull

Detection of stuck propeller, sail, rudder
##### System-level:
###### How do we answer the question, "What heading should the craft be in to reach the destination?"

It may depend on distance from destination

There is a range of headings for which no forward progress will be made with wind power.

Location alone is enough when many guesses are allowed.

Absolute velocity is a combination of heading, speed through water, and water current velocity.

Water current velocity can be assumed to be relatively constant in time.
Water current velocity can be estimated by keeping STW and heading constant and taking GPS measurements.
$$
\begin{aligned}
\vec{v} &= \vec{w} + STW \cdot \hat{h} \\
\vec{w} &= \text{water current velocity} \\
\vec{v} &= \text{absolute velocity} \\
STW &= \text{speed through water} \\
\hat{h} &= \text{heading}
\end{aligned}
$$
This water current velocity can then be used to plot more accurate direct courses to destination. Periodic recalibrations of water current can be done on-the-fly by the craft.

Any holding pattern relative to absolute coordinates must align the keel with the water current and apply some thrust whether by sail or propeller.
###### How do we determine when another craft is close to the drone?

Use camera + computer vision to classify the surroundings as containing another craft or not
###### What do we do when another craft is close to the drone?

One solution is to become flotsam. Deactivate all propulsion, set sail to produce no thrust, use propeller to reduce STW to zero.

This has advantage of allowing another craft to dodge it as they would any other piece of flotsam.

This will also allow an adversary to capture the drone with ease.
*Any adversary can be expected to travel faster than the drone*
This reduces the risk of colliding with an informed neighbor.

Any active collision avoidance would require some measurement of the trajectory(ies) of neighbors.

Active avoidance can then be attributed to malice on behalf of the operator.

In the open ocean, the craft should freeze when it encounters a neighbor.
*This allows for castaways to capture the drone and be rescued!*

When close to shore (as during pick-up and drop-off) the craft should probably not freeze despite the greater likelihood of encountering a neighbor. Perhaps we could use a greater threshold of closeness to neighbor before freezing.
###### Ideas without basis
* Downloading a map of all islands and making a map of where the craft can go based on distance from land
	* Say, >5mi from shore
	* Using this for pathfinding as well