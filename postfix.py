# Meno: Ryzhyi Oleh

OPERACIE = ("+", "-", "*", "/")

def to_infix(s):
	zasobnik = []
	for slovo in s.split():
		if slovo in OPERACIE:
			b = zasobnik.pop()
			a = zasobnik.pop()
			zasobnik.append("( " + a + " " + slovo + " " + b + " )")
		else:
			zasobnik.append(slovo)
	return zasobnik.pop()

def to_postfix(s):
	zasobnik = []
	vysledok = []
	for slovo in s.split():
		if slovo == "(":
			pass
		elif  slovo in OPERACIE:
			zasobnik.append(slovo)
		elif slovo == ")":
			vysledok.append(zasobnik.pop())
		else:
			vysledok.append(slovo)
	return " ".join(vysledok)

def eval_expr(s):
        zasobnik = []
        for slovo in s.split():
                if slovo in OPERACIE:
                        b = zasobnik.pop()
                        a = zasobnik.pop()
                        if slovo == "+":
                                zasobnik.append(a + b)
                        elif slovo == "-":
                                zasobnik.append(a - b)
                        elif slovo == "*":
                                zasobnik.append(a * b)
                        else:
                                zasobnik.append(a // b)
                else:
                        zasobnik.append(int(slovo))
        return zasobnik.pop()
