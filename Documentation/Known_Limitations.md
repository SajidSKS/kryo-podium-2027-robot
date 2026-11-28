# PODIUM CY2027 — Known Limitations & Hardware Verification Checklist

While every geometry, kinematic envelope, mass budget (`13.557 kg`), interference check (`0 / 13` poses), and static/dynamical analytical safety factor has been verified digitally in Pass 16 FreeCAD (`PODIUM_Master.FCStd`), a competition-ready hardware campaign still requires physical bench validation of the following engineering sensitivities:

1. **Marksman Elastomer/Spring Real-World Losses (`cycle_marksman_calc.py`):**
   - Analytical trajectories use `eta_mech = 0.78` transfer efficiency and assume clean release at `46 deg`.
   - **Action Before Competition:** Conduct a 20-shot empirical drop-test curve with official canvas bean bags (`150 g`, `175 g`, `200 g`) and trim extension spring anchor offset (+/-3 mm) if landing bias exceeds +/-80 mm from `2.50 m`.
2. **#25 & #35 Roller Chain Run-In Elongation:**
   - Rigid CAD chains have nominal center distances (`AB = 147.03 mm`, `BC = 102.86 mm`, `CD = 120.59 mm`).
   - **Action:** After 10 test climbs, verify chain tension and shim slotted motor/idler slots (+0.8 mm) to absorb initial break-in elongation.
3. **4S LiPo Sag Back-to-Back Heats & IBT-2 Thermal Dissipation:**
   - One 150-second match consumes `0.306 Ah` (`10.2% DoD`) while `78%` software PWM regulates average PG36M555 voltage to `~12 V`.
   - **Action:** Swap to the spare battery pack between qualification heats and verify airflow over internal side-bay IBT-2 heatsinks.
4. **Hurdle Approach Friction & Skid-Steer Tire Coefficient (`mu >= 0.75` target):**
   - `8.31 s` Sprint simulation and 50 mm hurdle climb assume SBR rubber tread friction `mu >= 0.75`.
   - **Action:** Lightly scuff SBR treads and wipe with IPA before official heats.
5. **PTO Dog Collar Chamfer & Alignment Deburr:**
   - **Action:** Hand-chamfer sliding dog teeth lead-ins (`15 deg x 0.8 mm`) and apply dry PTFE lube so `DS3218` completes `3.5 mm` shift in `< 0.25 s`.
