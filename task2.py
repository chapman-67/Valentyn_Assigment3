deposit_account = {
    "client_id": "C1025",
    "balance": 5000.0,
    "currency": "UAH",
    "interest_rate": 0.08,  # 8% річних
    "is_active": True
}
interest = deposit_account["interest_rate"] * deposit_account["balance"]
print("Нараховані відсотки за рік:", interest)
deposit_account["balance"] = deposit_account["balance"] + interest
deposit_account["last_update_type"] = "interest accrual"
deposit_account["is_active"] = False
print("Оновлений рахунок:", deposit_account)

#Творче доповнення

usd_rate = 44.5  # курс UAH до USD
balance_usd = deposit_account["balance"] / usd_rate
print(f"Баланс у доларах: {balance_usd:.2f} USD")

if deposit_account["balance"] > 5000:
      print("Клієнт отримує статус преміум-вкладника!")
else:
      print("Звичайний вклад.")