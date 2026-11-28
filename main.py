price = 78018934

salary = int(input("вкажіть свою місячну зп ($): "))

expenses = salary * 0.3

saving = salary - expenses

if saving <= 0:
    print("вашої зп невистачає")
else:
    months = price / saving
    years = months / 12

    print("ціна автомобіля:", price, "$")
    print("ви можете відкладати:", saving, "$ на місяць")
    print("для покупки автомобіля потрібно:", round(months), "місяців")
    print("або приблизно", round(years, 1), "років")
