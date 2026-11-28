# Discipline design notes

## Sprint
Four traction channels are arranged as a skid-steer drivetrain. Wheel encoder feedback, BMI088 inertial sensing and forward range measurements support navigation. The chassis cannot strafe. A controller must turn the robot to approach a feature that is not directly ahead or behind. Final sensor mounts, wiring and control gains require measurement.

## Lift
The Pass 16 CAD places a three-stage mast and fork at the rear, with retainers for the dumbbell. Load should transfer into mechanical supports, not servo output shafts. Validate pickup and withdrawal with representative weights, including head shape, handle diameter and tier clearances. Measure overturning stability through the full stroke; the report's calculated CG states are not hardware measurements.

## Cycle
The Pass 16 CAD places a permanent intake and open-exit shooter at the front. Validate collection, single-ball metering, jam recovery, discharge and alignment with real balls before freezing motor settings.

## Marksman
The Pass 16 design uses a spring catapult with an unloaded starting position. Its reported release timing and trajectories are analytical. Validate repeatability, guarding, stored-energy state and controlled unloading under applicable competition rules before powered trials.

## Ascent
The Pass 16 CAD models a rear wheel-powered PTO and alternating-hook climber. Reuse of the drivetrain requires selectors that prevent simultaneous wheel and PTO engagement, adequate torque capacity, and independently verified mechanical load retention. The digital interference and torque results are not load tests. This mechanism is not safe for load-bearing use until independently reviewed and tested.
