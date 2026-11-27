# Hardware architecture

Controller A handles drive commands, traction motor control, wheel feedback, navigation sensors and event coordination. Controller B handles mechanism actuators and their local sensors. The earlier architecture proposes wired CAN and an independent mechanism enable line; exact transceivers, termination and wiring are pending final review.

RadioLink T8FB/R8EF is the selected radio baseline. Candidate navigation hardware includes BMI088 IMU, VL53L1X range modules and wheel encoders. Driver logic levels, supply voltages, encoder interfaces, pin allocations, protection, connectors and current ratings must be confirmed against actual modules before wiring. The component register is a selective technical inventory, not a purchase-ready BOM or finalized pinout.
