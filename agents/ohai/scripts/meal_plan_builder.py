#!/usr/bin/env python3
"""Build a weeknight meal plan matched to evening energy, with a grocery list.
Example: meal_plan_builder.py --evenings calm,busy,late,calm,busy --meals "pasta bake:rice,cheese" "stir fry:noodles,peppers" "soup:stock,bread" "tacos:tortillas,beans" "curry:rice,lentils"
"""
import argparse, sys
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--evenings",required=True,help="comma list: calm,busy,late per day")
    p.add_argument("--meals",nargs="+",required=True,help="name:ingredient,ingredient")
    p.add_argument("--pantry",default="",help="comma list already at home")
    a=p.parse_args()
    evenings=[e.strip() for e in a.evenings.split(",") if e.strip()]
    meals=[]
    for m in a.meals:
        name,_,ings=m.partition(":"); meals.append((name.strip(),[i.strip() for i in ings.split(",") if i.strip()]))
    if len(meals)<len(evenings): sys.exit("need at least as many meals as evenings")
    # late evenings get meals with fewest ingredients
    ranked=sorted(meals,key=lambda x:len(x[1]))
    plan=[None]*len(evenings); pool=list(ranked)
    for i,e in enumerate(evenings):
        if e=="late": plan[i]=pool.pop(0)
    rest=[m for m in meals if m not in plan]
    for i in range(len(evenings)):
        if plan[i] is None: plan[i]=rest.pop(0)
    pantry={x.strip().lower() for x in a.pantry.split(",") if x.strip()}
    grocery={}
    for i,(e,(name,ings)) in enumerate(zip(evenings,plan),1):
        print(f"Day {i} ({e}): {name}")
        for ing in ings:
            if ing.lower() not in pantry: grocery[ing]=grocery.get(ing,0)+1
    print("\nGrocery list:")
    for ing,n in sorted(grocery.items()): print(f"- {ing} x{n}")
if __name__=="__main__": main()
