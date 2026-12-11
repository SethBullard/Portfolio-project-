import unittest
from datetime import datetime,timedelta
from decimal import Decimal
from zoneinfo import ZoneInfo
from rules import active_services, quote, slots, window, Review

class RulesTests(unittest.TestCase):
    def setUp(self):
        self.s=active_services([{'Service ID':'S1','Service Name':'Drywall','Base Price':'$75.00','Active':'TRUE'}])[0]
        self.travel=[{'Travel rule':'76706','Fee':'0'},{'Travel rule':'76708','Fee':'10'},{'Travel rule':'DEFAULT','Fee':'20'}]
        self.u=[{'Urgency':'High','Fee':'100'},{'Urgency':'Medium','Fee':'50'},{'Urgency':'Low','Fee':'0'}]
        self.now=datetime(2026,12,10,10,0,tzinfo=ZoneInfo('America/Chicago'))
    def test_zero_fee(self):
        self.assertEqual(quote(self.s,'76706','Low',self.travel,self.u)['total'],Decimal('75.00'))
    def test_default_fee(self):
        self.assertEqual(quote(self.s,'99999','High',self.travel,self.u)['total'],Decimal('195.00'))
    def test_exact_travel(self):
        self.assertEqual(quote(self.s,'76708','Medium',self.travel,self.u)['total'],Decimal('135.00'))
    def test_missing_fee(self):
        with self.assertRaises(Review): quote(self.s,'76706','Low',self.travel,[])
    def test_busy_and_future(self):
        busy=[(self.now+timedelta(hours=1),self.now+timedelta(hours=2))]
        result=slots(self.now,'High',busy)
        self.assertEqual(len(result),3)
        self.assertTrue(all(a>self.now and not (a<busy[0][1] and b>busy[0][0]) for a,b in result))
    def test_low_window(self):
        a,b=window(self.now,'Low')
        self.assertEqual((a-self.now).total_seconds(),72*3600)
        self.assertTrue(all(x>=a and y<=b for x,y in slots(self.now,'Low',[])))
    def test_conflict(self):
        with self.assertRaises(Review): slots(self.now,'High',[],date='12/20/2026')
    def test_no_availability(self):
        a,b=window(self.now,'High')
        with self.assertRaises(Review): slots(self.now,'High',[(a,b)])

if __name__=='__main__': unittest.main()
