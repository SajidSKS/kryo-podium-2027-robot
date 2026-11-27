# Firmware development plan

No STM32 project files are represented here as complete or deployable. The following is a proposed interface contract for future development.

```mermaid
stateDiagram-v2
  [*] --> Disarmed
  Disarmed --> Ready: Valid configuration / enable
  Ready --> Drive: Drive requested
  Drive --> Ready: Stop confirmed
  Ready --> Mechanism: Valid mode and interlocks
  Mechanism --> Ready: Safe completion
  Drive --> Fault: Fault or lost link
  Mechanism --> Fault: Fault or lost link
  Ready --> Fault: Fault or lost link
  Fault --> Disarmed: Explicit reset and safe state
```

For Ascent, a mode switch should require commanded motor torque off, confirmed zero speed, independent load support and selector position feedback before any climbing motion is permitted. Actual fault handling must maintain load retention even if power or communication is lost; simply turning off every actuator is not a complete safety strategy for a suspended robot.

Planned software layers: hardware abstraction and sensing; drive feedback and odometry; event coordination; mechanism sequencing; communications; independent fault and enable handling. CAN identifiers, timers, pin mappings and timing requirements remain to be frozen.
