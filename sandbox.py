
monitor  ="""
 Monitor at least daily 
 If a patient has a high urine output and/or very low Na <115 mmol/L, monitor electrolytes 4-hrly 
initially to avoid sudden rises in serum Na+  
 Rapid changes in sodium are more dangerous than LOW Na+ ITSELF, even when the change is 
corrective 
 Hypertonic sodium chloride is almost never justified, carries a significant risk, should be given only 
with consultant approval and requires monitoring in a high dependency area 
 Failure to correct, or recurrence of hyponatraemia merits referral to the team appropriate to the 
underlying cause (e.g. renal, endocrine, psychiatric)  
 Review drug treatment before discharge"""







# Overload 
def overload():
    print("Retention of water greater than salt" )
    print("Cardiac, hepatic failure, nephrotic syndrome, renal failure ")
    print("Restrict Na+ intake <100 mmol/day and fluid <1.5 L/day See respective guidelines. If hypokalaemic or HCO3– >32 mmol/L correct K+ deficit –seeHypokalaemia guideline ")


def norm():
    print(" I suspect 1.Blood sample taken from drip arm 2.Excess of water to sal ")
    print (" I expect Urine Na+ >20 and Serum urea <7 mmol/L  ")
    urineOsm = float(input("Urine osmoalarity:"))
    serumOsm = float(input("Serum osmoalarity:"))
    if urineOsm > 275 : 
        print("High concentration of lipid or protein in blood may give false Na+ result ")
        print("""‘Pseudohyponatraemia’ Laboratory will usually comment that sample is lipaemic or viscous and difficult to analyse""")
    if urineOsm < serumOsm: 
        print("Acute onset: excess intake IV post-op, polydipsia ")
        print("Acute (<48 hr) hyponatraemia is usually the result of inappropriate IV fluid administration and usually selfcorrects when infusion is discontinued or prescribed appropriately see IV maintenance fluid guideline")

    elif urineOsm > serumOsm:
        print("Chronic onset: Hypoadrenalism or if excluded SIADH? cause (e.g. lung, CNS disorders, tumours), drugs – commonly diuretics, antidepressants, carbamazepine ")
        print("""1. Stop diuretics; review other drugs
              2. Restrict fluid intake1.5 L/day initially andfurther to 1 L/daydepending onresponse
              3. If poor response, giveSlow Sodium® 1 tab(10 mmol) 8-hrly plusfurosemide 20 mgdaily (double dosageif response still poor)
              4. If symptomatic, consider demeclocycline300 mg oral 8-hrlySerum Na+ should not rise by >10 mmol/L/day""")


# Dehydration management 
def dehydration():
    print("Relative depletion of salt to water ")
    print(" I expect Urine osm >280 and Serum urea >7 mmol/L")
    print("Do urine Na+")
    urNa = input("Enter urine Na+:") 
    urNa = float(urNa)
    if urNa > 20: 
       print("Consider: Addison's, diuretics, renal tubular disease, osmotic diuresis") 
    elif urNa <= 20:
        print("Fluid loss (e.g. GI loss, sweat, poor intake) ")
    print("Restore normovolaemia and continue fluid replacement with sodium chloride 0.9% 1–2 L in 12 hr ")
    print("If sodium rises by >5 mmol/L in 12 hr,reduce rate of infusion by 30%")



#Check hydration status and fetch correct function
def hydration():
    input("Are they dehydrated?(y/n):")
    if 'y':
        dehydration() 
    elif 'n': 
        input("Are they overloaded?(y/n):")
        

#checks na level and gives correct advice
def naCheck(na):
    na = float(na)
    if na < 115:
        print("""monitor electrolytes 4-hrly initially to
        avoid sudden rises in serum Na+""")
    if na < 135 and na >= 125:
        input(" Do they have symptome i.e confusion, cramping, nasuea?(y/n):")
        if 'y':
            hydration()
        elif 'n': 
            print("Monitor it is normal to be asymptomatic in this range") 
    if na < 125:
        hydration()
    elif na >=135 and na <=145:
        print("Normal sodium level")
    




        
naCheck(input("Enter sodium level:"))


