def convert_currency(dollars):
    DOLLAR_TO_PESO = 57.17
    DOLLAR_TO_YEN = 146.67
    pesos = dollars * DOLLAR_TO_PESO
    yen = dollars * DOLLAR_TO_YEN
    return pesos, yen

dollar_input = input("Enter currency in ($): ")
dollars = float(dollar_input.replace(",", ""))

peso_value, yen_value = convert_currency(dollars)

print("\nDollar ($)      Phil Peso (₱)         Jpn Yen (¥)")
print(f"{dollars:,.2f}     {peso_value:,.2f}       {yen_value:,.2f}")
