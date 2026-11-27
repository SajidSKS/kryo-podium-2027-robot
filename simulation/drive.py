"""Ideal planar differential-drive kinematics, neglecting skid and slip."""
from math import sin, cos, isfinite, isclose

def step(x, y, yaw, left_m_s, right_m_s, track_m, dt_s):
    """Return x, y, heading for constant side speeds over a time step."""
    if not all(isfinite(v) for v in (x,y,yaw,left_m_s,right_m_s,track_m,dt_s)):
        raise ValueError('Inputs must be finite')
    if track_m <= 0 or dt_s < 0:
        raise ValueError('Track must be positive; time must be nonnegative')
    v = (left_m_s + right_m_s) / 2
    w = (right_m_s - left_m_s) / track_m
    end = yaw + w * dt_s
    if isclose(w, 0, abs_tol=1e-12):
        return x + v * dt_s * cos(yaw), y + v * dt_s * sin(yaw), end
    return x + v/w * (sin(end)-sin(yaw)), y - v/w * (cos(end)-cos(yaw)), end

if __name__ == '__main__':
    print('Illustrative speeds and track; not measured robot parameters')
    p = step(0, 0, 0, .2, .2, .3, 2)
    print('Straight, x/y/yaw:', p)
    print('Turning, x/y/yaw:', step(*p, -.15, .15, .3, 1))
