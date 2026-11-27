import unittest
from math import pi
from simulation.pto import PTO
from simulation.drive import step

class TestPTO(unittest.TestCase):
    def test_default(self):
        result = PTO().estimate()
        self.assertAlmostEqual(result['crank_torque_nm'], 40.6674)
        self.assertAlmostEqual(result['crank_rpm'], 262.2/54)
        self.assertAlmostEqual(result['ideal_climb_time_s'], 2.2*60*54/(262.2*.4))
    def test_invalid(self):
        for model in (PTO(efficiency=1.2), PTO(ratio=0), PTO(motor_count=0), PTO(height_m=float('nan'))):
            with self.assertRaises(ValueError): model.estimate()

class TestDrive(unittest.TestCase):
    def test_straight(self):
        self.assertEqual(step(0,0,0,.2,.2,.3,2), (.4,0,0))
    def test_spin(self):
        x,y,heading = step(0,0,0,-.15,.15,.3,pi/2)
        self.assertAlmostEqual(x,0); self.assertAlmostEqual(y,0); self.assertAlmostEqual(heading,pi/2)
    def test_arc(self):
        x,y,heading = step(0,0,0,0,2,2,pi/2)
        self.assertAlmostEqual(x,1); self.assertAlmostEqual(y,1); self.assertAlmostEqual(heading,pi/2)
    def test_invalid(self):
        with self.assertRaises(ValueError): step(0,0,0,1,1,0,1)
        with self.assertRaises(ValueError): step(0,0,0,1,1,1,-1)

if __name__ == '__main__': unittest.main()
