"""Step Difficulty Scorer - weighted technical difficulty model."""
FACTORS={"rotation":0.22,"balance":0.18,"speed":0.16,"flexibility":0.16,"floorwork":0.14,"coordination":0.14}
STEPS={
 "step-touch":      dict(rotation=0,balance=1,speed=2,flexibility=0,floorwork=0,coordination=1),
 "grapevine":       dict(rotation=1,balance=2,speed=3,flexibility=1,floorwork=0,coordination=3),
 "single pirouette":dict(rotation=6,balance=7,speed=4,flexibility=3,floorwork=0,coordination=6),
 "double pirouette":dict(rotation=9,balance=9,speed=6,flexibility=4,floorwork=0,coordination=8),
 "headstand freeze":dict(rotation=3,balance=9,speed=2,flexibility=5,floorwork=9,coordination=7),
 "windmill":        dict(rotation=8,balance=6,speed=9,flexibility=6,floorwork=10,coordination=9),
 "split leap":      dict(rotation=2,balance=5,speed=7,flexibility=10,floorwork=0,coordination=6),
 "body roll":       dict(rotation=1,balance=3,speed=3,flexibility=6,floorwork=0,coordination=5),
}

def score(step):
    return round(sum(STEPS[step][f]*w for f,w in FACTORS.items())*10,1)

def grade(s):
    return ("Beginner" if s<25 else "Intermediate" if s<45 else
            "Advanced" if s<65 else "Elite")

def combo_score(combo):
    base=sum(score(s) for s in combo)/len(combo)
    penalty=sum(4 for a,b in zip(combo,combo[1:]) if score(a)>55 and score(b)>55)
    peak=max(score(s) for s in combo)
    return round(base*0.7+peak*0.3+penalty,1)

def progression(step):
    ranked=sorted(STEPS,key=score)
    i=ranked.index(step)
    easier=ranked[i-1] if i>0 else None
    harder=ranked[i+1] if i<len(ranked)-1 else None
    return easier,harder

def demo():
    print("=== Step Difficulty Scorer ===")
    for step in sorted(STEPS,key=score):
        s=score(step); print(f"  {step:<18} {s:>5.1f}/100  {grade(s)}")
    combos=[["step-touch","grapevine","body roll"],
            ["single pirouette","split leap","double pirouette"],
            ["windmill","headstand freeze","double pirouette"]]
    print()
    for c in combos:
        print(f"Combo {' -> '.join(c)}: {combo_score(c)} ({grade(combo_score(c))})")
    e,h=progression("single pirouette")
    print(f"\nProgression around 'single pirouette': easier={e}, harder={h}")

if __name__=="__main__":
    demo()
