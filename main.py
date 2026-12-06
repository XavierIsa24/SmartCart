
from discounts import (
    NoDiscount,
    PercentageCoupon,
    FixedAmountCoupon
)


def get_value(message: str) -> float:
    while True:
        try:
            value = float(input(message).replace(",", "."))

            if value > 0:
                return value

            print("O valor precisa ser maior que zero.")

        except ValueError:
            print("Digite um número válido.")


def apply_coupons(discount):
    while True:
        print("\n--- CUPONS DE DESCONTO ---")
        print("1 - Cupom percentual")
        print("2 - Cupom de valor fixo")
        print("0 - Finalizar cupons")

        option = input("Escolha uma opção: ")

        if option == "1":
            percentage = get_value(
                "Digite a porcentagem de desconto: "
            )

            if percentage > 100:
                print("A porcentagem não pode ultrapassar 100%.")
                continue

            discount = PercentageCoupon(discount, percentage)
            print("Cupom percentual aplicado!")

        elif option == "2":
            amount = get_value(
                "Digite o valor do desconto: R$ "
            )

            discount = FixedAmountCoupon(discount, amount)
            print("Cupom de valor fixo aplicado!")

        elif option == "0":
            return discount

        else:
            print("Opção inválida. Tente novamente.")


def main():
    print("=" * 35)
    print("        BEM-VINDO AO SMARTCART")
    print("=" * 35)

    subtotal = get_value(
        "Digite o valor da compra: R$ "
    )

    discount = NoDiscount()
    discount = apply_coupons(discount)

    total_discount = discount.calculate_discount(subtotal)
    final_total = subtotal - total_discount

    print("\n" + "=" * 35)
    print("          RESUMO DA COMPRA")
    print("=" * 35)

    print(f"Subtotal:       R$ {subtotal:.2f}")
    print(f"Desconto:       R$ {total_discount:.2f}")
    print(f"Total final:    R$ {final_total:.2f}")

    print("=" * 35)
    print("Obrigado por utilizar o SmartCart!")


if __name__ == "__main__":
    main()
