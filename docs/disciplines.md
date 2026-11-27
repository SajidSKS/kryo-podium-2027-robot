# Discipline design notes

## Sprint
Four traction channels are arranged as a skid-steer drivetrain. Wheel encoder feedback, BMI088 inertial sensing and forward range measurements support navigation. The chassis cannot strafe. A controller must turn the robot to approach a feature that is not directly ahead or behind. Final sensor mounts, wiring and control gains require measurement.

## Lift
An upright dumbbell suggests a fork that engages below the upper head around its handle, plus retainers that prevent lateral escape. Load should transfer into mechanical supports, not servo output shafts. Integrate the carriage and approach axis at the front or rear; validate pickup and withdrawal with representative weights, including head shape, handle diameter and tier clearances. Check overturning moment through the full stroke.

## Cycle
Keep collection and discharge compatible with forward/backward movement and turning. A staged inlet, ball sensing, indexing gate and discharge assembly are a candidate architecture. Validate single-ball metering, jam recovery and alignment before freezing motors and counts.

## Marksman
The updated direction is a catapult, replacing the prior flywheel concept. Mechanism details, release timing and trajectory are not finalized. Validate repeatability, guarding and controlled unloading under applicable competition rules before any powered trials.

## Ascent
The proposed wheel-powered climbing mechanism uses two traction motors through separate selectors, a combining shaft and a reduction to a climbing crank. Reuse the drivetrain only if the selectors prevent simultaneous wheel and PTO engagement, both paths have adequate torque capacity, and a mechanical load-retention system is independently verified. Front/rear alignment must be compatible with the ladder approach. This concept is not safe for load-bearing use until independently reviewed and tested.
