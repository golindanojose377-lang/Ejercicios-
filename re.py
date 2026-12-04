costo_curso=39
nombre=input("cual es tu nombre")
monto=int(input("cuanto vas a abonar"))
if monto>=costo_curso:
	    vuelto=monto-costo_curso
	    print(f"solvente:su vuelto es {vuelto}")
	
else:
		
		faltante=monto-costo_curso
		print(f"deudor faltante: {faltante}")