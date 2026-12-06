print("--- SAISIE DES ARTICLES ---")

subtotal = 0
receipt = ""

while True:
    item = input("Article (ou 'fin' pour terminer) : ")

    if item.lower() == "fin":
        break

    quantity = int(input("Quantité : "))
    price = float(input("Prix : "))

    line_total = quantity * price
    subtotal += line_total

    receipt += f"{item} x{quantity}: ${line_total:.2f}\n"

tax = subtotal * 0.06
total = subtotal + tax

print("\n--- RECEIPT ---")
print(receipt, end="")
print(f"Subtotal: ${subtotal:.2f}")
print(f"Tax (6%): ${tax:.2f}")
print(f"Total: ${total:.2f}")
