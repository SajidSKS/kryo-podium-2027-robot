"""Preliminary steady-state two-motor PTO sizing. No load/contact simulation."""
from dataclasses import dataclass
from math import isfinite

@dataclass(frozen=True)
class PTO:
    motor_torque_nm: float = 0.443
    motor_speed_rpm: float = 262.2
    motor_count: int = 2
    ratio: float = 54.0
    efficiency: float = 0.85
    advance_per_rev_m: float = 0.4
    height_m: float = 2.2

    def estimate(self):
        vals = (self.motor_torque_nm, self.motor_speed_rpm, self.ratio,
                self.efficiency, self.advance_per_rev_m, self.height_m)
        if not all(isfinite(v) and v > 0 for v in vals):
            raise ValueError('Inputs must be finite and positive')
        if self.efficiency > 1 or type(self.motor_count) is not int or self.motor_count < 1:
            raise ValueError('Invalid efficiency or motor count')
        rpm = self.motor_speed_rpm / self.ratio
        speed_m_s = rpm * self.advance_per_rev_m / 60
        return {'crank_torque_nm': self.motor_count * self.motor_torque_nm * self.ratio * self.efficiency,
                'crank_rpm': rpm, 'ideal_vertical_speed_m_s': speed_m_s,
                'ideal_climb_time_s': self.height_m / speed_m_s}

if __name__ == '__main__':
    print('Preliminary analytical PTO model; no hardware validation')
    for name, value in PTO().estimate().items():
        print(f'{name}: {value:.3f}')
