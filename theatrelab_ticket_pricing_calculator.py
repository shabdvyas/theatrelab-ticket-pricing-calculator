"""Ticket pricing and break-even calculator."""
class House:
    def __init__(self,tiers): self.tiers=tiers  # name -> (seats, price)
    @property
    def capacity(self): return sum(s for s,_ in self.tiers.values())
    def full_house_revenue(self): return sum(s*p for s,p in self.tiers.values())
    def revenue_at(self,occupancy):
        return round(self.full_house_revenue()*occupancy,2)
    def avg_price(self): return round(self.full_house_revenue()/self.capacity,2)
    def break_even(self,production_cost):
        # assume seats fill proportionally across tiers
        occ=production_cost/self.full_house_revenue()
        return {"occupancy_pct":round(occ*100,1),"tickets":round(self.capacity*occ)}
    def discounted(self,price,group_size):
        rate=0.20 if group_size>=20 else 0.10 if group_size>=10 else 0
        return round(price*(1-rate),2)

if __name__=="__main__":
    h=House({"Stalls":(200,499),"Balcony":(120,299),"Boxes":(40,899)})
    cost=90000
    print("=== Ticket Pricing Calculator ===")
    print(f"Capacity {h.capacity} | avg ticket Rs{h.avg_price()} | full house Rs{h.full_house_revenue():,}")
    for occ in (0.4,0.6,0.8,1.0):
        print(f"  {int(occ*100)}% occupancy -> Rs{h.revenue_at(occ):,.0f}")
    be=h.break_even(cost)
    print(f"Break-even on Rs{cost:,}: {be['tickets']} tickets ({be['occupancy_pct']}% occupancy)")
    print("Group of 15 at Stalls price:",h.discounted(499,15),"per ticket")
