import sys

indoor = None
try:
    for i in sys.stdin:
        outdoor = float(i)
        if indoor == None:
            indoor = outdoor
        if indoor < float(sys.argv[1]):
            indoor+=0.5
            print(f"{outdoor} - heating - {indoor}")
        elif indoor > float(sys.argv[2]):
            indoor-=0.5
            print(f"{outdoor} - cooling - {indoor}")
        else:
            if indoor > outdoor:
                indoor-=0.25
                print(f"{outdoor} - nothing - {indoor}")
            else:
                indoor+=0.25
                print(f"{outdoor} - nothing - {indoor}")
except KeyboardInterrupt:
    sys.exit(0)