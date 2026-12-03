import random
import unittest
from fractions import Fraction as F
from variance import cost,emissions_bounds,variance_budget


class Tests(unittest.TestCase):
    def test_example(self):
        lo,hi=emissions_bounds([(1,41,20,55)],".30",".002")
        A=F("25.8768")
        self.assertEqual(A-lo,F("10.2148"))
        self.assertEqual(A-hi,F("9.6268"))
        self.assertEqual(variance_budget(A,41,"9.796",".30",".002"),F("209.4"))

    def test_endpoint_mixture(self):
        lo,hi=emissions_bounds([(1,41,20,55)],".30",".002")
        self.assertEqual(hi,F(".4")*cost(20,".30",".002")+F(".6")*cost(55,".30",".002"))
        self.assertEqual(lo,cost(41,".30",".002"))

    def test_bin_refinement(self):
        coarse=emissions_bounds([(1,41,20,55)],".30",".002")
        refined=emissions_bounds([(".4",20,20,55),(".6",55,20,55)],".30",".002")
        self.assertEqual(refined,(coarse[1],coarse[1]))

    def test_affine_limit(self):
        self.assertEqual(emissions_bounds([(1,41,20,55)],".30",0),(F("12.3"),F("12.3")))

    def test_bad_inputs(self):
        for bins,a,b in [([(2,3,1,4)],1,1),([(1,3,7,8)],1,1),([(1,3,1,4)],1,-1)]:
            with self.assertRaises(ValueError):
                emissions_bounds(bins,a,b)

    def test_random_measurements(self):
        rng=random.Random(17)
        for _ in range(250):
            L=rng.randint(0,20)
            H=L+rng.randint(1,10)
            xs=[rng.randint(L,H) for __ in range(rng.randint(1,10))]
            mu=F(sum(xs),len(xs))
            a,b=F(rng.randint(0,4),3),F(rng.randint(1,4),7)
            lo,hi=emissions_bounds([(1,mu,L,H)],a,b)
            actual=sum(cost(x,a,b) for x in xs)/len(xs)
            self.assertEqual(actual-lo,b*sum((x-mu)**2 for x in xs)/len(xs))
            self.assertLessEqual(actual,hi)
            high_share=(mu-L)/(H-L)
            self.assertEqual(hi,(1-high_share)*cost(L,a,b)+high_share*cost(H,a,b))


if __name__=="__main__":
    unittest.main()
