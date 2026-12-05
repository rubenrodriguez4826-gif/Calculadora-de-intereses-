TASA_ANUAL = 12  # tasa que define el banco (%)

monto = float(input("¿Cuánto dinero desea solicitar? $"))
anios = float(input("¿A cuántos años desea pagarlo? "))

P = monto
i = TASA_ANUAL / 100 / 12
n = int(anios * 12)

C = P * i / (1 - (1 + i) ** -n)

print(f"Tasa de interés anual: {TASA_ANUAL}%")
print(f"Cuota mensual: ${C:,.2f}")
print(f"Total a pagar: ${C * n:,.2f}")
print(f"Interés total: ${C * n - P:,.2f}")