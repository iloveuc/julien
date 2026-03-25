def arbre(n):
	str = ''
	etoile = 1
	for i in range(n):
		for g in range(n-i):
			str += ' '
		for h in range(etoile):
			str += '*'
		print(str)
		etoile += 2
		str = ''
	for i in range(4):
		for g in range(n):
			str += ' '
		str += '*'
		print(str)
		str = ''
		
arbre(6)


